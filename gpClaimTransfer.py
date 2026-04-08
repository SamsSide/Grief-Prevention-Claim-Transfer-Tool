from __future__ import annotations

from pathlib import Path


def resolve_claim_data_dir() -> Path:
    candidates = [Path("Claim Data"), Path("ClaimData")]
    for candidate in candidates:
        if candidate.is_dir():
            return candidate
    raise FileNotFoundError(
        "Could not find a 'Claim Data' or 'ClaimData' directory in the current folder."
    )


def main() -> None:
    original = input("Enter the original UUID: ")
    replacement = input("Enter the replacement UUID: ")

    claim_data_dir = resolve_claim_data_dir()
    modified_files = 0
    deleted_files = 0

    for path in claim_data_dir.rglob("*"):
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            # Fall back to a permissive decode to avoid hard failures.
            text = path.read_text(encoding="utf-8", errors="replace")

        if original in text:
            new_text = text.replace(original, replacement)
            path.write_text(new_text, encoding="utf-8")
            modified_files += 1
        else:
            path.unlink()
            deleted_files += 1

    print(
        f"Processed '{claim_data_dir}'. "
        f"Modified {modified_files} files and deleted {deleted_files} files."
    )


if __name__ == "__main__":
    main()
