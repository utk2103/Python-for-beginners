"""Convert a PDF file to a DOCX file for easier editing.

Usage:
    python scripts/pdf2doc.py input.pdf [output.docx]

If the output path is omitted, it defaults to the input name with a
.docx extension. Requires the third-party pdf2docx package:
    pip install pdf2docx
"""

import argparse
import sys
from pathlib import Path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Convert a PDF file to DOCX.")
    parser.add_argument("input", help="path to the input PDF file")
    parser.add_argument(
        "output",
        nargs="?",
        help="path for the output DOCX file (default: input name with .docx)",
    )
    args = parser.parse_args(argv)

    pdf_file = Path(args.input)
    if not pdf_file.is_file():
        print(f"error: input file not found: {args.input}", file=sys.stderr)
        return 1
    docx_file = Path(args.output) if args.output else pdf_file.with_suffix(".docx")

    try:
        from pdf2docx import Converter
    except ImportError:
        print(
            "error: pdf2docx is not installed. Install it with: pip install pdf2docx",
            file=sys.stderr,
        )
        return 1

    converter = Converter(str(pdf_file))
    try:
        converter.convert(str(docx_file))
    finally:
        converter.close()
    print(f"Converted {pdf_file} -> {docx_file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
