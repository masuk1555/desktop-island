# Desktop Island

**Your desktop essentials, one notch away.**

A lightweight, open-source desktop utility for Windows 11 that places a compact, animated island at the top of your screen. It combines everyday controls in a single pure-black interface designed to look especially good on OLED displays.

The project began as a small experiment inspired by the idea of a dynamic desktop notch. It grew into an independent Windows application, with its own visual design and native system integrations.

## Features

- **Clock and battery:** Compact clock, live battery level, charging and Windows Energy Saver status.
- **Elastic interactions:** Hover to reveal more information; click to expand; move away to collapse.
- **Media controls:** Track details, album artwork, animated playback indicator, play/pause, track navigation and draggable seeking when the media source supports it. Windows master volume and mute are also available.
- **Calendar:** Interactive monthly calendar with red date accents.
- **Weather:** City selection, current conditions and a five-day forecast powered by Open-Meteo.
- **Timer and stopwatch:** Countdown, alert and lap timing; live activity shortcuts remain accessible in the compact state.
- **Customisation:** System tray, launch at sign-in, clock format, island position and optional OLED pixel shift.
- **Low-resource mode:** Reduces background polling and unnecessary repainting.

Scroll down or up to switch between the dashboard, calendar, weather, timer and stopwatch. The vertical page indicators double as shortcuts.

## Compatibility

- Windows 11, Intel/AMD x64 (64-bit).
- Tested by the project developer on an HP Pavilion Plus 14, with an Intel Core i5-13500H, 16 GB RAM and a 2.8K OLED display.
- Music control depends on the player's support for Windows media sessions. Apple Music seeking uses a Windows accessibility fallback when necessary; compatibility may change with app updates.
- ARM and other Windows versions have not been validated.

## Install

When an installer has been published, open the **Releases** section of this repository and download the `DesktopIslandSetup.exe` asset. Run it and follow the setup prompts.

The installer contains the Python and Qt runtime and installs per user. Destination PCs do not need Python or Inno Setup. Launch Desktop Island from the Start menu, or enable launch at sign-in in its settings.

Uninstall via **Settings → Apps → Installed apps → Desktop Island**. Exit the app via its system tray menu first. User preferences are retained intentionally.

The initial build is unsigned; Windows may show a reputation warning. Verify the release source and checksum. Do not disable security protections.

If an installer is not yet published, build from source using the instructions below.

## Run from source

Use 64-bit CPython 3.12 on Windows 11:

```cmd
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-runtime.txt
.venv\Scripts\python.exe desktop_island.py
```

If the Windows Python launcher is unavailable, create the virtual environment using your installed 64-bit Python 3.12 executable instead.

## Build the installer

1. Install [Inno Setup](https://jrsoftware.org/isdl.php).
2. Install the runtime dependencies using the instructions above.
3. Close any running Desktop Island instance.
4. From the repository root, run:

```cmd
.venv\Scripts\python.exe build_installer.py
```

The builder validates the source dependencies, builds the folder-based app with PyInstaller, checks the packaged dependencies and then compiles a single installer into `release\DesktopIslandSetup.exe`. See [README_INSTALLER.txt](README_INSTALLER.txt) for troubleshooting.

A folder-based runtime avoids extracting the Python and Qt libraries on every app launch. Only the setup file needs to be distributed. See [RELEASING.md](RELEASING.md) before publishing binaries.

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

## Privacy

Settings are stored locally using Qt settings. Launch at sign-in is optional and uses a per-user Windows startup entry. Media and audio integrations access local Windows session information. Weather uses Open-Meteo HTTPS requests for city search and forecasts, sending the search text or selected city's coordinates; internet access is required for weather. No separate telemetry or analytics integration is included in this source.

## Contributing

Feedback, reproducible issue reports and contributions are welcome. Please see [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence and credits

The original Desktop Island code, documentation and app icon are offered under the [MIT licence](LICENSE). Bundled third-party materials retain their own licences. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

- Created by Sayed Masuk Ahmed.
- Powered by Python, Qt for Python, Windows Runtime, Pycaw and Windows UI Automation.
- Typeface: Inter, under the SIL Open Font License 1.1.
- Weather data: [Open-Meteo](https://open-meteo.com/) (CC BY 4.0; free hosted API is for non-commercial use under its terms).

Desktop Island is an independent project and is not affiliated with Apple, Google or Microsoft.
