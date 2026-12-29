"""Build Desktop Island, then package its validated Windows build into one setup EXE."""
import argparse
import ast
import importlib.metadata as metadata
import re
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
REPORTS = ROOT / "build_reports"
RELEASE = ROOT / "release"
SETUP_NAME = "DesktopIslandSetup.exe"


def find_iscc(explicit=None):
    """Resolve a locally installed Inno Setup command-line compiler, never download it."""
    if explicit:
        path = Path(explicit).expanduser()
        if path.is_file():
            return path.resolve()
        raise RuntimeError(f"ISCC.exe not found: {path}")
    path = shutil.which("ISCC.exe")
    if path:
        return Path(path).resolve()
    for env in ("ProgramFiles(x86)", "ProgramFiles", "ProgramW6432", "LOCALAPPDATA"):
        base = os.environ.get(env)
        if not base:
            continue
        base = Path(base)
        locations = (base, base / "Programs")
        for location in locations:
            for version in ("7", "6"):
                candidate = location / f"Inno Setup {version}" / "ISCC.exe"
                if candidate.is_file():
                    return candidate
    # Look up a custom install directory registered by Inno Setup.
    if sys.platform == "win32":
        import winreg
        for hive in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
            for view in (0, winreg.KEY_WOW64_32KEY, winreg.KEY_WOW64_64KEY):
                for version in ("7", "6"):
                    try:
                        key_name = (r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"
                                    + "\\Inno Setup " + version + "_is1")
                        with winreg.OpenKey(hive, key_name, 0,
                                           winreg.KEY_READ | view) as key:
                            folder, _ = winreg.QueryValueEx(key, "InstallLocation")
                        candidate = Path(folder) / "ISCC.exe"
                        if candidate.is_file():
                            return candidate
                    except OSError:
                        continue
    raise RuntimeError(
        "Inno Setup compiler not found. Install Inno Setup from "
        "https://jrsoftware.org/isdl.php and run the builder again. "
        "For a custom path, run: python build_installer.py --iscc "
        '"C:\\path\\to\\ISCC.exe"'
    )


def verify_pe(path):
    if not path.is_file():
        raise RuntimeError(f"Expected Windows executable was not created: {path}")
    with path.open("rb") as f:
        if f.read(2) != b"MZ":
            raise RuntimeError(f"Not a Windows executable: {path}")
        f.seek(0x3C)
        offset = int.from_bytes(f.read(4), "little")
        f.seek(offset)
        if f.read(4) != b"PE\0\0":
            raise RuntimeError(f"Invalid Windows PE header: {path}")
        return int.from_bytes(f.read(2), "little")


def collect_notices(app_dir):
    """Ship available upstream notices and record the exact runtime versions."""
    notices = app_dir / "Third-party notices"
    notices.mkdir(exist_ok=True)
    for filename in ("LICENSE", "THIRD_PARTY_NOTICES.md"):
        shutil.copyfile(ROOT / filename, app_dir / filename)
    source = ast.parse((ROOT / "desktop_island.py").read_text(encoding="utf-8"))
    for node in source.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "INTER_FONT_LICENSE" for t in node.targets
        ):
            (notices / "Inter-OFL.txt").write_text(ast.literal_eval(node.value), encoding="utf-8")
            break
    else:
        raise RuntimeError("Missing embedded Inter font licence.")
    for name in ("LICENSE.txt", "LICENSE"):
        license_file = Path(sys.base_prefix) / name
        if license_file.is_file():
            shutil.copyfile(license_file, notices / "Python-LICENSE.txt")
            break
    requirements = (ROOT / "requirements-runtime.txt").read_text().splitlines()
    packages = [x.strip() for x in requirements if x.strip() and not x.startswith("#")]
    packages += ["PySide6-Essentials", "PySide6-Addons", "shiboken6", "pyinstaller"]
    versions = [
        "Desktop Island - third-party runtime and packaging notices",
        "",
        "Python: " + sys.version.split()[0],
        "Python source: https://www.python.org/downloads/source/",
        "Qt for Python: https://doc.qt.io/qtforpython-6/licenses.html",
        "Qt licensing: https://www.qt.io/licensing/open-source-lgpl-obligations",
        "Qt source: https://download.qt.io/archive/qt/",
        "Qt for Python source: https://download.qt.io/official_releases/QtForPython/",
        "Inter: https://github.com/rsms/inter",
        "",
        "Installed package versions (from the Windows build environment):",
    ]
    for package in dict.fromkeys(packages):
        try:
            dist = metadata.distribution(package)
        except metadata.PackageNotFoundError:
            continue
        versions.append(f"{package}=={dist.version}")
        for entry in dist.files or ():
            basename = entry.name
            lower = basename.lower()
            is_notice = lower.startswith(("license", "licence", "copying", "notice", "copyright"))
            if not is_notice:
                continue
            origin = Path(dist.locate_file(entry))
            if not origin.is_file() or origin.stat().st_size > 10_000_000:
                continue
            safe = re.sub(r"[^A-Za-z0-9._-]", "_", package + "-" + str(entry))
            shutil.copyfile(origin, notices / safe)
    (notices / "Runtime versions and notices.txt").write_text(
        "\n".join(versions) + "\n", encoding="utf-8")
    print("Included third-party notices and runtime version inventory.", flush=True)


def compile_setup(iscc):
    REPORTS.mkdir(exist_ok=True)
    RELEASE.mkdir(exist_ok=True)
    # Use a separate staging output, so an old installer is never mistaken
    # for a successful build and remains intact if compilation fails.
    from tempfile import TemporaryDirectory
    with TemporaryDirectory(prefix="iscc-", dir=ROOT) as staging:
        stage = Path(staging)
        log_path = REPORTS / "installer-build.log"
        cmd = [str(iscc), "-o" + str(stage), str(ROOT / "DesktopIsland.iss")]
        print("\nCompiling the single-file installer...", flush=True)
        with log_path.open("w", encoding="utf-8") as log:
            log.write(subprocess.list2cmdline(cmd) + "\n")
            with subprocess.Popen(cmd, cwd=ROOT, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT, text=True,
                                  encoding="utf-8", errors="replace",
                                  bufsize=1) as process:
                assert process.stdout is not None
                for line in process.stdout:
                    print(line, end="", flush=True)
                    log.write(line)
                if process.wait():
                    raise RuntimeError(f"Installer compilation failed. See {log_path}.")
        setup = stage / SETUP_NAME
        verify_pe(setup)
        output = RELEASE / SETUP_NAME
        # Both locations are on the same filesystem; replace only after
        # a successful compilation and basic executable validation.
        setup.replace(output)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--iscc", help="Path to the installed Inno Setup ISCC.exe compiler")
    args = parser.parse_args()
    if sys.platform != "win32" or sys.version_info < (3, 11):
        raise RuntimeError("Run on Windows using the Python 3.11+ environment used for Phase 8.")
    iscc = find_iscc(args.iscc)
    print("Inno Setup compiler:", iscc, flush=True)
    print("Building and checking the desktop application first...", flush=True)
    result = subprocess.run([sys.executable, str(ROOT / "build_windows.py")], cwd=ROOT)
    if result.returncode:
        raise RuntimeError("Application build or dependency check failed; installer not compiled.")
    app = ROOT / "dist" / "DesktopIsland" / "DesktopIsland.exe"
    if verify_pe(app) != 0x8664:
        raise RuntimeError("This release targets Windows 11 x64. Build with 64-bit x86 Python.")
    if not (app.parent / "_internal").is_dir():
        raise RuntimeError("The packaged application is missing its bundled runtime.")
    collect_notices(app.parent)
    setup = compile_setup(iscc)
    print("\nINSTALLER BUILD SUCCESSFUL")
    print("Single installer:", setup)
    print("Size:", round(setup.stat().st_size / (1024 * 1024), 1), "MB")
    print("This is the only file needed on the destination Windows PC.")
    print("The installer is unsigned. Test installation and removal before distributing it.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as exc:
        print("\nINSTALLER BUILD NOT COMPLETED:", exc, file=sys.stderr)
        sys.exit(1)
