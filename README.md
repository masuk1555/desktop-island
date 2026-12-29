# Desktop Island

**Your desktop essentials, one notch away.**

A lightweight desktop utility for Windows 11, featuring a compact, animated island with a pure-black interface.

## Download

Download `DesktopIslandSetup.exe` from [Releases](../../releases) when the preview is published. Run the installer and follow the prompts. No separate Python installation is required.

Windows 11 (Intel/AMD x64). The first installer is unsigned; Windows may display a reputation warning. Verify the release and SHA-256 checksum before installing.

## Features

- Live clock, battery and Energy Saver status.
- Elastic idle, hover and expanded states.
- Media playback controls, track details, artwork and master volume.
- Calendar and five-day weather forecast.
- Timer, stopwatch and live activity shortcuts.
- System tray, optional launch at sign-in, and low-resource mode.

Scroll to navigate between pages. Click to expand; move away to collapse.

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

Desktop Island is an independent project and is not affiliated with Apple, Google or Microsoft.
