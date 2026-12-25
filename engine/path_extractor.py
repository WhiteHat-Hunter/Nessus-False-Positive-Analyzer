import re


PATH_PATTERNS = [

    # Windows
    r'Path\s*:\s*([A-Za-z]:\\[^\r\n]+)',

    # Linux / Unix
    r'Path\s*:\s*(/[^ \r\n]+.*)',

    # Generic fallback
    r'Path\s*:\s*(.+)'

]


def extract_path(text):

    if not text:
        return None

    text = str(text)

    for pattern in PATH_PATTERNS:

        match = re.search(
            pattern,
            text,
            flags=re.IGNORECASE
        )

        if match:

            path = match.group(1).strip()

            if path:

                return path

    return None