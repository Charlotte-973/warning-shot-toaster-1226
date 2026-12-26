#!/usr/bin/env python3
"""Write one guilty toaster's excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, but you keep prying stuck toast out of my live coils "
    "with a butter knife — consider this charcoal slice a warning shot."
)


def main() -> None:
    # Ensure the output file is world-readable regardless of the
    # caller's umask (e.g. a restrictive 077 in the judging sandbox).
    os.umask(0o022)
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local-run fallback when /output is not writable.
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        path = os.path.join(local_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    # Explicitly make the result world-readable; umask alone does not
    # loosen permissions on a pre-existing file.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
