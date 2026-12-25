import re
from datetime import datetime

MONTH_PATTERN = r"""
(january|february|march|april|apr|may|june|
july|august|september|october|november|december)
\s+
(20\d{2})
"""


def extract_month_year(text):

    if not text:
        return []

    matches = re.findall(
        MONTH_PATTERN,
        str(text).lower(),
        re.IGNORECASE | re.VERBOSE
    )

    results = []

    for month, year in matches:

        try:

            results.append(
                datetime.strptime(
                    f"{month} {year}",
                    "%B %Y"
                )
            )

        except Exception:
            pass

    return results


def get_latest_month_year(*texts):

    all_dates = []

    for text in texts:

        all_dates.extend(
            extract_month_year(text)
        )

    if not all_dates:
        return None

    return max(all_dates)