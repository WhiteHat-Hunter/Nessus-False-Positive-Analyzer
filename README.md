# 🔎 Nessus False Positive Analyzer By Siddhesh Surve

**Automated Infrastructure Vulnerability Assessment Review Engine**

![Version](https://img.shields.io/badge/Version-1.1-blue)
![Python](https://img.shields.io/badge/Python-3.x-yellow)
![Framework](https://img.shields.io/badge/Framework-Streamlit-red)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)

## Overview

Nessus False Positive Analyzer v1.1 is a Python-based automation tool
designed to assist Infrastructure Vulnerability Assessment (Infra VA)
teams in reviewing Nessus Professional scan reports.

It analyzes Nessus CSV and Excel reports using product identification,
fingerprint generation, version comparison, installation-path
validation, date-based correlation, and SSL-specific validation rules.
It generates a processed report with findings classified as `OPEN` or
`FALSE POSITIVE`.

> **Accuracy note:** Windows and Linux checks have demonstrated up to
> approximately 97% accuracy during internal testing and manual review.
> This is an internal observed estimate, not an independently validated
> benchmark. Analyst verification is recommended before finalizing
> assessment results.

## Key Features

-   **Duplicate finding detection:** Identifies and correlates duplicate
    vulnerability findings.
-   **Version-based superseded vulnerability detection:** Extracts and
    compares software versions to help identify superseded findings.
-   **Linux OS software update chains:** Supports Linux software update
    and version-based correlation.
-   **Windows and Office security update chains:** Supports update-chain
    and version-based correlation for Windows and Office findings.
-   **Month-year validation:** Extracts month and year information for
    chronological correlation.
-   **Software and installation path validation:** Extracts and
    normalizes installation paths to help distinguish software
    installations.
-   **SSL false-positive validation:** (As per Clients Requirement)Applies dedicated 
    for SSL Self Signed Certificate and SSL Cannot be Trusted Findings as False Positive
    validation rules.
-   **Interactive dashboard:** Streamlit interface with Plotly
    visualizations and processed report generation.

## Project Structure

The structure below reflects the files and folders shown for the current
project. The exact product JSON filename has not been confirmed.

``` text
Nessus-FP-Analyzer/
├── config/
│   └── Product configuration JSON
├── engine/
│   ├── __pycache__/
│   ├── date_extractor.py
│   ├── fingerprint.py
│   ├── parser.py
│   ├── path_extractor.py
│   ├── path_normalizer.py
│   ├── processor.py
│   ├── product_detector.py
│   ├── ssl_rules.py
│   ├── version_extractor.py
│   └── version_info_extractor.py
├── modules.txt
├── run_app.py
├── run_app.spec
├── streamlit
└── streamlit_app.py
```

### Main Components

  ------------------------------------------------------------------------
  Component                            Responsibility
  ------------------------------------ -----------------------------------
  `run_app.py`                         Main application launcher.

  `streamlit_app.py`                   Main GUI and frontend; connects the
                                       interface with processing modules.

  `engine/processor.py`                Main vulnerability processing and
                                       classification workflow.

  `engine/parser.py`                   Parsing-related functionality.

  `engine/product_detector.py`         Product identification; exposes
                                       `detect_product` and `PRODUCTS`.

  `engine/fingerprint.py`              Generates normalized vulnerability
                                       fingerprints.

  `engine/version_extractor.py`        Extracts software version
                                       information.

  `engine/version_info_extractor.py`   Extracts additional installed and
                                       fixed version information.

  `engine/date_extractor.py`           Extracts month-year information for
                                       chronological validation.

  `engine/path_extractor.py`           Extracts installation paths from
                                       finding information.

  `engine/path_normalizer.py`          Normalizes installation paths for
                                       comparison.

  `engine/ssl_rules.py`                Contains SSL-specific validation
                                       rules.

  `config/`                            Stores product-related
                                       configuration data.

  `modules.txt`                        Lists the Python dependencies
                                       required by the application.
                                       
  ------------------------------------------------------------------------

## Technology Stack and Dependencies

The application uses Python and the following packages:

  Package       Purpose
  ------------- -----------------------------------------------------------
  `pandas`      DataFrame operations and vulnerability report processing.
  `openpyxl`    Reading and writing Excel workbooks.
  `pyarrow`     Columnar data processing support.
  `packaging`   Software version comparison and validation.
  `loguru`      Logging and debugging support.
  `plotly`      Interactive charts and visualizations.
  `pyyaml`      YAML configuration support.
  `streamlit`   Web-based graphical user interface.

Additional Python standard-library modules used in the application
include `io`, `re`, `traceback`, and `time`.

## Installation

### Prerequisites

-   Python 3 installed.
-   Git installed if cloning the repository.
-   Internet connectivity for installing dependencies.
-   A Nessus Professional CSV or Excel scan report.

### 1. Clone the Repository

Replace the placeholder with the actual GitHub repository URL.

``` bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Nessus-FP-Analyzer
```

### 2. Create a Virtual Environment (Recommended)

**Windows:**

``` bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

``` bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

The project uses `modules.txt` as its dependency list.

**Windows:**

``` bash
python -m pip install -r modules.txt
```

**Linux / macOS:**

``` bash
python3 -m pip install -r modules.txt
```

## Run the Application

`run_app.py` is the main entry point. It launches the Streamlit
application, while `streamlit_app.py` provides the graphical interface.

**Windows:**

``` bash
python run_app.py
```

**Linux / macOS:**

``` bash
python3 run_app.py
```

After startup, open the local Streamlit URL displayed in the terminal in
your web browser.

## How to Use

1.  Start the application using the command for your operating system.
2.  Open the Streamlit interface in your browser.
3.  Upload a Nessus Professional scan report in a supported CSV or Excel
    format.
4.  Allow and wait for the analyzer to process the uploaded report.
5.  Review the generated classifications and dashboard information.
6.  Download the processed report for further review and submission.

### Output Classification

  --------------------------------------------------------------------------------
  Comment                             Meaning
  ----------------------------------- --------------------------------------------
  `OPEN`                              The finding remains classified as
                                      open (unique) by the analyzer and requires
                                      review.
                                      
  `FALSE POSITIVE`                    The finding meets the configured
                                      false-positive (duplicate) validation
                                      conditions.
                                      
  ---------------------------------------------------------------------------------

Automated classifications should be reviewed by a security analyst
before being used in client-facing assessment reports.

## Processing Workflow

``` text
Nessus CSV / Excel Report
          |
          v
     File Parsing
          |
          v
   Product Identification
          |
          v
 Fingerprint Generation
          |
          v
 Version / Date Extraction
          |
          v
 Installation Path Validation
          |
          v
 SSL-Specific Validation
          |
          v
 Vulnerability Processing Engine
          |
          v
 OPEN / FALSE POSITIVE
          |
          v
 Processed Report + Dashboard
```

The `streamlit_app.py` interface connects the uploaded report and user
interaction to processing functionality implemented in the `engine`
package.

## Product Configuration

The `config` directory contains product-related configuration data used
by the analyzer.

The `engine/product_detector.py` module provides product identification
functionality and exposes:

-   `detect_product`
-   `PRODUCTS`

The product configuration supports product identification and
categorization during vulnerability processing. Correct product
identification is important because software-specific vulnerability
correlation depends on recognizing the affected product.

The exact configuration filename and its internal schema should be
documented once confirmed.

## Troubleshooting

### Python is not recognized

Check whether Python is installed and available in PATH:

``` bash
python --version
```

On Linux/macOS:

``` bash
python3 --version
```

### Missing Python modules

Install dependencies again:

``` bash
python -m pip install -r modules.txt
```

Use `python3 -m pip` on Linux/macOS if required.

### Application fails to start

-   Run the command from the project root directory.
-   Confirm that all dependencies are installed.
-   Confirm that the `engine` and `config` directories are present.
-   Review the terminal traceback for the specific error.

### Excel processing issues

-   Confirm that the uploaded file is a supported CSV or Excel file.
-   Ensure that the Nessus report contains the columns expected by the
    application.
-   Check whether the workbook is corrupted or password-protected.

## Security and Data Handling

Nessus scan reports may contain sensitive infrastructure information,
including IP addresses, host details, software versions, and
vulnerability information.

Recommended practices:

-   Run the application in an approved and trusted environment.
-   Do not upload confidential client scan reports to public
    repositories.
-   Do not commit scan exports, processed reports, credentials, or other
    sensitive information to GitHub.
-   Keep Python and project dependencies updated.
-   Review generated classifications before external distribution.

## Disclaimer

Nessus False Positive Analyzer is an automation and assessment-support
tool. It is not a replacement for manual vulnerability validation,
security testing, or professional security assessment.

Classification results depend on the quality of Nessus scan data,
product identification, configured validation logic, and supported
vulnerability patterns.

Always validate important findings before marking them as false positive
or closing them in an official assessment report.

## Version Information

-   **Application:** Nessus False Positive Analyzer
-   **Release:** v1.1 Main Release
-   **Framework:** Streamlit
-   **Language:** Python
-   **Author:** Mr.Siddhesh

### Release Highlights

-   Windows and Linux validation enhancements.
-   Version-based superseded vulnerability correlation.
-   Linux software update chain validation.
-   Windows and Office security update chain validation.
-   Month-year-based validation.
-   Software installation path validation.
-   SSL false-positive checks.
-   Interactive dashboard and processed report generation.

------------------------------------------------------------------------

**Built by Mr.Siddhesh**\
*Automated Infrastructure Vulnerability Assessment Review Engine*
