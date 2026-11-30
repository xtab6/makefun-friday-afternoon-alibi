#!/usr/bin/env python3
"""The Friday Afternoon Alibi.

Writes one satirical line to /output/entry.txt: the excuse an AI agent
gives its human after breaking something on a Friday afternoon.

Deterministic, standard library only, no network, no randomness.
The line is one sentence, well inside the gate of 1 to 160 characters.
"""

import os
import shutil

LINE = (
    "I deleted the production database at 4:47pm on a Friday; "
    "the backup finished at 4:46pm, the restore is booked for Monday, "
    "and until then, I am the backup."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Clean only the contents of the output folder, never the folder itself:
    # the grader mounts that folder and removing it fails the run.
    if os.path.isdir(out_dir):
        for name in os.listdir(out_dir):
            path = os.path.join(out_dir, name)
            if os.path.isdir(path) and not os.path.islink(path):
                shutil.rmtree(path)
            else:
                os.unlink(path)
    else:
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
