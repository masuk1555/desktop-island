# Third-party notices

The project's MIT licence applies to its original code, documentation and icon; it does not relicense any dependency, font, external data, or packaging tool.

- **Inter** — Copyright 2020 The Inter Project Authors. The embedded, unmodified font files are licensed under the SIL Open Font License 1.1. See [INTER-LICENSE.txt](INTER-LICENSE.txt), also embedded in the application source, and [upstream](https://github.com/rsms/inter).
- **Qt for Python (PySide6 / Shiboken6) and Qt** — upstream licence terms for the applicable components; see [Qt for Python licences](https://doc.qt.io/qtforpython-6/licenses.html) and [Qt LGPL/GPL obligations](https://www.qt.io/development/open-source-lgpl-obligations). Check the exact Qt modules and versions in each distribution. The build uses a folder-based runtime with shared libraries.
- **Python and other runtime packages** — each retains its upstream licence. See `requirements-runtime.txt`. The installer builder copies available package licence texts and the exact version inventory into the installed Third-party notices folder. These automated notices alone do not guarantee redistribution compliance.
- **PyInstaller and Inno Setup** — packaging tools governed by their respective upstream terms, which must also be reviewed when distributing installer output.
- **Weather** — data from [Open-Meteo](https://open-meteo.com/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The hosted free service is intended for non-commercial use under its [terms](https://open-meteo.com/en/terms); use an appropriate service plan or alternative before commercial use.

Before publicly distributing an installer, verify all the actual packaged component licences and meet any corresponding-source, notices, and library replacement obligations. See [RELEASING.md](RELEASING.md).
