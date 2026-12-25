import re
import ipaddress

VERSION_PATTERN = r'\d+(?:\.\d+)+(?:_\d+)?'


def extract_versions(text):

    if not text:
        return []

    text = str(text)

    matches = re.findall(
        VERSION_PATTERN,
        text
    )

    versions = []

    for value in matches:

        # -----------------------------------
        # Ignore IPv4 Addresses
        # -----------------------------------

        try:
            ipaddress.IPv4Address(value)
            continue
        except ValueError:
            pass

        # -----------------------------------
        # Ignore obvious subnet masks
        # -----------------------------------

        if value in (
            "255.255.255.0",
            "255.255.0.0",
            "255.0.0.0"
        ):
            continue

        # -----------------------------------
        # Ignore versions with too many dots
        # (unless they're actual software versions)
        # -----------------------------------

        parts = value.split(".")

        # Most software versions have 2–4 components.
        # IPv4 addresses also have 4 components, but the
        # IPv4 check above removes valid addresses.

        if len(parts) > 5:
            continue

        versions.append(value)

    return list(set(versions))