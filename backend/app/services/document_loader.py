import csv
import html
import re
import zipfile
from io import BytesIO, StringIO
from xml.etree import ElementTree

from pypdf import PdfReader


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".pptx", ".txt", ".md", ".html", ".htm", ".csv"}


def _suffix(filename: str) -> str:
    return "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""


def _decode_text(content: bytes) -> str:
    try:
        return content.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("Upload a PDF, DOCX, PPTX, CSV, HTML, Markdown, or UTF-8 text file.") from exc


def _strip_html(raw: str) -> str:
    text = re.sub(r"(?is)<(script|style).*?>.*?</\1>", " ", raw)
    text = re.sub(r"(?s)<[^>]+>", " ", text)
    return html.unescape(re.sub(r"\s+", " ", text)).strip()


def _zip_xml_text(content: bytes, member_prefix: str) -> str:
    output: list[str] = []
    try:
        with zipfile.ZipFile(BytesIO(content)) as archive:
            for name in archive.namelist():
                if not name.startswith(member_prefix) or not name.endswith(".xml"):
                    continue
                root = ElementTree.fromstring(archive.read(name))
                for node in root.iter():
                    if node.text and node.tag.endswith("}t"):
                        output.append(node.text)
    except (zipfile.BadZipFile, ElementTree.ParseError) as exc:
        raise ValueError("The Office document could not be read. Upload a valid DOCX or PPTX file.") from exc
    return "\n".join(output)


def extract_text(filename: str, content: bytes) -> str:
    suffix = _suffix(filename)
    if suffix not in SUPPORTED_EXTENSIONS:
        raise ValueError("Unsupported document type. EduGPT supports PDF, DOCX, PPTX, TXT, Markdown, HTML, and CSV.")
    if suffix == ".pdf":
        reader = PdfReader(BytesIO(content))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if suffix == ".docx":
        return _zip_xml_text(content, "word/document")
    if suffix == ".pptx":
        return _zip_xml_text(content, "ppt/slides/")
    raw = _decode_text(content)
    if suffix in {".html", ".htm"}:
        return _strip_html(raw)
    if suffix == ".csv":
        rows = csv.reader(StringIO(raw))
        return "\n".join(" | ".join(cell.strip() for cell in row) for row in rows)
    return raw
