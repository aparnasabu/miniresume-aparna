from fastapi import HTTPException


def validate_file_extension(filename: str):

    allowed_extensions = ["pdf", "doc", "docx"]

    extension = filename.split(".")[-1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Invalid file type. Only PDF, DOC, DOCX allowed."
        )