
from pathlib import Path


SUPPORTED_EXTENSIONS = {

    ".py": "Python",

    ".js": "JavaScript",

    ".jsx": "JavaScript (React JSX)",

    ".ts": "TypeScript",

    ".tsx": "TypeScript (React TSX)",

    ".java": "Java",

    ".cpp": "C++",

    ".c": "C",

    ".cs": "C#",

    ".go": "Go",

    ".php": "PHP",

    ".rb": "Ruby",

    ".sql": "SQL"
}


def read_source_code(file_path):

    path = Path(file_path).expanduser()


    # CHECK FILE EXISTS

    if not path.exists():

        raise FileNotFoundError(
            f"Code file not found: {path}"
        )


    # CHECK FILE

    if not path.is_file():

        raise ValueError(
            "Please provide a source-code file, not a folder."
        )


    # CHECK EXTENSION

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:

        raise ValueError(
            "Unsupported file extension. Supported extensions: "
            + ", ".join(sorted(SUPPORTED_EXTENSIONS))
        )


    # READ SOURCE CODE

    code = path.read_text(
        encoding="utf-8",
        errors="replace"
    )


    if not code.strip():

        raise ValueError(
            "The submitted code file is empty."
        )


    # CHECK CODE SIZE

    if len(code) > 30000:

        raise ValueError(
            "The code file is too large. Keep it under 30,000 characters."
        )


    # IDENTIFY LANGUAGE

    language = SUPPORTED_EXTENSIONS[
        path.suffix.lower()
    ]


    return code, language, path.name
