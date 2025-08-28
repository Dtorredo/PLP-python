"""
Reads a file specified by the user, applies a simple transformation,
and writes the result to a new file. Handles common file errors.
"""

from pathlib import Path
import sys

def prompt_filename():
    try:
        name = input("Enter the path to the input file: ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled.")
        sys.exit(1)
    return Path(name)

def choose_mode():
    modes = {
        "1": "uppercase",
        "2": "lowercase",
        "3": "line_numbers",
        "4": "replace_text",
        "5": "none (copy)"
    }
    print("\nChoose a modification mode:")
    for k, v in modes.items():
        print(f"  {k}. {v}")
    choice = input("Mode [1-5]: ").strip()
    return choice if choice in modes else "5"

def apply_transformation(text, mode):
    if mode == "1":  # uppercase
        return text.upper()
    if mode == "2":  # lowercase
        return text.lower()
    if mode == "3":  # add line numbers
        lines = text.splitlines()
        numbered = [f"{i+1:4}: {line}" for i, line in enumerate(lines)]
        return "\n".join(numbered) + ("\n" if text.endswith("\n") else "")
    if mode == "4":  # simple replace
        old = input("Text to replace (old): ")
        new = input("Replacement text (new): ")
        return text.replace(old, new)
    # default: no modification (copy)
    return text

def build_output_path(input_path: Path, mode: str):
    stem = input_path.stem
    suffix = input_path.suffix
    mode_tag = {
        "1": "uppercase",
        "2": "lowercase",
        "3": "lined",
        "4": "replaced",
        "5": "copy"
    }.get(mode, "modified")
    out_name = f"{stem}_modified_{mode_tag}{suffix}"
    return input_path.with_name(out_name)

def main():
    input_path = prompt_filename()

    # Try opening and reading the input file with error handling
    try:
        text = input_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"Error: File not found: {input_path}")
        sys.exit(2)
    except PermissionError:
        print(f"Error: Permission denied when reading: {input_path}")
        sys.exit(3)
    except UnicodeDecodeError:
        # Try reading as binary then decode with replace
        try:
            raw = input_path.read_bytes()
            text = raw.decode("utf-8", errors="replace")
            print("Warning: file contained undecodable bytes; decoded with replacement.")
        except Exception as e:
            print(f"Error reading file as binary: {e}")
            sys.exit(4)
    except Exception as e:
        print(f"Unexpected error reading file: {e}")
        sys.exit(5)

    mode = choose_mode()
    transformed = apply_transformation(text, mode)
    output_path = build_output_path(input_path, mode)

    # Write output with error handling
    try:
        output_path.write_text(transformed, encoding="utf-8")
    except PermissionError:
        print(f"Error: Permission denied when writing: {output_path}")
        sys.exit(6)
    except Exception as e:
        print(f"Unexpected error writing file: {e}")
        sys.exit(7)

    print(f"Modified file written to: {output_path}")

if __name__ == "__main__":
    main()