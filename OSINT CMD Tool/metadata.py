import subprocess
from pathlib import Path

from utils import LookupError


def extract_metadata(filename):
    path = Path(filename).resolve()
    if not path.is_file():
        raise LookupError("Metadata input must be an existing file.")
    try:
        result = subprocess.run(
            ["exiftool", str(path)], capture_output=True, text=True, timeout=15
        )
    except FileNotFoundError:
        raise LookupError("Install ExifTool and add it to PATH.") from None
    except subprocess.TimeoutExpired:
        raise LookupError("ExifTool timed out.") from None
    except (OSError, UnicodeError):
        raise LookupError("Could not read ExifTool output.") from None
    if result.returncode:
        raise LookupError(f"ExifTool failed with exit code {result.returncode}.")
    output = result.stdout.strip()
    return {"metadata": output} if output else {}
