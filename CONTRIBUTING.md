# Contributing

Desktop Island is a small, Windows-specific desktop utility. Contributions that improve reliability, accessibility and resource efficiency are particularly welcome.

## Reporting a bug

Please include:

- Windows edition/build and display scaling.
- Desktop Island version (source or installer).
- Steps to reproduce, expected and actual behaviour.
- If related to media, the music player and its version.
- Relevant error text or screenshots, with personal information removed.

Never include passwords, API keys, private music metadata, or personal paths in public reports.

## Making changes

1. Fork the repository and create a branch.
2. Set up a Windows Python environment using the README.
3. Focus on one change at a time.
4. Test idle, hover, expanded state, auto-collapse, page navigation and the affected controls. Ensure CPU and memory use remain stable.
5. Open a pull request describing the change, validation and known limitations.

Please do not commit virtual environments, compiled installers, logs or build artefacts. Third-party code or assets must be compatible with the project's intended distribution and appropriately attributed.
