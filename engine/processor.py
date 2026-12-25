from collections import defaultdict
from packaging.version import Version, InvalidVersion
import re
from engine.ssl_rules import ssl_rule
from engine.fingerprint import create_fingerprint
from engine.version_extractor import extract_versions
from engine.date_extractor import get_latest_month_year
from engine.product_detector import detect_product
from engine.path_extractor import extract_path
from engine.path_normalizer import normalize_path
from engine.version_info_extractor import extract_version_info


VERSION_DRIVEN_PRODUCTS = {

    "google chrome",
    "microsoft edge",
    "mozilla firefox",

    "adobe",
    "acrobat",
    "acrobat reader",

    "splunk",

    "java",
    "oracle java",
    "oracle java se",
    "openjdk",

    "apache",
    "apache tomcat",

    "openssl",

    "notepad++",

    "7-zip",

    "vmware",

    "winscp",
    "putty",

    "node.js",

    "mysql",
    "postgresql",
    "mongodb",

    "jquery"
}


def safe_version(version_str):

    try:
        return Version(
            str(version_str)
            .strip()
            .replace(",", "")
        )

    except InvalidVersion:
        return Version("0")


def process_dataframe(df):

    if "Comments" not in df.columns:
        df["Comments"] = ""

    # ==================================================
    # DEBUG COLUMNS
    # ==================================================

    df["Product"] = ""
    df["Fingerprint"] = ""
    df["Detected_Version"] = None
    df["Detected_Date"] = None
    df["Detected_Path"] = None
    df["Normalized_Path"] = None
    df["Installed_Version"] = None
    df["Fixed_Version"] = None
    df["Version_Count"] = 0

    # ==================================================
    # STEP 1 - PREPROCESSING
    # ==================================================

    for idx, row in df.iterrows():

        name = str(
            row.get("Name", "")
        )

        # ----------------------------------
        # PRODUCT DETECTION
        # ----------------------------------

        product = detect_product(name)

        df.at[
            idx,
            "Product"
        ] = product

        # ----------------------------------
        # PATH DETECTION
        # ----------------------------------

        plugin_output = str(
            row.get("Plugin Output", "")
        )

        detected_path = extract_path(
            row.get("Plugin Output","")
        )

        normalized_path = normalize_path(
            detected_path
        )

        
        installed_version, fixed_version = extract_version_info(
            plugin_output
        )

        df.at[idx, "Detected_Path"] = detected_path
        df.at[idx, "Normalized_Path"] = normalized_path
        df.at[idx, "Installed_Version"] = installed_version
        df.at[idx, "Fixed_Version"] = fixed_version

        # ----------------------------------
        # SSL RULES
        # ----------------------------------

        matched, comment = ssl_rule(name)

        if matched:

            df.at[
                idx,
                "Comments"
            ] = comment

            continue

        # ----------------------------------
        # FINGERPRINT
        # ----------------------------------

        fingerprint = create_fingerprint(
            name
        )

        df.at[
            idx,
            "Fingerprint"
        ] = fingerprint

        # ----------------------------------
        # VERSION EXTRACTION
        # ----------------------------------

        combined_text = " ".join([

            str(
                row.get(
                    "Name",
                    ""
                )
            ),

            str(
                row.get(
                    "Solution",
                    ""
                )
            ),

            str(
                row.get(
                    "Plugin Output",
                    ""
                )
            )

        ])

        versions = list(
            set(
                extract_versions(
                    combined_text
                )
            )
        )

        versions = [

            v

            for v in versions

            if "." in str(v)

        ]

        df.at[
            idx,
            "Version_Count"
        ] = len(versions)

        if versions:

            highest_version = max(
                versions,
                key=safe_version
            )

            df.at[
                idx,
                "Detected_Version"
            ] = highest_version

        # ----------------------------------
        # DATE EXTRACTION
        # ----------------------------------

        detected_date = get_latest_month_year(

            row.get(
                "Name",
                ""
            ),

            row.get(
                "Solution",
                ""
            ),

            row.get(
                "Plugin Output",
                ""
            )

        )

        df.at[
            idx,
            "Detected_Date"
        ] = detected_date

    # ==================================================
    # STEP 2 - BUILD GROUPS
    # ==================================================

    groups = defaultdict(list)

    for idx, row in df.iterrows():

        if str(
            row.get(
                "Comments",
                ""
            )
        ).strip() == "False Positive":

            continue

        host = str(
            row.get(
                "Host",
                ""
            )
        ).strip()

        port = str(
            row.get(
                "Port",
                ""
            )
        ).strip()

        product = str(
            row.get("Product", "")
        ).strip().lower()

        fingerprint = str(
            row.get("Fingerprint", "")
        ).strip()

        normalized_path = row.get(
            "Normalized_Path"
        )

        fixed_version = row.get(
            "Fixed_Version"
        )

        detected_version = row.get(
            "Detected_Version"
        )

        detected_date = row.get(
            "Detected_Date"
        )



    # ===================================
    # PATH BASED GROUPING
    # ===================================

        if normalized_path:

            key = (
                host,
                normalized_path,
                product
            )

        # ===================================
        # VERSION PRODUCTS
        # ===================================

        elif (
            product in VERSION_DRIVEN_PRODUCTS
            and detected_version
        ):

            key = (
                host,
                port,
                f"PRODUCT::{product}"
            )

        # ===================================
        # WINDOWS UPDATES
        # ===================================

        elif detected_date is not None:

            key = (
                host,
                port,
                fingerprint
            )

        # ===================================
        # DUPLICATES
        # ===================================

        else:

            key = (
                host,
                port,
                fingerprint
            )

        groups[key].append(idx)

    # ==================================================
    # STEP 3 - PROCESS GROUPS
    # ==================================================

    for key, indexes in groups.items():

        if len(indexes) == 1:

            idx = indexes[0]

            if not str(
                df.at[
                    idx,
                    "Comments"
                ]
            ).strip():

                df.at[
                    idx,
                    "Comments"
                ] = "Open"

            continue

        # ==================================
        # PRIORITY 1 - VERSION LOGIC
        # ==================================

        version_rows = []

        for idx in indexes:

            version = df.at[
                idx,
                "Detected_Version"
            ]

            if version:

                version_rows.append(
                    (
                        idx,
                        version
                    )
                )

        if version_rows:

            highest_version = max(
                [
                    version
                    for _, version in version_rows
                ],
                key=safe_version
            )

            highest_indexes = []

            for idx, version in version_rows:

                if safe_version(version) == safe_version(
                    highest_version
                ):

                    highest_indexes.append(idx)

            keep_open = max(highest_indexes)

            for idx in indexes:
                df.at[idx, "Comments"] = "False Positive"

            df.at[keep_open, "Comments"] = "Open"

            continue

        # ==================================
        # PRIORITY 2 - DATE LOGIC
        # ==================================

        date_rows = []

        for idx in indexes:

            detected_date = df.at[
                idx,
                "Detected_Date"
            ]

            if detected_date is not None:

                date_rows.append(
                    (
                        idx,
                        detected_date
                    )
                )

        if date_rows:

            latest_date = max(
                date_rows,
                key=lambda x: x[1]
            )[1]

            latest_indexes = [

                idx

                for idx, dt

                in date_rows

                if dt == latest_date

            ]

            keep_open = max(
                latest_indexes
            )

            for idx in indexes:

                df.at[
                    idx,
                    "Comments"
                ] = "False Positive"

            df.at[
                keep_open,
                "Comments"
            ] = "Open"

            continue

        # ==================================
        # PRIORITY 3 - DUPLICATE LOGIC
        # ==================================

        keep_open = max(
            indexes
        )

        for idx in indexes:

            df.at[
                idx,
                "Comments"
            ] = "False Positive"

        df.at[
            keep_open,
            "Comments"
        ] = "Open"

    # ==================================================
    # FINAL SAFETY CHECK
    # ==================================================

    for idx in df.index:

        if not str(
            df.at[
                idx,
                "Comments"
            ]
        ).strip():

            df.at[
                idx,
                "Comments"
            ] = "Open"

    return df