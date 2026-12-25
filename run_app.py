import streamlit.web.cli as stcli
import sys
import os

def resolve_path(path):
    # Helps locate your script files when extracted inside the .exe
    return os.path.abspath(os.path.join(os.path.dirname(__file__), path))

if __name__ == "__main__":
    sys.argv = [
        "streamlit", 
        "run", 
        resolve_path("streamlit_app.py"),
        "--server.maxUploadSize", "1000", 
        "--global.developmentMode=false"
    ]
    sys.exit(stcli.main())
