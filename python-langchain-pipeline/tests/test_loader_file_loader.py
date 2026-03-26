from pathlib import Path


def _write_simple_pdf(path: Path, text: str) -> None:
    objects = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 144] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>",
        f"<< /Length {len(f'BT /F1 24 Tf 72 72 Td ({text}) Tj ET')} >>\nstream\nBT /F1 24 Tf 72 72 Td ({text}) Tj ET\nendstream",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]

    chunks = ["%PDF-1.4\n"]
    offsets = [0]

    for index, body in enumerate(objects, start=1):
        offsets.append(sum(len(chunk.encode("utf-8")) for chunk in chunks))
        chunks.append(f"{index} 0 obj\n{body}\nendobj\n")

    xref_offset = sum(len(chunk.encode("utf-8")) for chunk in chunks)
    chunks.append("xref\n0 6\n0000000000 65535 f \n")

    for offset in offsets[1:]:
        chunks.append(f"{offset:010d} 00000 n \n")

    chunks.append("trailer\n<< /Root 1 0 R /Size 6 >>\n")
    chunks.append(f"startxref\n{xref_offset}\n%%EOF\n")
    path.write_bytes("".join(chunks).encode("utf-8"))


def test_load_document_supports_md_txt_and_pdf(tmp_path: Path):
    from app.loader.file_loader import load_document

    docs_root = tmp_path / "knowledge-docs"
    docs_root.mkdir()

    markdown_path = docs_root / "guide.md"
    markdown_path.write_text("# Guide\nUse the user menu.", encoding="utf-8")

    text_path = docs_root / "faq.txt"
    text_path.write_text("Question: where is user management?", encoding="utf-8")

    pdf_dir = docs_root / "nested"
    pdf_dir.mkdir()
    pdf_path = pdf_dir / "manual.pdf"
    _write_simple_pdf(pdf_path, "PDF navigation help")

    markdown_doc = load_document(markdown_path, docs_root)
    text_doc = load_document(text_path, docs_root)
    pdf_doc = load_document(pdf_path, docs_root)

    assert markdown_doc.file_type == "md"
    assert markdown_doc.source_path.as_posix() == "guide.md"
    assert "user menu" in markdown_doc.raw_text

    assert text_doc.file_type == "txt"
    assert text_doc.title == "faq"
    assert "user management" in text_doc.raw_text

    assert pdf_doc.file_type == "pdf"
    assert pdf_doc.source_path.as_posix() == "nested/manual.pdf"
    assert "PDF navigation help" in pdf_doc.raw_text
    assert pdf_doc.updated_at is not None
