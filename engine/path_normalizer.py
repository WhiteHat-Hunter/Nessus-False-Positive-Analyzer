import os


def normalize_path(path):

    if not path:
        return None

    path = str(path).strip()

    # Windows separator normalization
    path = path.replace("\\", "/")

    # Remove duplicate slashes
    while "//" in path:
        path = path.replace("//", "/")

    # Remove trailing slash
    path = path.rstrip("/")

    # Lowercase (Windows and Linux consistency)
    path = path.lower()

    # Normalize path
    path = os.path.normpath(path)

    return path