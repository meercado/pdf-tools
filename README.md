# PDF Tools

**Local, open-source PDF tools for printing and document organization.**

[Español](docs/README.es.md) · [Contributing](CONTRIBUTING.md) · [License](LICENSE)

PDF Tools is a bilingual, local web application for print shops, students, teachers and anyone preparing PDF documents. Files are processed on your computer, not uploaded to a cloud service.

## Features

- Split two-up spreads left/right or top/bottom, with optional reversed reading order and center trim.
- Merge PDFs in a user-defined order.
- Extract or reorder pages using ranges such as `1-3, 5, 9-10`.
- Fit documents proportionally to US Letter, A4, US Legal or their original dimensions, with configurable white margins and orientation.
- Download the result and optionally preview it in your browser.
- Switch between Spanish and English without reloading.

## Quick start

Install [Python](https://www.python.org/downloads/) 3.10 or later. Open a terminal in this folder.

### Windows

Double-click `start-windows.bat`, or use:

```powershell
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe app.py
```

### macOS / Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

The app opens at http://127.0.0.1:8765. Keep the terminal open while using it. Press Ctrl+C to stop it. Internet access is needed for the first dependency installation, but not for processing PDF files afterwards. Use `--port 8766` if the default port is occupied.

## Usage and limitations

- The split tool divides every input sheet exactly in half; it does not automatically detect uneven page widths. Center trimming removes the specified total width/height equally from both halves. Start at 0 mm and inspect before increasing.
- Resize / split preserve visible vector and text content without rasterizing or stretching. These operations discard page-level annotations and interactive forms; bookmarks, metadata, digital signatures and document-level accessibility structures are not preserved. Hidden clipped content may remain in the stream: this is **not a redaction tool**.
- Merge / extract preserve page dimensions and page order but do not promise preservation of interactive form behavior, document metadata, links or bookmarks.
- Encrypted PDFs and unusual UserUnit scales (during layout operations) are unsupported. Maximum 30 files, 100 MiB total and 2,500 output pages. Large or complex documents can require substantial RAM.
- Print at actual size (100%) after verifying the output. Paper availability depends on the printer. US Legal is 8.5 × 14 inches, not every regional oficio format.
- The server binds only to loopback and accepts same-origin processing requests. It is designed for personal use, not an internet-facing service and is not a sandbox for untrusted PDFs. No persistent document storage or telemetry is implemented.

## Architecture

`app.py` serves the UI and local processing API using the Python standard library.
`pdf_tools.py` contains the transformations using pypdf.
`web/` contains the static UI; no frontend build step or CDN is required.
`tests/` contains automated tests using generated PDFs.

Run the tests:

```bash
python -m unittest discover -s tests -v
```

The MIT license covers this project's own code. The dependency pypdf is separately licensed under BSD-3-Clause.

## Project status

Initial release (1.0.0). Community contributions, bug reports and feedback are welcome. This repository does not claim any existing user base or adoption statistics.

See [publishing instructions](docs/PUBLISH.es.md) to publish your own GitHub repository.
