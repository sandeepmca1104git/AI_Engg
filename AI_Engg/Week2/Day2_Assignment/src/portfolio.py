# import os 
# import json
# import re
# from pathlib import Path
# from dotenv import load_dotenv
# from groq import Groq
# from docx import Document
# from pypdf import PdfReader

# load_dotenv()


# api_key = os.getenv("GROQ_API_KEY")
# if not api_key:
#     raise ValueError("GROQ_API_KEY is not set in the environment variables.")

# client = Groq(api_key=api_key)
# model = "openai/gpt-oss-20b"
# RESUME_DIR = Path(__file__).resolve().parents[1] / "resume"


# # ---- Tools ----
# SECTION_ALIASES = {
#     "projects": {"projects", "key projects", "personal projects", "project experience"},
#     "work_experience": {
#         "experience",
#         "professional experience",
#         "work experience",
#         "work experience & responsibilities",
#         "work history",
#         "employment history",
#     },
#     "education": {"education", "academic background"},
#     "certifications": {"certifications", "certificates", "licenses"},
# }
# SECTION_HEADINGS = set().union(*SECTION_ALIASES.values()) | {
#     "domain",
#     "industry",
#     "skills",
#     "technical skills",
#     "summary",
#     "professional summary",
#     "experience summary",
# }


# def read_pdf(file_path: Path) -> str:
#     """Extract text from a text-based PDF resume."""
#     return "\n".join(page.extract_text() or "" for page in PdfReader(file_path).pages)


# def read(file_path: str) -> str:
#     """Extract text from a .docx or text-based .pdf in the resume folder."""
#     requested_path = Path(file_path)
#     if not requested_path.is_absolute() and requested_path.parts:
#         if requested_path.parts[0].lower() == RESUME_DIR.name.lower():
#             requested_path = Path(*requested_path.parts[1:])
#         path = (RESUME_DIR / requested_path).resolve()
#     else:
#         path = requested_path.resolve()

#     if not path.is_relative_to(RESUME_DIR.resolve()):
#         raise ValueError(f"Resume files must be inside the source folder: {RESUME_DIR}")
#     if not path.is_file():
#         raise FileNotFoundError(f"Resume file not found in {RESUME_DIR}: {requested_path.name}")

#     if path.suffix.lower() == ".pdf":
#         text = read_pdf(path)
#     elif path.suffix.lower() == ".docx":
#         document = Document(path)
#         parts = [paragraph.text for paragraph in document.paragraphs]
#         for table in document.tables:
#             parts.extend(
#                 " | ".join(cell.text for cell in row.cells)
#                 for row in table.rows
#             )
#         for section in document.sections:
#             parts.extend(paragraph.text for paragraph in section.header.paragraphs)
#             parts.extend(paragraph.text for paragraph in section.footer.paragraphs)
#         text = "\n".join(part for part in parts if part.strip())
#     else:
#         raise ValueError("Resume must be a .docx or .pdf file; legacy .doc files are not supported.")

#     if not text.strip():
#         raise ValueError("No text could be extracted from the resume. Scanned PDFs require OCR.")
#     return text


# def getName(resume_text: str) -> str | None:
#     """Get the name from an explicit Name label or the first resume line."""
#     for line in resume_text.splitlines():
#         candidate = re.sub(r"^\s*#+\s*", "", line).strip().strip("*_ ")
#         if not candidate:
#             continue
#         name_match = re.match(r"(?i)^name\s*:\s*(.+)$", candidate)
#         if name_match:
#             return name_match.group(1).strip()
#         if "@" not in candidate and not re.search(r"\d", candidate):
#             candidate = re.split(r"\s+[|•]\s+", candidate, maxsplit=1)[0].strip()
#             if candidate.lower() not in SECTION_HEADINGS:
#                 return candidate
#     return None


# def _get_section(resume_text: str, section_name: str) -> str | None:
#     aliases = SECTION_ALIASES[section_name]
#     lines = resume_text.splitlines()
#     section_lines = []
#     collecting = False

#     for line in lines:
#         heading = re.sub(r"^\s*#+\s*", "", line)
#         heading = re.sub(r"[*_`]", "", heading).strip().rstrip(":").lower()
#         if heading in SECTION_HEADINGS:
#             if collecting:
#                 break
#             collecting = heading in aliases
#             continue
#         if collecting:
#             section_lines.append(line)

#     content = "\n".join(section_lines).strip()
#     return content or None


# def get_resume(file_path: str) -> str:
#     """Read a resume locally and return the requested fields as JSON."""
#     resume_text = read(file_path)
#     email_match = re.search(
#         r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b",
#         resume_text,
#         re.IGNORECASE,
#     )
#     phone_match = re.search(
#         r"(?<!\w)(?:\+\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?)?\d{3}[\s.-]?\d{4}(?!\w)",
#         resume_text,
#     )
#     domain_match = re.search(
#         r"(?im)^\s*\**(?:domain|industry|role)\**\s*:\s*(.+?)\s*\**$",
#         resume_text,
#     )

#     resume_info = {
#         "name": getName(resume_text),
#         "email": email_match.group(0) if email_match else None,
#         "phone": phone_match.group(0).strip() if phone_match else None,
#         "projects": _get_section(resume_text, "projects"),
#         "work_experience": _get_section(resume_text, "work_experience"),
#         "education": _get_section(resume_text, "education"),
#         "certifications": _get_section(resume_text, "certifications"),
#         "domain": domain_match.group(1).strip().rstrip("*") if domain_match else None,
#     }
#     return json.dumps(resume_info, indent=2)


# tools = {
#     "get_resume": get_resume,
# }

