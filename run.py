"""Entry point for the application."""
import subprocess
import sys

def main():
    """Run the Streamlit application."""
    subprocess.run([
        sys.executable, "-m", "streamlit", "run",
        "patient-care-agent/app.py"
    ])

if __name__ == "__main__":
    main()
