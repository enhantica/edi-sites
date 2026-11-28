Canonical page: https://easydiffraction.org/changelog/

# What's new

Changes in published EasyDiffraction releases, newest first. The labels show which part of EasyDiffraction a change affects:

- **:fa5-desktop: desktop**{ .ed-release-interface } Affects the EasyDiffraction desktop app
- **:fa5-globe: web**{ .ed-release-interface } Affects the EasyDiffraction web app
- **:simple-python: py**{ .ed-release-interface } Affects the Python API in scripts or notebooks
- **:simple-python: cli-py**{ .ed-release-interface } Affects the CLI installed from the Python package
- **:fa5-terminal: cli**{ .ed-release-interface } Affects the standalone CLI executable

## [v26.17 · 27 Nov 2026](https://github.com/enhantica/edi/releases/tag/v26.17)

**Added**

- Clicks on the web page are no longer lost; fixes in the assistant, Scan and Analysis; a smoother installer; short version numbers ([#189](https://github.com/enhantica/edi/pull/189)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface }

**Fixed**

- Switching to time-of-flight no longer closes the app ([#177](https://github.com/enhantica/edi/pull/177)) **:fa5-desktop: desktop**{ .ed-release-interface }
- Update the Maintenance Tool's pages with each release ([#195](https://github.com/enhantica/edi/pull/195)) **:fa5-desktop: desktop**{ .ed-release-interface }
- Installed 2026.11 versions see the update to 26.17 ([#196](https://github.com/enhantica/edi/pull/196)) **:fa5-desktop: desktop**{ .ed-release-interface }

**Changed**

- Windows installers are tested in full again before each release ([#192](https://github.com/enhantica/edi/pull/192)) **:fa5-desktop: desktop**{ .ed-release-interface }

<!-- edi release date 2026-11-27 -->

---

## [v2026.11.31 · 25 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.31)

**Fixed**

- Typing a value replaces the old one ([#178](https://github.com/enhantica/edi/pull/178)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface }

**Known issues**

- On macOS, the app may close when a new experiment is switched to time-of-flight. Save the project first. `desktop`
- In the web app, when a screen reader or another accessibility tool is active, a click made within about a second after a project opens may be ignored. `web`

<!-- edi release date 2026-11-25 -->

---

## [v2026.11.30 · 25 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.30)

**Added**

- Faster app, layout that fits the window and working tutorials ([#94](https://github.com/enhantica/edi/pull/94)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface }
- Load and save projects from other programs ([#154](https://github.com/enhantica/edi/pull/154)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface }

**Fixed**

- Fix reading of magnetic structures, form factors and CIF files ([#104](https://github.com/enhantica/edi/pull/104)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface }
- Shorter installers, larger cells and R-factors for each fitted point ([#156](https://github.com/enhantica/edi/pull/156)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface }

**Known issues**

- When editing a value in a table, select it first (Ctrl+A or Cmd+A): a number you type is put in front of the old one, and the app refuses it. A fix is on the way. `desktop` `web`
- In the web app, when a screen reader or another accessibility tool is active, a click made within about a second after a project opens may be ignored. `web`

<!-- edi release date 2026-11-25 -->

---

## [v2026.11.29 · 19 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.29)

**Fixed**

- Calculate linked structure edits once and refresh the docs ([#102](https://github.com/enhantica/edi/pull/102)) **:fa5-desktop: desktop**{ .ed-release-interface }

<!-- edi release date 2026-11-19 -->

---

## [v2026.11.28 · 19 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.28)

**Fixed**

- Fix a chart hover crash and fit results sizing loops ([#100](https://github.com/enhantica/edi/pull/100)) **:fa5-desktop: desktop**{ .ed-release-interface }

<!-- edi release date 2026-11-19 -->

---

## [v2026.11.27 · 19 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.27)

**Added**

- Signed installers, magnetic structures, untitled projects and fixes ([#89](https://github.com/enhantica/edi/pull/89)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface }

**Fixed**

- Let the assistant load data through the Experiments group ([#96](https://github.com/enhantica/edi/pull/96)) **:fa5-desktop: desktop**{ .ed-release-interface }
- Let the assistant search aliases by full name ([#97](https://github.com/enhantica/edi/pull/97)) **:fa5-desktop: desktop**{ .ed-release-interface }
- Accept native line endings in the runtime checker on Windows ([#98](https://github.com/enhantica/edi/pull/98)) **:fa5-desktop: desktop**{ .ed-release-interface }
- Open older magnetic projects again ([#99](https://github.com/enhantica/edi/pull/99)) **:fa5-desktop: desktop**{ .ed-release-interface }

<!-- edi release date 2026-11-19 -->

---

## [v2026.11.24 · 18 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.24)

**Added**

- Signed installers, series fits, complete pages and fitting fixes ([#91](https://github.com/enhantica/edi/pull/91)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface } **:simple-python: py**{ .ed-release-interface } **:fa5-terminal: cli**{ .ed-release-interface }

**Fixed**

- Allow the Windows API set the crysta runtime imports ([#93](https://github.com/enhantica/edi/pull/93)) **:fa5-desktop: desktop**{ .ed-release-interface }

**Changed**

- Show the contributors on the About page ([#84](https://github.com/enhantica/edi/pull/84)) **:fa5-globe: web**{ .ed-release-interface }
- Publish main only to the public hosts ([#86](https://github.com/enhantica/edi/pull/86)) **:fa5-globe: web**{ .ed-release-interface }

<!-- edi release date 2026-11-18 -->

---

## [v2026.11.22 · 17 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.22)

**Added**

- Sign the installers and command-line tools on macOS and Windows ([#82](https://github.com/enhantica/edi/pull/82)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface } **:fa5-terminal: cli**{ .ed-release-interface }

**Fixed**

- Point the Pages check's fake web app at its multithread kit ([#80](https://github.com/enhantica/edi/pull/80)) **:fa5-globe: web**{ .ed-release-interface }
- Ship a separately signed maintenance tool on macOS ([#83](https://github.com/enhantica/edi/pull/83)) **:fa5-desktop: desktop**{ .ed-release-interface }

<!-- edi release date 2026-11-17 -->

---

## [v2026.11.20 · 16 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.20)

**Added**

- Faster fits, selectable stop rules, ABSCOR2 removed ([#24](https://github.com/enhantica/edi/pull/24)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface } **:simple-python: py**{ .ed-release-interface } **:simple-python: cli-py**{ .ed-release-interface } **:fa5-terminal: cli**{ .ed-release-interface }
- Survey, intro animation, merged title bar and Auto fits ([#73](https://github.com/enhantica/edi/pull/73)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface } **:simple-python: py**{ .ed-release-interface } **:simple-python: cli-py**{ .ed-release-interface } **:fa5-terminal: cli**{ .ed-release-interface }

**Fixed**

- Install the smoke-test wheel with its declared dependencies ([#75](https://github.com/enhantica/edi/pull/75)) **:simple-python: py**{ .ed-release-interface }
- Keep the environment lib directory on the macOS CLI link path ([#76](https://github.com/enhantica/edi/pull/76)) **:fa5-terminal: cli**{ .ed-release-interface }
- Link only the SDK's sleef into the macOS CLI ([#77](https://github.com/enhantica/edi/pull/77)) **:fa5-terminal: cli**{ .ed-release-interface }
- Admit the system libc++abi in the macOS CLI runtime check ([#78](https://github.com/enhantica/edi/pull/78)) **:fa5-terminal: cli**{ .ed-release-interface }
- Skip a macOS library's own install name in the dependency checks ([#79](https://github.com/enhantica/edi/pull/79)) **:fa5-terminal: cli**{ .ed-release-interface }

<!-- edi release date 2026-11-16 -->

---

## [v2026.11.14 · 13 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.14)

**Fixed**

- Improve scan responsiveness and fit progress reporting ([#64](https://github.com/enhantica/edi/pull/64)) **:fa5-desktop: desktop**{ .ed-release-interface }

<!-- edi release date 2026-11-13 -->

---

## [v2026.11.13 · 12 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.13)

**Fixed**

- Fix the assistant on Windows; install EasyDiffraction with shortcuts ([#60](https://github.com/enhantica/edi/pull/60)) **:fa5-desktop: desktop**{ .ed-release-interface }

**Changed**

- New tutorial screenshots in the docs ([#57](https://github.com/enhantica/edi/pull/57)) **:fa5-desktop: desktop**{ .ed-release-interface }
- Start the Windows installer from Command Prompt when Run anyway is missing ([#58](https://github.com/enhantica/edi/pull/58)) **:fa5-desktop: desktop**{ .ed-release-interface }

<!-- edi release date 2026-11-12 -->

---

## [v2026.11.12 · 12 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.12)

**Added**

- Tutorials in fewer clear steps, consistent numbers and GUI fixes ([#55](https://github.com/enhantica/edi/pull/55)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface }

**Fixed**

- Export ENV so the web app can show its release version ([#53](https://github.com/enhantica/edi/pull/53)) **:fa5-globe: web**{ .ed-release-interface }

<!-- edi release date 2026-11-12 -->

---

## [v2026.11.11 · 11 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.11)

**Fixed**

- Find Qt from the macOS assistant guard ([#49](https://github.com/enhantica/edi/pull/49)) **:fa5-desktop: desktop**{ .ed-release-interface }

<!-- edi release date 2026-11-11 -->

---

## [v2026.11.10 · 11 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.10)

**Added**

- Survey notice, download buttons, assistant start errors and tags ([#48](https://github.com/enhantica/edi/pull/48)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface }

<!-- edi release date 2026-11-11 -->

---

## [v2026.11.9 · 11 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.9)

**Added**

- Docs screenshots, tutorial fixes and edi's DOI ([#45](https://github.com/enhantica/edi/pull/45)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface } **:simple-python: py**{ .ed-release-interface }

<!-- edi release date 2026-11-11 -->

---

## [v2026.11.8 · 11 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.8)

**Added**

- Survey, GUI and docs updates for the next release ([#34](https://github.com/enhantica/edi/pull/34)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface } **:simple-python: py**{ .ed-release-interface }

<!-- edi release date 2026-11-11 -->

---

## [v2026.11.0 · 10 Nov 2026](https://github.com/enhantica/edi/releases/tag/v2026.11.0)

**Added**

- This is the first release of the new EasyDiffraction, based on crysta ([#3](https://github.com/enhantica/edi/pull/3)) **:fa5-desktop: desktop**{ .ed-release-interface } **:fa5-globe: web**{ .ed-release-interface } **:simple-python: py**{ .ed-release-interface } **:simple-python: cli-py**{ .ed-release-interface } **:fa5-terminal: cli**{ .ed-release-interface }

<!-- edi release date 2026-11-10 -->
