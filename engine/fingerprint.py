import re

MONTH_PATTERN = r"""
(january|february|march|april|apr|may|june|
july|august|september|october|november|december)
\s+
(20\d{2})
"""

# ==========================================================
# VERSION PATTERN
# ==========================================================

VERSION_PATTERN = r'\d+(?:\.\d+)+(?:_\d+)?'


def create_fingerprint(name):

    text = str(name).lower()

    # ------------------------------------------------------
    # Remove KB IDs
    # ------------------------------------------------------

    text = re.sub(
        r'\bkb\d{6,8}\b',
        '',
        text,
        flags=re.IGNORECASE
    )

    # ------------------------------------------------------
    # Remove CVEs
    # ------------------------------------------------------

    text = re.sub(
        r'cve-\d{4}-\d+',
        '',
        text,
        flags=re.IGNORECASE
    )

    # ------------------------------------------------------
    # Remove Advisory IDs
    # ------------------------------------------------------

    advisory_patterns = [

        r'apsb\d+(?:-\d+)?',

        r'svd[- ]?\d{4}[- ]?\d+',

        r'rhsa[-:]?\d{4}[-:]?\d+',

        r'usn[-:]?\d+[-:]?\d*',

        r'vmsa[-:]?\d{4}[-:]?\d+'

    ]

    for pattern in advisory_patterns:

        text = re.sub(
            pattern,
            '',
            text,
            flags=re.IGNORECASE
        )

    # ------------------------------------------------------
    # Remove Month-Year
    # ------------------------------------------------------

    text = re.sub(
        MONTH_PATTERN,
        '',
        text,
        flags=re.IGNORECASE | re.VERBOSE
    )

    # ------------------------------------------------------
    # Remove Software Versions
    # ------------------------------------------------------

    text = re.sub(
        VERSION_PATTERN,
        '',
        text
    )

    # ------------------------------------------------------
    # Remove Windows Release Names
    # ------------------------------------------------------

    text = re.sub(
        r'\b(20h2|21h1|21h2|22h2|23h2|24h2)\b',
        '',
        text,
        flags=re.IGNORECASE
    )

    # ------------------------------------------------------
    # Remove Standalone Years
    # ------------------------------------------------------

    text = re.sub(
        r'\b20\d{2}\b',
        '',
        text
    )

    # ------------------------------------------------------
    # Remove AND / OR
    # ------------------------------------------------------

    text = re.sub(
        r'\b(and|or)\b',
        ' ',
        text,
        flags=re.IGNORECASE
    )

    # ------------------------------------------------------
    # Normalize Separators
    # ------------------------------------------------------

    text = re.sub(
        r'[\\/:_\-()]',
        ' ',
        text
    )

    # ------------------------------------------------------
    # Remove Remaining Special Characters
    # ------------------------------------------------------

    text = re.sub(
        r'[^a-z0-9 ]',
        ' ',
        text
    )

    # ------------------------------------------------------
    # Remove Numeric Tokens
    # ------------------------------------------------------

    tokens = []

    for token in text.split():

        if token.isdigit():
            continue

        tokens.append(token)

    # ------------------------------------------------------
    # Remove Advisory Words
    # ------------------------------------------------------

    blacklist = {

        "apsb",
        "svd",
        "rhsa",
        "usn",
        "vmsa"

    }

    tokens = [

        token

        for token in tokens

        if token not in blacklist

    ]

    text = " ".join(tokens)

    # ------------------------------------------------------
    # Normalize Spaces
    # ------------------------------------------------------

    text = re.sub(
        r'\s+',
        ' ',
        text
    ).strip()

    return text