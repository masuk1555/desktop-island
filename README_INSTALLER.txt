DESKTOP ISLAND 1.0 — SINGLE-FILE INSTALLER BUILD KIT

The final output is DesktopIslandSetup.exe. This one file contains the entire
Windows app and its required runtime. The destination computer does not need
Python, PyInstaller or Inno Setup.

The ZIP itself is the BUILD KIT, not a compiled installer. The compilation
must be run on Windows using the working Python environment for Desktop Island.
This release targets Windows 11 on Intel/AMD 64-bit PCs (not ARM or 32-bit).

BUILD ONCE ON YOUR LAPTOP

1. If the old Python or portable version is running, exit it. If you enabled
   launch at sign-in for that old copy, disable the option and save before
   exiting. This avoids launching two versions on future sign-ins.
2. Install Inno Setup from the official website:
   https://jrsoftware.org/isdl.php
   Use the current Windows version (Inno Setup 6 or 7).
3. Extract this entire ZIP.
4. Double-click Build_Installer.cmd in the extracted folder.
   If you used a Python virtual/Conda environment for the previous version,
   activate that environment and run:
       python build_installer.py
   If Inno Setup was installed in an unusual folder:
       python build_installer.py --iscc "C:\path\to\ISCC.exe"
5. Wait until "INSTALLER BUILD SUCCESSFUL" appears.
   The only file you need to keep or send to another Windows PC is:
       release\DesktopIslandSetup.exe

The app builder uses the existing Phase 8 runtime packages and installs
PyInstaller 6.x only if necessary. It runs a packaged dependency smoke test
before compiling the installer. The installer compiler doesn't install the
app automatically. The build logs are in build_reports.

INSTALL

Double-click DesktopIslandSetup.exe, choose whether to create a desktop
shortcut, then click Install and Finish. The installer adds Desktop Island
to the Windows Start Menu and Installed Apps list, and offers to launch it.
No administrator rights are required: the default installation folder is
%LOCALAPPDATA%\Programs\DesktopIsland.

After installation, if you want launch at sign-in, open the island's Settings,
tick the option, and save. Low-resource mode is enabled by default (existing
app settings are retained). The installer creates no new startup entry.

REMOVE OR UPDATE

Use Settings > Apps > Installed apps > Desktop Island > Uninstall.
First exit the island via its tray menu. Setup checks a passive mutex to
detect a running installed application, without adding runtime polling.
The uninstaller removes the installed executable and shortcuts and removes
the matching startup entry, if present. It intentionally retains the
existing per-user preferences so a reinstall can restore your city/settings.
A separate portable copy or Python script is not deleted.

DESIGN DECISION

The INSTALLER is a single executable; the installed program uses a
folder-based runtime. This avoids re-extracting Qt/Python libraries each time
the island starts and preserves the Phase 8 background resource optimisations.
It does not guarantee lower RAM or battery usage than the existing version.

NOTES

- The installer includes available package licence notices and a runtime
  version inventory. Before public redistribution, review and fulfil the
  third-party licence requirements, including Qt/PySide6 and any applicable
  corresponding-source obligations. See the installed Third-party notices
  folder and https://doc.qt.io/qtforpython-6/licenses.html.
- The build is unsigned. Windows may show a reputation/security warning for
  an unsigned app; do not disable system security protections.
- Check install, launch, music seek, volume, timer, weather, energy saver,
  startup and uninstall on Windows after building. The source and packaging
  configuration were statically validated; actual Windows compilation and
  installation need to be verified on your laptop.
- If something fails, send the relevant error and build_reports log. The
  original portable-build instructions are in README.txt.
