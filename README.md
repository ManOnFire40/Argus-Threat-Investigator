<p align="center">
  <img src="argus_logo.png" alt="Argus Threat Investigator logo" width="160">
</p>

<h1 align="center">Argus Threat Investigator</h1>

<p align="center"><b>Threat hunting and detection engineering for Kaspersky EDR raw logs</b></p>

Argus is an analysis tool for threat hunters and detection engineers who work with Kaspersky EDR. It turns a raw Kaspersky EDR JSON log into a table you can filter, group and summarise in seconds, with no SIEM query and no script. It suits analysts who receive logs as a JSON file saved in a `.txt` document and need to see patterns across thousands of events.

Argus parses every property in the file, including nested ones, and lets you group by any of them. Grouping works like the Group By view in IBM QRadar: one row per group, a Count column, and unique-value counts for the other columns.

- **Runs locally.** No network requests, no telemetry. Data stays in memory only.
- **Two ways to run.** A single HTML page that opens in any browser, and a Windows executable that shows the same page in its own window.
- **No dependencies in the page.** All code is in one file, so it works offline.

## Contents

1. [Quick start](#quick-start)
2. [Building the Windows executable](#building-the-windows-executable)
3. [Loading data](#loading-data)
4. [The interface](#the-interface)
5. [Grouping](#grouping)
6. [Hunting and detection recipes](#hunting-and-detection-recipes)
7. [Files in this folder](#files-in-this-folder)
8. [Privacy and security](#privacy-and-security)
9. [Filters, search and raw logs](#filters-search-and-raw-logs)
10. [Multiple files and comparison](#multiple-files-and-comparison)
11. [Export](#export)
12. [Limitations](#limitations)
13. [Troubleshooting](#troubleshooting)
14. [Roadmap](#roadmap)
15. [License](#license)

## Quick start

| Option | What you need | Steps |
| --- | --- | --- |
| Browser | Any modern browser | Double-click `argus.html` |
| Run from source | Python 3.9 to 3.13 and `pip install pywebview` | Run `python argus.py` |
| Windows executable | Python 3.9 to 3.13, internet for the first build | Run `build_exe.bat` |
| Cloud build | A GitHub repository | Push the folder, then run the workflow in Actions |

Then load a log: click **Open file**, drag a file onto the start screen, or paste JSON into the box. **Try sample data** loads a small demo set.

## Building the Windows executable

1. Extract the whole zip. Do not run `build_exe.bat` from inside the zip.
2. Make sure `argus.py`, `argus.html`, `argus.ico` and `build_exe.bat` are in one folder.
3. Double-click `build_exe.bat`. It checks that the files exist and are not empty, finds Python, installs PyInstaller and pywebview, and builds.
4. Take the result from `dist\Argus Threat Investigator.exe`. It carries the Argus logo.

The script writes a full log to `build_log.txt` in the same folder. If it stops, the message on screen and that log say why.

**Requirements on the machine that runs the exe:** the Microsoft Edge WebView2 Runtime. It is included in Windows 11 and in up-to-date Windows 10.

**Cloud build (nothing installed locally):** push this folder to a GitHub repository, open **Actions**, choose **Build Argus Threat Investigator**, click **Run workflow**, and download the `Argus-Threat-Investigator` artifact from the finished run.

## Loading data

Argus accepts these layouts:

| Layout | Example | How Argus reads it |
| --- | --- | --- |
| Array of records | `[{...}, {...}]` | One row per record |
| Object holding an array | `{"events": [{...}]}` | Uses the largest array of objects |
| One object per line (JSON Lines) | one `{...}` per line | One row per line |
| A single object | `{...}` | One row |

A file with a byte order mark is accepted. If the text is not valid JSON, the parser message appears on the start screen.

Nested data is flattened into one column per property:

- Nested objects become dot paths, for example `Process.Name`.
- Arrays of objects become indexed paths, for example `items[0].path`.
- Arrays of plain values are joined into one cell with commas.
- The property list contains every key seen in any record. Records that lack a key show an empty cell.

## The interface

The screen has a header with the main controls, a **Properties** sidebar on the left, and the results on the right.

| Control | What it does |
| --- | --- |
| Open file | Loads a JSON or JSON Lines file (`.txt`, `.json`, `.jsonl`, `.ndjson`, `.log`) |
| Group by, Then by | Counts events per value of one or two properties |
| Summary by | Groups on several properties and summarises the other columns |
| Search values | Keeps only records where any property contains the text. Grouping counts reflect the filter |
| Copy CSV | Copies the current view to the clipboard |
| New file | Returns to the start screen |

**Properties sidebar.** It lists every property in the file. Each row shows the number of unique values and the percentage of records that have a value, with a thin bar for the fill rate. Click a row to show or hide that column. Use the filter box to find a property by name. **Show all** and **Hide all** act on every property. The header shows how many are currently shown. The **Group** button on a row groups by that property and reads **Grouped** while it is a grouping key.

**Table.** Click a column header to sort, and click again to reverse. The first 200 rows are drawn; **Show more** adds 300 at a time. Long values are cut with an ellipsis, and hovering a cell shows the full value.

## Grouping

Argus has two grouping views, and only one is active at a time.

| View | Choose it with | You get |
| --- | --- | --- |
| Count view | Group by, and optionally Then by | One row per value or pair of values, with Count, a bar and Percent |
| Summary view | Summary by, ticking any number of properties | One row per combination, one column per other property, and a Count column |

### Count view

Pick a property in **Group by**. Add a second in **Then by** to count each combination, for example `HostName` then `EventType`. Rows are sorted by Count, highest first. Click Count, Percent or a key column to re-sort, and click again to reverse.

Click any row to list its events. A chip shows the filter and **Back to groups** returns you to the counts. Missing values appear as `(empty)`.

### Summary view

Open **Summary by** and tick the properties to group on. Selected properties appear as chips at the top of the panel, in column order, each with an × to remove it. Every property shown in the sidebar becomes a summary column, and each column header has its own aggregation menu.

| Aggregation | Result for each group |
| --- | --- |
| Unique Count (default) | The value itself when there is one, or a **Multiple (N)** link when there are N different values |
| Minimum | The lowest value. Dates and numbers compare as dates and numbers |
| Maximum | The highest value |
| Sum | The total of the numeric values |
| Average | The mean of the numeric values, to two decimals |
| Count | How many records have a value |

Click **Multiple (N)** to expand the distinct values with how often each occurs. The first 25 are listed. Click a row elsewhere to open its events. Sort by clicking any header, including the summary columns. Up to 1,000 groups are listed, so use search to narrow larger results.

### Copy CSV

What is copied depends on the view:

- Plain table: the visible columns for every matching record.
- Count view: the group values, Count and Percent.
- Summary view: the group values, one column per summary, and Count. Multiple values are joined with `;`.
- Inside a group's events: that group's records.

## Hunting and detection recipes

These recipes use property names seen in Kaspersky EDR process events, such as `StartupParameters`, `ParentFileFullName`, `ParentMd5`, `HostName` and `ReceivedTimestamp`. Your export may name fields differently, so pick the closest property from the sidebar.

| Goal | Setup | How to read it |
| --- | --- | --- |
| Find rare command lines (least-frequency analysis) | Group by `StartupParameters`, then click Count once to sort ascending | Rows with a Count of 1 or 2 are the rarest command lines and the first to review |
| See which parents launch which processes | Group by `ParentFileFullName`, Then by the property that holds the child process path | A high count is normal behaviour. An unusual parent and child pair stands out |
| Scope a host | Summary by `HostName`, leave the other columns on Unique Count | Multiple (N) shows how many distinct values each property has on that host |
| First seen and last seen for a hash | Summary by `ParentMd5`. Set `ReceivedTimestamp` to Minimum, then to Maximum | The time span shows how long the binary has been active |
| Estimate rule volume before deploying | Group by the fields a detection would match on | Count and Percent show how noisy the rule would be on this sample |
| Drill into a suspicious group | Click the row | The group's events open, with the filter shown as a chip |

A useful sequence is to narrow with **Search values** first, for example a suspicious executable name, then group the filtered set. Counts always reflect the search, so you can see how one indicator is distributed across hosts and command lines.

## Files in this folder

| File | Purpose |
| --- | --- |
| `argus.html` | The complete tool: interface, parser, grouping and summaries in one file with no dependencies |
| `argus.py` | Launcher. Uses pywebview to show `argus.html` in a window backed by Microsoft Edge WebView2 |
| `argus.ico` | The Argus logo used as the executable icon |
| `argus_logo.png` | The same logo as an image |
| `build_exe.bat` | Checks the files, installs PyInstaller and pywebview, and builds the executable |
| `.github/workflows/build.yml` | Builds the same executable on a Windows runner in GitHub Actions |
| `argus_tk.py` | Older all-Python tkinter version, kept as a fallback with no WebView2 requirement |
| `README.md` | This document |

The build packs `argus.html` into a single `.exe` with PyInstaller's `--add-data` option and sets the name to **Argus Threat Investigator**. At run time the launcher reads the page from its bundled copy and opens a 1280 by 820 window.

## Privacy and security

Your logs never leave your machine. The page loads no external scripts, fonts or images, makes no network requests and has no telemetry. Data is held in memory only and is gone when you close the window or load another file.

EDR telemetry is sensitive, so handle the file and the executable accordingly:

- **Clipboard.** Copy CSV places the current view on the system clipboard, where other programs can read it.
- **Unsigned executable.** PyInstaller builds are not code-signed, so Windows SmartScreen or antivirus software may warn about or quarantine the file. Add an exclusion for your build folder, or sign the executable with your organisation's certificate.
- **Review before deploying.** Read `argus.html` and `argus.py` before running the tool on a managed endpoint.

## Filters, search and raw logs

**Search box.** Searches the displayed values of every property. Three toggles sit beside it:

| Toggle | Effect |
| --- | --- |
| `.*` | Treat the search text as a regular expression. An invalid expression turns the box orange and is ignored. |
| `Raw` | Search the whole original record as JSON text instead of the parsed columns. |
| `Aa` | Match case. Applies to the search box and to the filters. Matching is case-insensitive by default. |

In Raw mode the text is the JSON serialisation of the record, so a Windows path such as `C:\Windows\cmd.exe` appears as `C:\\Windows\\cmd.exe`. Type the doubled backslashes, or use a regex such as `C:.{1,2}Windows`.

**Filter builder.** Open **Filters** above the table and choose **Add filter**. Each row is: connector, property, operator, value.

- Properties: any parsed property, **(Any property)**, or **(Raw log)**.
- Operators: Contains, Not contains, Equals, Not equals, Starts with, Ends with, Matches regex, Not matches regex, Is empty, Is not empty.
- Connectors: AND, OR, AND NOT, OR NOT. The first row can be Where or NOT.
- AND is evaluated before OR. The Logic line under the filters shows the expression exactly as it is applied.
- A filter with an empty value is ignored. An invalid regular expression is flagged and skipped.
- Filters combine with the search box, and feed the count view, summary view, table, comparison and every export.

## Multiple files and comparison

- **Open files** accepts several files at once and replaces what is loaded. **Add files** (in the file strip) appends more. Dropping files on an empty window loads them; dropping onto a loaded session adds them.
- Each file is a chip with its event count. Untick a chip to exclude it, or press the cross to remove it.
- With two or more files a `_source` column records the file of each event, and you can group, filter or search on it.
- **Compare files** switches the Group by or Summary by view into a comparison: one row per group, one count column per file, a Total, a Difference column (two files) and a Status (in all files, in some, only in one file). The **Show** list narrows it to groups in all files, missing from at least one, only in one, or only in a named file.
- Click a comparison row to list its events. Use Back to groups to return.

## Export

**Export** in the header offers:

- **CSV** of the current view: events table, grouped counts, summary table, comparison, or the events of a drilled-in group.
- **JSON** and **JSON Lines** of the original records that match the search and filters (or the drilled-in group). With several files loaded each record gains a `_source` field.

In the executable a Save dialog opens. In a plain browser the file goes to the downloads folder. Some embedded viewers block downloads; use the executable or a normal browser there.

## Limitations

- The whole file is read into memory. Very large files are slow, and the practical limit depends on the browser and the machine.
- Only one grouping view is active at a time, and Then by adds a single second property.
- Nothing is saved between sessions. Column choices, grouping and summaries must be set again.
- The older tkinter version (`argus_tk.py`) is not updated. It has no filters, multi-file loading or comparison.
- Comparison keys on exact values of the Group by properties, so near-duplicates differ.
- Dates in Minimum and Maximum are compared as dates only when the browser can parse the format. Otherwise they compare as text.
- Drag and drop has been tested in a browser. In the executable, use **Open files**.
- The field names in the recipes come from sample Kaspersky EDR events and may differ in your export.

## Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Build stops with "argus.html is missing" | The bat file is not next to the other files, or was run from inside the zip | Extract the whole zip and run it from that folder |
| Build produces empty or missing files | Antivirus removed the output, Python is not on PATH, or pip could not download | Add a folder exclusion, install Python from python.org with Add to PATH ticked, then read `build_log.txt` |
| The window opens blank | The WebView2 Runtime is missing | Install the Microsoft Edge WebView2 Runtime |
| The executable still shows the old look or name | An old build or cached icon is being used | Delete the `build`, `dist` and `.spec` files, rebuild, and move the exe to a new folder |
| "Not valid JSON" on load | The file is not JSON or JSON Lines, or is truncated | Open it in a text editor and check the first and last characters |
| Minimum or Maximum sorts a date column as text | The date format cannot be parsed | Use ISO dates such as `2026-11-30T10:37:18Z`, or a format like `Nov 30, 2026, 10:37:18 AM` |
| `pip install pywebview` fails | A very new Python version, or no internet | Use Python 3.12, or use the cloud build |

## Roadmap

Ideas that have been discussed but are not built yet:

- Click a value to pivot on every record that shares it, such as a hash or a command line.
- A timeline histogram showing event spikes.
- Rare-value ranking inside a group.
- Extraction of IP addresses, domains and hashes into a copyable IOC list.
- Saved views per log type, and Export CSV to a file in the executable.

## License

Argus Threat Investigator is released under the MIT License. See the `LICENSE` file for the full text. Copyright (c) 2026 Mohamed Ehab Osman.
