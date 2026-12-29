# Release checklist

Do not publish a binary solely because it compiles. The application is tested on one laptop so far.

## Prepare and verify

- Build on Intel/AMD x64 Windows 11 using the documented Python and Inno Setup versions.
- Record exact dependency versions and the matching source revision. Keep the generated runtime inventory.
- Review every bundled dependency, especially the Qt/PySide6/Shiboken6 libraries, font and installer tooling. Supply complete corresponding source for applicable LGPL libraries as required (or an applicable compliant offer/access mechanism). Include required notices, license texts and library replacement instructions. Review the actual libraries shipped, not just the packages installed in the environment. See the upstream links in THIRD_PARTY_NOTICES.md.
- Check weather service terms and attribution for intended distribution.
- Test setup/uninstall and launch on a separate clean Windows PC without Python; check display scaling, media/source switching, battery, weather, timer, stopwatch, startup and tray.
- Verify memory and CPU after extended idle and active sessions; do not claim measured battery savings without a comparison.

## Produce a release asset

Run the installer builder from the repository's source directory and locate `release\DesktopIslandSetup.exe`.

In PowerShell, from the repository root, compute its digest:

```powershell
(Get-FileHash .\release\DesktopIslandSetup.exe -Algorithm SHA256).Hash
```

Keep the checksum, source revision, build inventory, and required licence/source materials with the release. The installer is unsigned unless you sign it separately; do not claim it is signed.

## Publish on GitHub

- Commit source, docs and licence; exclude `build`, `dist`, `release`, `build_reports`, and the virtual environment.
- For the first public test build, use tag `v1.0.0-rc.1`, title **Desktop Island 1.0 — Preview**, and mark it as a pre-release.
- Attach the executable via GitHub Releases (not as a repository file). Attach any required corresponding-source distribution and verification materials.
- Use the release notes from CHANGELOG.md and add exact compatibility, known issues and SHA-256.
- After satisfactory testing and licence review, create a final `v1.0.0` release from the verified revision.
