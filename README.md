# Desktop Island

**Your desktop essentials, one notch away.**

A lightweight desktop utility for Windows 11, featuring a compact, animated island with a pure-black interface.

## Download

[![Download for Windows](https://img.shields.io/badge/Download_for_Windows-0078D4?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/masuk1555/desktop-island/releases)

Download `DesktopIslandSetup.exe` from [Releases](../../releases) when the preview is published. Run the installer and follow the prompts. No separate Python installation is required.

Windows 11 (Intel/AMD x64). The first installer is unsigned; Windows may display a reputation warning. Verify the release and SHA-256 checksum before installing.

## Features

- **Island:** Always-on-top, frameless, pure-black OLED-friendly notch with a centred clock, Inter typography, elastic idle/hover/expanded transitions and automatic collapse when the pointer leaves.
- **Navigation:** Five pages (dashboard, calendar, weather, timer and stopwatch), animated vertical scrolling and clickable colour-coded page dots.
- **Clock and date:** Live clock, 12/24-hour format, date in the hover state when no media session is shown, and a date card on the dashboard.
- **Battery:** Live percentage and battery bar, green charging indication, white on-battery indication, yellow low-battery warning and amber Energy Saver indication.
- **Music:** Windows media-session integration (including compatible Apple Music and browser players), track title, artist (or album), playback source and artwork with adaptive tint, elapsed and total time, previous/next, play/pause and click-to-seek or draggable progress when supported. A green waveform animates during playback and also acts as a hover-state play/pause control.
- **Volume:** Draggable Windows master volume, mute/unmute and an outlined speaker icon with three level-dependent waves.
- **Live activities:** Compact music, timer and stopwatch icons while active, with dedicated accents and direct shortcuts to the corresponding pages.
- **Calendar:** Red-accented monthly view, previous/next month, date selection and a Today shortcut.
- **Weather:** Search and save your own city, current conditions, day/night icons, temperature, feels-like temperature, humidity, wind, daily highs/lows, a five-day forecast and manual refresh, powered by Open-Meteo.
- **Timer:** Custom hours, minutes and seconds, 1/5/15-minute presets, start/pause/resume/reset, progress bar and a visual/audible completion alert.
- **Stopwatch:** Start/pause/resume/reset, tenths-of-a-second display, lap timing with split and total times (four most recent laps displayed).
- **Personalisation:** Centre/left/right positioning, local preferences, optional launch at Windows sign-in, optional subtle OLED pixel shift and tray controls for show/hide, settings and exit.
- **Efficiency:** Optional low-resource mode, on-demand background polling and repainting, and single-instance protection.

## Screenshots

| Idle | Hover |
|:---:|:---:|
| <img src="https://github.com/user-attachments/assets/4731b016-33af-43bd-9ccc-b1e7b690bed5" alt="Idle clock" width="380"> | <img src="https://github.com/user-attachments/assets/8c1e0cdf-cc53-48e1-b4fc-cbb4075403c7" alt="Hover date, time and battery" width="380"> |

| Charging | On battery | Energy Saver |
|:---:|:---:|:---:|
| <img src="https://github.com/user-attachments/assets/b3be5aeb-3de7-495a-a281-2acf249a315f" alt="Playing music and charging" width="255"> | <img src="https://github.com/user-attachments/assets/a2540830-09a4-433a-abfc-f0ec3327ef02" alt="Playing music on battery" width="255"> | <img src="https://github.com/user-attachments/assets/e40e8ef5-6cfc-4117-8f81-64a179fff99d" alt="Playing music with Energy Saver enabled" width="255"> |

<p align="center"><strong>Dashboard</strong></p>
<p align="center"><img src="https://github.com/user-attachments/assets/7c02a36a-7446-469b-8940-36910054c940" alt="Expanded dashboard with music and volume controls" width="500"></p>

| Calendar | Weather |
|:---:|:---:|
| <img src="https://github.com/user-attachments/assets/8d056a38-236c-4e51-81da-bc384b06a06d" alt="Calendar page" width="390"> | <img src="https://github.com/user-attachments/assets/e9472dbd-589a-4d3e-b297-431a43457e75" alt="Weather page" width="390"> |
| **Timer** | **Stopwatch** |
| <img src="https://github.com/user-attachments/assets/defe3c1d-5ede-43c8-8ecb-3cbb1af65084" alt="Timer page" width="390"> | <img src="https://github.com/user-attachments/assets/2065c1b5-d5e8-4d58-a5ec-894adf598470" alt="Stopwatch page" width="390"> |

## Source code

Read or download the application's source: [main.py](main.py).

Weather uses Open-Meteo HTTPS requests for city searches and forecasts. Preferences are stored locally.

See [CHANGELOG.md](CHANGELOG.md) for changes in each release.

## Performance

These are preliminary observations reported by the developer on the test laptop, **with low-resource mode disabled**. They are Task Manager observations, not controlled benchmarks.

| Metric | Observed value |
|---|---:|
| Idle RAM, after settling | 37.9 MB |
| Active RAM | 43.2 MB |
| Idle CPU | 0–0.3% |
| Highest observed CPU during interaction | 1.9% |
| Initial memory (before settling) | 64 MB |

Resource use will vary with system configuration, media sources and usage. Battery draw and memory-leak resistance have not been established by controlled long-term testing.

## Licence and credits

The original Desktop Island code, documentation and app icon are offered under the [MIT licence](LICENSE). Bundled third-party materials retain their own licences. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

- Created by Sayed Masuk Ahmed.
- Powered by Python, Qt for Python, Windows Runtime, Pycaw and Windows UI Automation.
- Typeface: Inter, under the SIL Open Font License 1.1.
- Weather data: [Open-Meteo](https://open-meteo.com/) (CC BY 4.0; free hosted API is for non-commercial use under its terms).
