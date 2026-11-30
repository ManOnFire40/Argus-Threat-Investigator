ARGUS THREAT INVESTIGATOR
Parse JSON logs (saved as .txt/.json/.jsonl), choose any properties, group by any property.

FILES
  argus.html     The GUI (works alone in any browser, offline)
  argus.py       Desktop launcher: shows argus.html in a native window (pywebview + Edge WebView2)
  argus.ico      Argus logo (exe icon); argus_logo.png is the same logo as an image
  build_exe.bat  Builds "Argus Threat Investigator.exe" on Windows
  .github\workflows\build.yml  Same build in GitHub Actions (no local setup)
  argus_tk.py    Older all-Python (tkinter) version, kept as a fallback

RUN FROM SOURCE        pip install pywebview   then   python argus.py
BUILD THE EXE (local)  Install Python 3.9-3.13, then double-click build_exe.bat
BUILD THE EXE (cloud)  Push this folder to GitHub, Actions > Build Argus Threat Investigator > Run workflow,
                       then download the Argus-Threat-Investigator artifact.
NOTE  Needs the Microsoft Edge WebView2 Runtime (included with Windows 11 and up-to-date Windows 10).
