"""Build a standalone Windows directory from the user's working Python environment."""
import argparse
import importlib.metadata
import json
from pathlib import Path
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
REPORTS = ROOT / "build_reports"
SOURCE = ROOT / "desktop_island.py"
RUNTIME_REQUIREMENTS = ROOT / "requirements-runtime.txt"


def run_logged(command, log):
    print("\n" + subprocess.list2cmdline([str(arg) for arg in command]), flush=True)
    with log.open("a", encoding="utf-8") as output:
        output.write("\n" + subprocess.list2cmdline([str(arg) for arg in command]) + "\n")
        proc = subprocess.Popen([str(arg) for arg in command], cwd=ROOT,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                text=True, encoding="utf-8", errors="replace", bufsize=1)
        assert proc.stdout is not None
        for line in proc.stdout:
            output.write(line)
            print(line, end="", flush=True)
        code = proc.wait()
    if code:
        raise RuntimeError(f"Command failed with exit code {code}. See {log.name}.")


def check_app(command, report, label, require_frozen):
    if report.exists():
        report.unlink()
    print(f"\n{label} (read-only dependency test)...", flush=True)
    try:
        # Waiting on the process handle also works for a windowed executable.
        completed = subprocess.run([str(x) for x in command] +
                                   ["--bundle-check", str(report)], cwd=ROOT,
                                   timeout=120, check=False)
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError(f"{label} timed out. No app was installed.") from exc
    if not report.is_file():
        raise RuntimeError(f"{label} did not produce a report (exit {completed.returncode}). "
                           "Check that Python and all dependencies are installed.")
    data = json.loads(report.read_text(encoding="utf-8"))
    for name, result in data["checks"].items():
        print(f"  {'OK' if result['ok'] else 'FAILED'}: {name}")
        if not result["ok"]:
            print(f"      {result.get('error', '')}")
    if completed.returncode or not data["ok"] or data["packaged"] != require_frozen:
        raise RuntimeError(f"{label} failed. See {report}.")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--console", action="store_true",
                        help="Build a separate diagnostic console version.")
    args = parser.parse_args()
    if sys.platform != "win32" or sys.version_info < (3, 11):
        raise RuntimeError("Run this on Windows with the same Python 3.11+ environment "
                           "that was used for Phase 8 (Python 3.12 recommended).")
    if not SOURCE.is_file() or not (ROOT / "desktop_island.ico").is_file():
        raise RuntimeError("Extract the whole ZIP before running the builder.")
    REPORTS.mkdir(exist_ok=True)
    log = REPORTS / ("debug-build.log" if args.console else "build.log")
    log.write_text(f"Windows: {platform.platform()}\nPython: {sys.executable}\n"
                   f"Version: {sys.version}\n", encoding="utf-8")
    print("Desktop Island | Windows executable builder")
    print("Python:", sys.executable)
    print("This uses your existing Phase 8 dependencies. No administrator access is needed.")
    # Do not upgrade/reinstall the working runtime automatically.
    try:
        preflight = check_app([sys.executable, SOURCE], REPORTS / "source-check.json",
                              "Source", require_frozen=False)
    except RuntimeError:
        print("\nIf a runtime package is missing, activate the Python environment you "
              "used for Phase 8. To install missing packages in this interpreter, run:")
        print(subprocess.list2cmdline([sys.executable, "-m", "pip", "install",
                                     "-r", str(RUNTIME_REQUIREMENTS)]))
        raise

    try:
        installed = importlib.metadata.version("pyinstaller")
    except importlib.metadata.PackageNotFoundError:
        installed = ""
    if not installed or not installed.startswith("6."):
        print("\nInstalling PyInstaller 6.x (build tool only)...", flush=True)
        run_logged([sys.executable, "-m", "pip", "install", "pyinstaller>=6,<7"], log)
        importlib.invalidate_caches()

    name = "DesktopIslandDebug" if args.console else "DesktopIsland"
    options = [
        sys.executable, "-m", "PyInstaller",
        "--onedir", "--console" if args.console else "--windowed",
        "--noconfirm", "--clean", "--noupx",
        "--name", name,
        "--icon", str(ROOT / "desktop_island.ico"),
        "--distpath", str(ROOT / "dist"),
        "--workpath", str(ROOT / "build"),
        "--specpath", str(ROOT / "build"),
        "--collect-submodules", "pycaw",
        "--collect-submodules", "uiautomation",
        "--collect-submodules", "comtypes.gen",
        "--exclude-module", "PyQt5", "--exclude-module", "PyQt6",
        "--exclude-module", "PySide2",
    ]
    # Include actual native WinRT projections and generated COM wrappers loaded
    # during the source test, not every unrelated WinRT namespace on the PC.
    hidden = set(preflight["dynamic_modules"])
    hidden.update(("winrt.system", "winrt.windows.foundation",
                   "winrt.windows.foundation.collections", "winrt.windows.media",
                   "winrt.windows.storage.streams", "winrt.windows.media.control",
                   "comtypes.gen.UIAutomationClient", "comtypes.client",
                   "pycaw.pycaw", "uiautomation"))
    # winrt.system is needed by recent projections, but old versions may not
    # expose it. Only add it when present.
    if "winrt.system" not in preflight["dynamic_modules"]:
        hidden.discard("winrt.system")
    for module in sorted(hidden):
        options.extend(("--hidden-import", module))
    options.append(str(SOURCE))
    (ROOT / "build").mkdir(exist_ok=True)
    print("\nBuilding... this may take several minutes.", flush=True)
    run_logged(options, log)
    exe = ROOT / "dist" / name / (name + ".exe")
    if not exe.is_file():
        raise RuntimeError("PyInstaller completed but the expected executable is missing.")
    # Confirm the binary is a PE executable, not a placeholder.
    with exe.open("rb") as f:
        if f.read(2) != b"MZ":
            raise RuntimeError("The build output is not a Windows executable.")
    check_app([exe], REPORTS / (name + "-check.json"),
              "Packaged executable", require_frozen=True)
    print("\nBUILD SUCCESSFUL")
    print("Executable:", exe)
    print("Keep the complete folder, including _internal. Close any older island before launching.")
    print("After moving the folder to its permanent location, enable or re-save launch at sign-in.")
    print("No console is shown during normal use." if not args.console else
          "This debug version intentionally has a console.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (RuntimeError, OSError, ValueError, subprocess.SubprocessError) as exc:
        print("\nBUILD NOT COMPLETED:", exc, file=sys.stderr)
        sys.exit(1)
