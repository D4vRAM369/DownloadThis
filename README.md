<div align="center">

# DownloadThis

<img width="400" height="400" alt="Icono de DownloadThis" src="https://github.com/user-attachments/assets/9020af70-4372-49b5-b0b7-c2cabeb311cf" />

**GUI para yt-dlp — descarga audio y vídeo de YouTube, SoundCloud y 1000+ sitios, sin complicaciones**

[![Release](https://img.shields.io/github/v/release/D4vRAM369/downloadthis?style=flat-square&color=082984)](https://github.com/D4vRAM369/downloadthis/releases/latest)
[![Tests](https://img.shields.io/github/actions/workflow/status/D4vRAM369/downloadthis/tests.yml?branch=main&style=flat-square&label=tests)](https://github.com/D4vRAM369/downloadthis/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![yt-dlp](https://img.shields.io/badge/yt--dlp-auto--update-red?style=flat-square)](https://github.com/yt-dlp/yt-dlp)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows-lightgrey?style=flat-square)](https://github.com/D4vRAM369/downloadthis/releases/latest)

[![Built with Claude Code](https://img.shields.io/badge/Built%20with-Claude%20Code-8A63D2?style=flat-square&logo=anthropic&logoColor=white)](https://claude.ai/code)
[![Codex](https://img.shields.io/badge/Assistant-Codex-111827?style=flat-square)](https://openai.com/)
[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/D4vRAM369/downloadthis)

**Español** · [English ↓](#english)

</div>

---

## ¿Qué es esto?

DownloadThis es una interfaz gráfica para [yt-dlp](https://github.com/yt-dlp/yt-dlp) construida con Python y tkinter. La idea es sencilla: tienes URLs, quieres archivos en tu disco, sin tocar la terminal cada vez.

**Sin tracking. Sin cuenta. Sin nada subido a ningún servidor. Todo corre en local.**

Nació como proyecto personal porque las GUIs que existían eran o demasiado básicas o demasiado infladas. Esta hace lo que necesito, con un diseño que recuerda a los clientes P2P de los 2000s — eMule, Ares, DC++ — porque ese estilo tiene algo que las apps modernas han perdido: claridad brutal.

<div align="center">

<img width="640" height="480" alt="Captura de DownloadThis" src="https://github.com/user-attachments/assets/cf1f5a2a-0c5e-4ac7-bc42-00b38e3454e5" />

_Así luce DownloadThis_

</div>

---

## Características

**Descargas**
- **Modo Audio o Vídeo**: audio en mp3, m4a, flac, opus o wav; vídeo con la mejor calidad de imagen y sonido unida en **MP4**
- **Cola de descargas** con barra de progreso, velocidad y ETA por elemento
- **Playlists completas** con un toggle, con sub-filas por cada elemento
- **Reintentos automáticos** con variantes (Anti-403, No-DASH, cliente alternativo, aria2c) que se detienen ante errores que no se arreglan reintentando

**Comodidad**
- **Drag & drop** de URLs y de archivos `.txt` con listas de enlaces
- **Cookies** desde el navegador (Brave, Firefox, Chrome) o desde `cookies.txt`, para contenido con login
- **Plantillas de nombre** personalizables (`%(title)s.%(ext)s`, `%(uploader)s - %(title)s.%(ext)s`…)
- **La cola se guarda al cerrar** y se restaura en la siguiente sesión
- **Registro de actividad** en tiempo real y logs diarios en disco

**Mantenimiento**
- **yt-dlp se actualiza solo, con tu permiso**: descarga del release oficial, verifica el SHA-256 y lo instala de forma atómica (si algo falla, se queda el anterior)

---

## Instalación

### Opción A — Paquete listo (recomendada)

Descarga el archivo de tu sistema en **[Releases](https://github.com/D4vRAM369/downloadthis/releases/latest)**:

| Sistema | Archivo | Cómo instalar |
|---|---|---|
| Debian / Ubuntu / Mint | `downloadthis_X.Y.Z_amd64.deb` | `sudo apt install ./downloadthis_X.Y.Z_amd64.deb` |
| Fedora / openSUSE | `downloadthis-X.Y.Z-1.x86_64.rpm` | `sudo dnf install ./downloadthis-X.Y.Z-1.x86_64.rpm` |
| Cualquier Linux | `downloadthis-X.Y.Z-x86_64.AppImage` | `chmod +x` y doble clic |
| Linux portable | `downloadthis-X.Y.Z-portable.tar.gz` | descomprimir y ejecutar |
| Windows | `downloadthis-X.Y.Z-setup.exe` o `.msi` | doble clic |
| Windows portable | `downloadthis-X.Y.Z-portable-win.zip` | descomprimir y ejecutar |

Los paquetes ya incluyen yt-dlp. Solo necesitas **ffmpeg** (ver [Requisitos](#requisitos)).

### Opción B — Desde el código fuente

```bash
git clone https://github.com/D4vRAM369/downloadthis.git
cd downloadthis
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python3 downloadthis_modern.py
```

---

## Requisitos

| Herramienta | ¿Obligatoria? | Para qué |
|---|---|---|
| **ffmpeg** | ✅ | unir vídeo + audio, convertir audio, incrustar carátulas |
| **Python 3.10+** | solo desde código fuente | ejecutar la app |
| **yt-dlp** | solo desde código fuente | ya viene en los paquetes |
| **aria2c** | opcional | variante de descarga multi-conexión |
| **deno** | opcional | resolver los retos JavaScript de YouTube |

```bash
sudo apt install ffmpeg aria2      # Debian / Ubuntu
sudo pacman -S ffmpeg aria2        # Arch
winget install ffmpeg              # Windows
```

---

## Uso rápido

1. Copia una URL en el navegador (<kbd>Ctrl</kbd>+<kbd>C</kbd>).
2. En la app, pulsa **Pegar URL** o <kbd>Ctrl</kbd>+<kbd>V</kbd>.
3. Elige la carpeta con **Destino**.
4. Elige **Audio** o **Vídeo** en las opciones.
5. Pulsa **DESCARGAR TODO** (o <kbd>Ctrl</kbd>+<kbd>Enter</kbd>).

<kbd>Supr</kbd> quita el elemento seleccionado de la cola.

Guía completa (cookies, playlists, opciones avanzadas, solución de problemas): **[USAGE_GUIDE.md](USAGE_GUIDE.md)**

---

## Privacidad y seguridad

- **Todo es local.** La app no tiene telemetría ni cuentas. Solo se conecta a los sitios que descargas y a GitHub, para comprobar si hay versión nueva de yt-dlp.
- **Actualizaciones verificadas.** yt-dlp solo se descarga de `github.com/yt-dlp`, se comprueba su SHA-256 y la versión que devuelve antes de reemplazar el anterior.
- **Args extra protegido.** Se bloquean opciones de yt-dlp que ejecutan comandos o leen archivos del sistema (`--exec`, `--batch-file`, `--netrc-cmd`, `--plugin-dirs`…), también abreviadas.
- **Tus cookies son tu sesión.** Guarda `cookies.txt` en un sitio privado y no lo compartas.

Para informar de una vulnerabilidad: **[SECURITY.md](SECURITY.md)**.

> **Uso responsable:** descarga solo contenido que tengas derecho a guardar. Respeta los términos de cada plataforma y los derechos de autor. DownloadThis no elude DRM.

---

## Estructura del proyecto

```text
downloadthis/
├── downloadthis_modern.py    # Aplicación (interfaz, cola, armado de comandos)
├── ytdlp_updater.py          # Actualizador verificado de yt-dlp
├── tests/                    # Tests unittest
├── packaging/                # Recetas .deb, RPM, AppImage, portable y Windows
├── .github/workflows/        # CI: tests y build de paquetes por tag
├── CHANGELOG.md
├── USAGE_GUIDE.md
└── SECURITY.md
```

En tiempo de ejecución, la app guarda la configuración, la cola y los logs en `~/.config/downloadthis/`.

```bash
python3 -m unittest discover -s tests    # ejecutar los tests
```

---

## Roadmap

- [x] **v1.0** — extracción de audio local con yt-dlp
- [x] **v1.1** — modo vídeo (MP4) y actualizaciones de yt-dlp con verificación SHA-256
- [x] **v1.1.1** — correcciones: vídeo que bajaba solo audio, botón Detener, enlaces de x.com y orden de la cola ([CHANGELOG](CHANGELOG.md))
- [ ] **v1.2** — robustez y diagnóstico: Args extra separado por modo, lista de argumentos permitidos, panel de diagnóstico, reintentar solo los fallidos

---

## Contribuir

Abre un [issue](https://github.com/D4vRAM369/downloadthis/issues) si encuentras algo roto o tienes una idea concreta. Si es un fallo de descarga, adjunta el log (**Archivo → Abrir carpeta de logs**) y quita antes las rutas o datos personales. Los PRs son bienvenidos, sobre todo para:

- extractores problemáticos
- mejoras de la cola
- más tests

## Licencia

[MIT](LICENSE) — úsalo, modifícalo, compártelo. Un crédito siempre se agradece.

<br>

---

<a name="english"></a>

<div align="center">

# DownloadThis

**GUI for yt-dlp — download audio and video from YouTube, SoundCloud and 1000+ sites, without the hassle**

[Español ↑](#downloadthis) · **English**

</div>

---

## What is this?

DownloadThis is a graphical interface for [yt-dlp](https://github.com/yt-dlp/yt-dlp) built with Python and tkinter. The idea is simple: you have URLs, you want files on your disk, without touching the terminal every time.

**No tracking. No account. Nothing uploaded anywhere. Everything runs locally.**

It started as a personal project because existing GUIs were either too basic or too bloated. This one does what I need, with a design that echoes P2P clients from the 2000s — eMule, Ares, DC++ — because that aesthetic has something modern apps have lost: brutal clarity.

<div align="center">

<img width="640" height="480" alt="DownloadThis screenshot" src="https://github.com/user-attachments/assets/cf1f5a2a-0c5e-4ac7-bc42-00b38e3454e5" />

_What DownloadThis looks like_

</div>

---

## Features

**Downloads**
- **Audio or Video mode**: audio as mp3, m4a, flac, opus or wav; video at best image and sound quality, merged into **MP4**
- **Download queue** with per-item progress bar, speed and ETA
- **Full playlists** with one toggle, with a sub-row per item
- **Automatic retries** with variants (Anti-403, No-DASH, alternative client, aria2c) that stop on errors a retry cannot fix

**Convenience**
- **Drag & drop** URLs and `.txt` files with link lists
- **Cookies** from your browser (Brave, Firefox, Chrome) or a `cookies.txt`, for login-only content
- **Custom filename templates** (`%(title)s.%(ext)s`, `%(uploader)s - %(title)s.%(ext)s`…)
- **The queue is saved on close** and restored on next launch
- **Real-time activity log** and daily log files on disk

**Maintenance**
- **yt-dlp updates itself, with your consent**: downloads the official release, verifies its SHA-256 and installs it atomically (if anything fails, the previous one is kept)

---

## Installation

### Option A — Ready-made package (recommended)

Download the file for your system from **[Releases](https://github.com/D4vRAM369/downloadthis/releases/latest)**:

| System | File | How to install |
|---|---|---|
| Debian / Ubuntu / Mint | `downloadthis_X.Y.Z_amd64.deb` | `sudo apt install ./downloadthis_X.Y.Z_amd64.deb` |
| Fedora / openSUSE | `downloadthis-X.Y.Z-1.x86_64.rpm` | `sudo dnf install ./downloadthis-X.Y.Z-1.x86_64.rpm` |
| Any Linux | `downloadthis-X.Y.Z-x86_64.AppImage` | `chmod +x` and double-click |
| Portable Linux | `downloadthis-X.Y.Z-portable.tar.gz` | extract and run |
| Windows | `downloadthis-X.Y.Z-setup.exe` or `.msi` | double-click |
| Portable Windows | `downloadthis-X.Y.Z-portable-win.zip` | extract and run |

Packages already bundle yt-dlp. You only need **ffmpeg** (see [Requirements](#requirements)).

### Option B — From source

```bash
git clone https://github.com/D4vRAM369/downloadthis.git
cd downloadthis
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python3 downloadthis_modern.py
```

---

## Requirements

| Tool | Required? | What for |
|---|---|---|
| **ffmpeg** | ✅ | merge video + audio, convert audio, embed thumbnails |
| **Python 3.10+** | from source only | run the app |
| **yt-dlp** | from source only | bundled in the packages |
| **aria2c** | optional | multi-connection download variant |
| **deno** | optional | solve YouTube's JavaScript challenges |

```bash
sudo apt install ffmpeg aria2      # Debian / Ubuntu
sudo pacman -S ffmpeg aria2        # Arch
winget install ffmpeg              # Windows
```

---

## Quick start

1. Copy a URL in your browser (<kbd>Ctrl</kbd>+<kbd>C</kbd>).
2. In the app, press **Pegar URL** or <kbd>Ctrl</kbd>+<kbd>V</kbd>.
3. Choose the folder with **Destino**.
4. Pick **Audio** or **Vídeo** in the options.
5. Press **DESCARGAR TODO** (or <kbd>Ctrl</kbd>+<kbd>Enter</kbd>).

<kbd>Del</kbd> removes the selected item from the queue. The interface is in Spanish; the labels above match what you see on screen.

Full guide (cookies, playlists, advanced options, troubleshooting): **[USAGE_GUIDE.md](USAGE_GUIDE.md)**

---

## Privacy and security

- **Everything is local.** No telemetry, no accounts. The app only talks to the sites you download from, and to GitHub to check for a new yt-dlp.
- **Verified updates.** yt-dlp is only fetched from `github.com/yt-dlp`, and its SHA-256 and reported version are checked before it replaces the old one.
- **Guarded Args extra.** yt-dlp options that run commands or read host files (`--exec`, `--batch-file`, `--netrc-cmd`, `--plugin-dirs`…) are blocked, abbreviated forms included.
- **Your cookies are your session.** Keep `cookies.txt` private and never share it.

To report a vulnerability: **[SECURITY.md](SECURITY.md)**.

> **Responsible use:** only download content you have the right to keep. Respect each platform's terms and copyright. DownloadThis does not bypass DRM.

---

## Project structure

```text
downloadthis/
├── downloadthis_modern.py    # App (UI, queue, command building)
├── ytdlp_updater.py          # Verified yt-dlp updater
├── tests/                    # unittest suite
├── packaging/                # .deb, RPM, AppImage, portable and Windows recipes
├── .github/workflows/        # CI: tests and tag-triggered package builds
├── CHANGELOG.md
├── USAGE_GUIDE.md
└── SECURITY.md
```

At runtime, config, queue and logs live in `~/.config/downloadthis/`.

```bash
python3 -m unittest discover -s tests    # run the tests
```

---

## Roadmap

- [x] **v1.0** — local audio extraction with yt-dlp
- [x] **v1.1** — video mode (MP4) and SHA-256-verified yt-dlp updates
- [x] **v1.1.1** — fixes: video saving audio only, Stop button, x.com links and queue order ([CHANGELOG](CHANGELOG.md))
- [ ] **v1.2** — robustness and diagnostics: per-mode Args extra, argument allowlist, diagnostics panel, retry failed items only

---

## Contributing

Open an [issue](https://github.com/D4vRAM369/downloadthis/issues) if something breaks or you have a concrete idea. For download failures, attach the log (**Archivo → Abrir carpeta de logs**) after removing personal paths or data. PRs are welcome, especially for:

- problematic extractors
- queue improvements
- more tests

## License

[MIT](LICENSE) — use it, modify it, share it. A credit is always appreciated.
