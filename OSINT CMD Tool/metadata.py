import subprocess

def extract_metadata(filename):
    print(f"Extracting metadata from {filename}")

    # Only show exiftool results—do not load or print with PIL at all!
    print("Full metadata (exiftool):")
    try:
        result = subprocess.run(['exiftool', filename], capture_output=True, text=True, timeout=15)
        out = result.stdout.strip()
        if out:
            print(out)
        else:
            print("No metadata found by exiftool.")
    except FileNotFoundError:
        print("Exiftool not found. Please install exiftool for full metadata support.")
    except Exception as e:
        print(f"Exiftool failed: {e}")
