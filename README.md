# PDF Compressor

Compress PDF file sizes. Available in 2 forms:

1. **Web app** ([index.html](index.html)) — runs entirely in the browser using [pdf.js](https://github.com/mozilla/pdf.js) and [pdf-lib](https://github.com/Hopding/pdf-lib). No files are uploaded to a server.
2. **Python script** ([PDF_Compressor.py](PDF_Compressor.py)) — uses [Ghostscript](https://www.ghostscript.com/) to compress files via the command line.

## Screenshot

![PDF Compressor web app](screenshots/webapp-screenshot.png)

## Using the web app

Open [index.html](index.html) in your browser (or run a local web server and open it via `http://localhost`), then drag and drop a PDF file to compress it.

See the detailed guide at [manual.html](manual.html).

## Using the Python script

You need [Ghostscript](https://www.ghostscript.com/) (the `gs` command) installed on your machine first.

```bash
python3 PDF_Compressor.py
```

Edit the `input_pdf` / `output_pdf` file names in [PDF_Compressor.py](PDF_Compressor.py) as needed.

## Project structure

```
.
├── index.html          # PDF compression web app
├── manual.html          # Usage guide
├── PDF_Compressor.py    # Compression script using Ghostscript
└── TestFile/            # Sample files for testing
```
