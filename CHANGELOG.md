# Changelog

All notable changes to DownloadThis are documented here.

## 1.1.1 - 2026-12-23

### Fixed

- Video mode no longer downloads an audio-only `.webm` when Args extra contains an audio `-f` selector (for example from "Aplicar No-DASH"). It also no longer fails at thumbnail embedding in that case.
- A postprocessing error now stops the retry chain instead of repeating the same failure on every variant.
- The Stop button now stops the current download. Before, it killed yt-dlp and started the next retry variant.
- Links on single-letter domains such as `x.com` and `t.co` are now recognised.
- Pasted URLs are queued in paste order.
- Video mode is detected for both "Video" and "Vídeo"; the format no longer starts as mp3.
- A queue restored after closing mid-download no longer stays stuck in "downloading".
- Removed the invalid `ssap=ignore` value from the web-client variant and the Anti-403 preset.

### Security

- The Args extra filter now blocks abbreviated long options (`--exec-befo` for `--exec-before-download`). It also blocks `-a`/`--batch-file`, `--netrc-cmd` and `--plugin-dirs`. Grouped short options are not covered yet; an allowlist is planned.

## 1.1.0 - 2026-09-24

### Added

- Video mode: automatic best video + audio download merged into MP4.
- Consent-based yt-dlp updates with SHA-256 verification and atomic install.
- GitHub Actions packaging for Linux (`.deb`, RPM, AppImage, portable) and Windows (EXE, MSI, ZIP).

### Changed

- Unified `requirements.txt`; packaged builds ship a verified yt-dlp engine.
- Toolbar labels use plain text instead of emoji glyphs.

### Removed

- Flatpak packaging, which did not render reliably in the isolated runtime.

## 1.0.0 - 2026-06-05

### Added

- Audio-only GUI for `yt-dlp` with a vintage XP/P2P interface.
- Download queue with per-item progress, speed and ETA.
- Browser cookies and `cookies.txt` support.
- Playlist mode with item tracking.
- Drag and drop for URLs and `.txt` URL lists.
- Anti-403 and No-DASH presets for problematic sources.
- Persistent local configuration and session logs.
- Public `unittest` suite for URL extraction, progress parsing and unsafe argument blocking.
- Basic GitHub Actions workflow for source compile and unit tests.

### Security

- Block dangerous user-provided `yt-dlp` flags such as `--exec` and `--exec=...`.

### Notes

- v1.0 is audio-only. Audio + video support is planned for a later v1.1/v1.2 cycle.
- Native packaging is present as project scaffolding, but binary releases are not validated yet.
