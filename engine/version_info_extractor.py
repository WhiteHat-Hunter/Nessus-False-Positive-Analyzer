import re


INSTALLED_PATTERN = r"Installed\s+version\s*:\s*([0-9]+(?:\.[0-9]+)+)"
FIXED_PATTERN = r"Fixed\s+version\s*:\s*([0-9]+(?:\.[0-9]+)+)"


def extract_version_info(text):

    installed = None
    fixed = None

    if not text:
        return installed, fixed

    text = str(text)

    match = re.search(
        INSTALLED_PATTERN,
        text,
        flags=re.IGNORECASE
    )

    if match:
        installed = match.group(1)

    match = re.search(
        FIXED_PATTERN,
        text,
        flags=re.IGNORECASE
    )

    if match:
        fixed = match.group(1)

    return installed, fixed