#!/usr/bin/env python3
"""Gera um PDF simples do relatorio em Markdown sem dependencias externas."""

from __future__ import annotations

import argparse
import textwrap
from pathlib import Path


PAGE_WIDTH = 595.28
PAGE_HEIGHT = 841.89
MARGIN_X = 56
MARGIN_TOP = 58
MARGIN_BOTTOM = 58
CONTENT_WIDTH = PAGE_WIDTH - (2 * MARGIN_X)


def pdf_escape(text: str) -> str:
    safe = text.encode("latin-1", "replace").decode("latin-1")
    return safe.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


class PdfRenderer:
    def __init__(self) -> None:
        self.pages: list[list[str]] = []
        self.current: list[str] = []
        self.y = PAGE_HEIGHT - MARGIN_TOP
        self.page_number = 0
        self.new_page()

    def new_page(self) -> None:
        if self.current:
            self._add_footer()
            self.pages.append(self.current)

        self.page_number += 1
        self.current = []
        self.y = PAGE_HEIGHT - MARGIN_TOP

    def finish(self) -> list[list[str]]:
        self._add_footer()
        self.pages.append(self.current)
        self.current = []
        return self.pages

    def add_markdown(self, markdown: str) -> None:
        in_code = False

        for raw_line in markdown.splitlines():
            line = raw_line.rstrip()

            if line == "---":
                self.new_page()
                continue

            if line.startswith("```"):
                in_code = not in_code
                self.add_blank(3)
                continue

            if in_code:
                self.add_text(line, "F3", 8.5, preserve=True)
                continue

            if not line:
                self.add_blank()
                continue

            if line.startswith("# "):
                self.add_heading(line[2:].strip(), level=1)
            elif line.startswith("## "):
                self.add_heading(line[3:].strip(), level=2)
            elif line.startswith("### "):
                self.add_heading(line[4:].strip(), level=3)
            elif line.startswith("|"):
                self.add_text(line, "F3", 7.2, preserve=True)
            elif line.startswith("- "):
                self.add_bullet(line[2:].strip())
            else:
                self.add_text(line, "F1", 10.5)

    def add_heading(self, text: str, level: int) -> None:
        if level == 1:
            self.add_blank(8)
            self.add_text(text, "F2", 15.5, leading=18, uppercase=False)
            self.add_blank(5)
        elif level == 2:
            self.add_blank(6)
            self.add_text(text, "F2", 12.5, leading=15, uppercase=False)
            self.add_blank(3)
        else:
            self.add_blank(4)
            self.add_text(text, "F2", 11, leading=14, uppercase=False)

    def add_bullet(self, text: str) -> None:
        prefix = "- "
        wrapped = self._wrap(text, 10.5, prefix_width=len(prefix))
        for index, part in enumerate(wrapped):
            rendered = f"{prefix}{part}" if index == 0 else f"  {part}"
            self._draw_line(rendered, "F1", 10.5, 13)

    def add_text(
        self,
        text: str,
        font: str,
        size: float,
        leading: float | None = None,
        preserve: bool = False,
        uppercase: bool = False,
    ) -> None:
        if uppercase:
            text = text.upper()
        leading = leading or size * 1.35

        if preserve:
            lines = [text]
        else:
            lines = self._wrap(text, size)

        for line in lines:
            self._draw_line(line, font, size, leading)

    def add_blank(self, amount: float = 8) -> None:
        self.y -= amount
        if self.y < MARGIN_BOTTOM + 16:
            self.new_page()

    def _draw_line(self, text: str, font: str, size: float, leading: float) -> None:
        if self.y < MARGIN_BOTTOM + 18:
            self.new_page()

        escaped = pdf_escape(text)
        self.current.append(f"BT /{font} {size:.2f} Tf 1 0 0 1 {MARGIN_X:.2f} {self.y:.2f} Tm ({escaped}) Tj ET")
        self.y -= leading

    def _wrap(self, text: str, size: float, prefix_width: int = 0) -> list[str]:
        average_width = 0.60 if size < 9 else 0.52
        width = max(24, int(CONTENT_WIDTH / (size * average_width)) - prefix_width)
        return textwrap.wrap(text, width=width, break_long_words=False, replace_whitespace=False) or [""]

    def _add_footer(self) -> None:
        footer = f"{self.page_number}"
        self.current.append(
            f"BT /F1 8.50 Tf 1 0 0 1 {PAGE_WIDTH / 2 - 5:.2f} 28.00 Tm ({footer}) Tj ET"
        )


def build_pdf(pages: list[list[str]]) -> bytes:
    objects: list[bytes] = []

    def add_object(body: str | bytes) -> int:
        if isinstance(body, str):
            data = body.encode("latin-1", "replace")
        else:
            data = body
        objects.append(data)
        return len(objects)

    catalog_id = add_object("<< /Type /Catalog /Pages 2 0 R >>")
    pages_id = add_object("")
    font_regular_id = add_object("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
    font_bold_id = add_object("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")
    font_mono_id = add_object("<< /Type /Font /Subtype /Type1 /BaseFont /Courier /Encoding /WinAnsiEncoding >>")

    page_ids: list[int] = []
    for commands in pages:
        stream = "\n".join(commands).encode("latin-1", "replace")
        content_id = add_object(
            b"<< /Length " + str(len(stream)).encode("ascii") + b" >>\nstream\n" + stream + b"\nendstream"
        )
        page_id = add_object(
            f"<< /Type /Page /Parent {pages_id} 0 R "
            f"/MediaBox [0 0 {PAGE_WIDTH:.2f} {PAGE_HEIGHT:.2f}] "
            f"/Resources << /Font << /F1 {font_regular_id} 0 R /F2 {font_bold_id} 0 R /F3 {font_mono_id} 0 R >> >> "
            f"/Contents {content_id} 0 R >>"
        )
        page_ids.append(page_id)

    kids = " ".join(f"{page_id} 0 R" for page_id in page_ids)
    objects[pages_id - 1] = f"<< /Type /Pages /Kids [{kids}] /Count {len(page_ids)} >>".encode("latin-1")

    output = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for index, body in enumerate(objects, start=1):
        offsets.append(len(output))
        output.extend(f"{index} 0 obj\n".encode("ascii"))
        output.extend(body)
        output.extend(b"\nendobj\n")

    xref_offset = len(output)
    output.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    output.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        output.extend(f"{offset:010d} 00000 n \n".encode("ascii"))

    output.extend(
        (
            "trailer\n"
            f"<< /Size {len(objects) + 1} /Root {catalog_id} 0 R >>\n"
            "startxref\n"
            f"{xref_offset}\n"
            "%%EOF\n"
        ).encode("ascii")
    )
    return bytes(output)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Gera PDF do relatorio Markdown.")
    parser.add_argument("source", type=Path, help="Arquivo Markdown de entrada.")
    parser.add_argument("output", type=Path, help="Arquivo PDF de saida.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    renderer = PdfRenderer()
    renderer.add_markdown(args.source.read_text(encoding="utf-8"))
    args.output.write_bytes(build_pdf(renderer.finish()))
    print(f"PDF gerado em {args.output}")


if __name__ == "__main__":
    main()
