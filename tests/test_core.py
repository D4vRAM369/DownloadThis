import unittest
from types import SimpleNamespace
from unittest.mock import patch

from downloadthis_modern import (
    extract_urls,
    is_dangerous_ytdlp_arg,
    parse_progress_line,
    parse_safe_extra_args,
)
import downloadthis_modern as app_module


class UrlExtractionTests(unittest.TestCase):
    def test_extracts_urls_from_text(self):
        urls = extract_urls("Uno https://example.com/a y otro www.example.org/b.")

        self.assertEqual(set(urls), {"https://example.com/a", "www.example.org/b"})

    def test_accepts_ytdlp_search_syntax(self):
        self.assertEqual(extract_urls("ytsearch3: massive attack teardrop"),
                         ["ytsearch3: massive attack teardrop"])

    def test_accepts_single_letter_domains(self):
        self.assertEqual(extract_urls("https://x.com/u/status/1 y https://t.co/abc"),
                         ["https://x.com/u/status/1", "https://t.co/abc"])

    def test_keeps_paste_order_without_duplicates(self):
        text = "https://a.com/3\nhttps://a.com/1\nhttps://a.com/2\nhttps://a.com/1"
        self.assertEqual(extract_urls(text),
                         ["https://a.com/3", "https://a.com/1", "https://a.com/2"])


class ProgressParserTests(unittest.TestCase):
    def test_parses_detailed_download_line(self):
        info = parse_progress_line(
            "[download]  72.3% of 8.40MiB at 1.23MiB/s ETA 00:04"
        )

        self.assertEqual(info.percent, 72.3)
        self.assertEqual(info.size, "8.40MiB")
        self.assertEqual(info.speed, "1.23MiB/s")
        self.assertEqual(info.eta, "00:04")

    def test_parses_playlist_index(self):
        info = parse_progress_line("[download] Downloading video 7 of 42")

        self.assertEqual(info.item_current, 7)
        self.assertEqual(info.item_total, 42)


class ExtraArgsSecurityTests(unittest.TestCase):
    def test_allows_safe_ytdlp_args(self):
        tokens = parse_safe_extra_args("--retries infinite --user-agent Mozilla/5.0")

        self.assertEqual(tokens, ["--retries", "infinite", "--user-agent", "Mozilla/5.0"])

    def test_blocks_exact_dangerous_flags(self):
        with self.assertRaises(ValueError):
            parse_safe_extra_args("--exec echo-pwned")

    def test_blocks_abbreviated_dangerous_flags(self):
        # yt-dlp (optparse) acepta prefijos únicos: --exec-befo == --exec-before-download
        for arg in ("--exec-befo 'echo x'", "--batch-f /etc/passwd", "--config-loc /tmp/c"):
            with self.assertRaises(ValueError, msg=arg):
                parse_safe_extra_args(arg)

    def test_blocks_other_code_execution_flags(self):
        for arg in ("--netrc-cmd 'echo x'", "--plugin-dirs /tmp/p", "-a /etc/passwd", "-a/etc/passwd"):
            with self.assertRaises(ValueError, msg=arg):
                parse_safe_extra_args(arg)

    def test_allows_legit_flag_that_prefixes_dangerous_one(self):
        self.assertEqual(parse_safe_extra_args("--netrc -4"), ["--netrc", "-4"])

    def test_blocks_equals_form_dangerous_flags(self):
        with self.assertRaises(ValueError):
            parse_safe_extra_args("--exec=echo-pwned")

    def test_blocks_dangerous_flags_case_insensitively(self):
        self.assertTrue(is_dangerous_ytdlp_arg("--EXEC=echo-pwned"))


class MediaCommandTests(unittest.TestCase):
    def _app(self, media_type, fmt, extra=""):
        return SimpleNamespace(
            media_type_var=SimpleNamespace(get=lambda: media_type),
            format_var=SimpleNamespace(get=lambda: fmt),
            quality_var=SimpleNamespace(get=lambda: "0"),
            template_var=SimpleNamespace(get=lambda: "%(title)s.%(ext)s"),
            browser_var=SimpleNamespace(get=lambda: "none"),
            cookies_file_var=SimpleNamespace(get=lambda: ""),
            extra_args_var=SimpleNamespace(get=lambda: extra),
            playlist_var=SimpleNamespace(get=lambda: False),
            _log_line=lambda *a, **k: None,
        )

    def test_video_ignores_format_from_extra_args(self):
        # Regresión: un -f de audio en Args extra pisaba el de vídeo → .webm solo audio
        app = self._app("Vídeo", "mp4",
                        extra="-f 'bestaudio[protocol!=http_dash_segments]/bestaudio' -4")
        with patch.object(app_module, "YTDLP_CMD", "yt-dlp"):
            cmd = app_module.App._build_cmd_template(app)
        self.assertEqual(cmd.count("-f"), 1)
        self.assertEqual(cmd[cmd.index("-f") + 1], "bestvideo*+bestaudio/best")
        self.assertIn("-4", cmd)

    def test_video_attempts_never_force_audio_format(self):
        base = ["yt-dlp", "-f", "bestvideo*+bestaudio/best",
                "--merge-output-format", "mp4", "-4"]
        app = SimpleNamespace(aria2_available=True)
        attempts = app_module.App._build_attempts(app, base)
        for a in attempts:
            self.assertEqual(a["cmd"].count("-f"), 1, a["cmd"])
            self.assertNotIn("ssap=ignore", " ".join(a["cmd"]))


    def test_audio_keeps_extraction_options(self):
        with patch.object(app_module, "YTDLP_CMD", "yt-dlp"):
            cmd = app_module.App._build_cmd_template(self._app("Audio", "mp3"))
        self.assertIn("--extract-audio", cmd)
        self.assertIn("--audio-format", cmd)
        self.assertNotIn("--merge-output-format", cmd)

    def test_video_uses_automatic_mp4_merge(self):
        with patch.object(app_module, "YTDLP_CMD", "yt-dlp"):
            cmd = app_module.App._build_cmd_template(self._app("Vídeo", "mp4"))
        self.assertIn("bestvideo*+bestaudio/best", cmd)
        self.assertEqual(cmd[cmd.index("--merge-output-format") + 1], "mp4")
        self.assertNotIn("--extract-audio", cmd)
        self.assertNotIn("--audio-quality", cmd)


class MediaModeTests(unittest.TestCase):
    def test_video_mode_accepts_both_spellings(self):
        for v in ("Vídeo", "vídeo", "video", "Video"):
            self.assertTrue(app_module.is_video_mode(v), v)
        self.assertFalse(app_module.is_video_mode("Audio"))


class DownloaderRetryTests(unittest.TestCase):
    def test_postprocessing_error_stops_retries(self):
        calls = []

        class FakeDownloader(app_module.Downloader):
            def _run_one(self, cmd_tokens):
                calls.append(cmd_tokens)
                self._fatal_error = True
                return 1, False

        d = FakeDownloader("u", "/tmp", [["a"], ["b"], ["c"]],
                           app_module.queue.Queue(), lambda *a: None)
        d.run()
        self.assertEqual(len(calls), 1)

    def test_stop_prevents_next_variant(self):
        calls = []

        class FakeDownloader(app_module.Downloader):
            def _run_one(self, cmd_tokens):
                calls.append(cmd_tokens)
                self.stop()          # usuario pulsa Detener durante el intento 1
                return 1, False

        d = FakeDownloader("u", "/tmp", [["a"], ["b"], ["c"]],
                           app_module.queue.Queue(), lambda *a: None)
        d.run()
        self.assertEqual(len(calls), 1)

    def test_postprocessing_line_detection(self):
        self.assertTrue(app_module.is_fatal_ytdlp_line(
            "ERROR: Postprocessing: Supported filetypes for thumbnail embedding are: mp3"))
        self.assertFalse(app_module.is_fatal_ytdlp_line("ERROR: HTTP Error 403: Forbidden"))


if __name__ == "__main__":
    unittest.main()
