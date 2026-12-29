DESKTOP ISLAND — PHASE 8.1
Windows executable build kit

This kit builds the existing Phase 8 app on your Windows PC. It contains
source code, a build helper and an icon; it does NOT contain a prebuilt EXE.
All Phase 8 pages and low-resource settings are preserved. The only runtime
changes are support for windowed Python, a one-shot packaging diagnostic,
and refreshing the launch-at-sign-in path when you save that enabled setting.

BUILD (Windows 11)
1. Exit any running island using its tray icon > Exit.
2. Extract the entire ZIP to a short, writable path, e.g.
   C:\Users\YourName\Desktop\DesktopIslandBuild
3. Double-click Build_Desktop_Island.cmd. Keep the console open.
   It uses Python from PATH (or the Python 3.12 launcher if unavailable).
   If you ran Phase 8 from an activated venv/Conda environment instead,
   activate that same environment, change directory to the extracted folder,
   and run:
       python build_windows.py
4. The builder checks the existing Python packages and Qt Windows plugin,
   installs PyInstaller 6.x if needed, bundles the application, and runs a
   one-shot test of the built EXE. The first build may take several minutes.
5. Wait for BUILD SUCCESSFUL. Open:
       dist\DesktopIsland\DesktopIsland.exe
   Double-click the executable. Do not move the EXE out of its directory!
   The _internal folder contains the Python and Qt runtime and DLLs.

EVERYDAY USE
- Move the ENTIRE dist\DesktopIsland folder to a permanent location, e.g.
  %LOCALAPPDATA%\Programs\DesktopIsland (type this in File Explorer).
  Create a shortcut to DesktopIsland.exe on your desktop if desired.
- Right-click the island or tray icon > Settings. Keep Low-resource mode
  enabled. To launch at Windows sign-in, tick the option and click Save
  after moving the folder. If it was already checked from your script
  version, click Save anyway; this refreshes the registered path.
- All preferences use the existing Windows user settings, including city.
- The build does not sign the EXE. You may encounter a Windows reputation
  warning for an unsigned local build. Do not disable security protections;
  only run builds you created and trust. If blocked by a policy, stop and
  share the warning.
- No Python installation is needed to LAUNCH the built app. However, the
  Windows media, audio and accessibility features still depend on the
  underlying Windows services and compatible media applications.
- To remove the portable app: first untick Launch at Windows sign-in and
  Save, then Exit. Delete the portable folder and any shortcuts you created.
  Saved preferences are kept for future versions.

IF BUILDING FAILS
- Please send a screenshot of the error and relevant files in build_reports.
- If Python modules are missing, activate the same environment that ran
  Phase 8. Alternatively, install the required packages into that Python:
       python -m pip install -r requirements-runtime.txt
  Only use this command if packages are missing; the builder preserves the
  versions of already-working runtime packages.
- If the executable fails to launch or a control does not work, build the
  separate console diagnostic version by opening a terminal in this folder:
       python build_windows.py --console
  Launch dist\DesktopIslandDebug\DesktopIslandDebug.exe from the terminal
  and send the relevant error. Do not enable startup from the debug build.
- build_reports\source-check.json and DesktopIsland-check.json show the
  actual import/Qt smoke-test results. build_reports\build.log records
  the PyInstaller output. Logs can contain local paths; redact as desired.
  The test does not start playback, set volume, make weather requests or
  test live media playback. Verify all controls on your own Windows PC.

DESIGN CHOICE
This uses PyInstaller's one-directory mode, not one-file mode. It'll
probably take more disk space than a Python source file because it
includes the required libraries, but it avoids extracting the libraries
into a temporary directory on every launch. The Phase 8 background
optimisations are unchanged. Actual CPU, RAM and battery usage must
be measured on the Windows laptop.

The package is not a signed installer: it is a self-contained portable
Windows desktop app.
