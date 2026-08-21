from pathlib import Path
from typing import List


def clean_text(text: str) -> str:
    """
    Clean and normalize extracted text.
    """

    if not text:
        return ""

    # Remove unnecessary whitespace
    lines = text.splitlines()

    cleaned_lines = []

    for line in lines:
        line = line.strip()

        if line:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def process_text(text: str) -> str:
    """
    Process text directly provided by the user.
    """

    return clean_text(text)


def process_file(file_path: str) -> str:
    """
    Read and process a text file.
    Currently supports TXT files.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if path.suffix.lower() != ".txt":
        raise ValueError(
            "Currently only TXT files are supported."
        )

    text = path.read_text(
        encoding="utf-8",
        errors="ignore"
    )

    return clean_text(text)


def process_job_descriptions(
    job_descriptions: List[str]
) -> List[str]:
    """
    Clean multiple job descriptions.
    """

    return [
        clean_text(job)
        for job in job_descriptions
        if job and job.strip()
    ]


def process_industry_report(
    report: str | None
) -> str:
    """
    Clean optional industry report.
    """

    if not report:
        return ""

    return clean_text(report)
if __name__ == "__main__":

    curriculum_path = "data/sample_curriculum.txt"

    try:
        text = process_file(curriculum_path)

        print("DOCUMENT PROCESSING SUCCESSFUL")
        print("--------------------------------")
        print(text[:1000])

    except Exception as e:
        print("ERROR:")
        print(e)