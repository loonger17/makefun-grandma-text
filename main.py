import os
from pathlib import Path


if __name__ == "__main__":
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # The comic contrast pairs a frozen soup with the leftovers of repeated broken visits.
    entry = "I froze your soup beside the leftovers from every time you said you'd stop by.".strip()
    if len(entry) > 120 or "\n" in entry or "\r" in entry:
        raise ValueError("entry.txt must contain one line of at most 120 characters")
    (output_dir / "entry.txt").write_bytes(
        f"{entry}\n".encode("utf-8")
    )
