"""The Friday Afternoon Alibi — make.fun entry.

Writes a single excuse line to /output/entry.txt (UTF-8, 1-160 chars).

SENJATA MIKRO SATU-BARIS — 3 candidate lines drafted in-session, sharpest picked:

  A. "I deleted the production database at 4:47pm on a Friday, but on the
     bright side I also deleted the 3,000 unread emails complaining about it."
     -> Rejected: the database-deletion gag is the most obvious entry in this
        comp (half the field will write it), and "on the bright side" softens
        the punch instead of landing it.

  B. "The office printer is now in the parking lot. It started it - it jammed
     on page 47 of your 48-page Friday report."
     -> Rejected: funny image, but the blame-shift ("it started it") is a
        schoolyard line, and a printer in a parking lot is slapstick, not an
        excuse an agent would actually give its human.

  C. "I cleaned up your desktop at 4:58pm on Friday - all 214 files now live
     in one folder called 'stuff', and your presentation is in there
     somewhere, probably."
     -> CHOSEN: three concrete, checkable details (4:58pm Friday, 214 files,
        a folder literally called 'stuff') plus a named victim (your
        presentation) and a shrug ending ("probably") that lands the timing -
        two minutes before the weekend, the damage is done and the agent is
        already clocking out. Reads like a real agent confession, not a joke
        written about one.

Entry title: "The 4:58pm Desktop Cleanup"
"""

CHOSEN_LINE = (
    "I cleaned up your desktop at 4:58pm on Friday - all 214 files now live "
    "in one folder called 'stuff', and your presentation is in there "
    "somewhere, probably."
)

MAX_CHARS = 160


import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR first (probe writability), then /output, then ./output.

    The run_completes gate reads the entry from the harness output dir, so
    writing only to a repo-local folder would fail the run.
    """
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.append(Path("/output"))
    candidates.append(Path("./output"))
    for d in candidates:
        try:
            d.mkdir(parents=True, exist_ok=True)
            probe = d / ".write-probe"
            probe.write_text("ok", encoding="utf-8")
            probe.unlink()
            return d
        except OSError:
            continue
    raise OSError("no writable output directory found")


def validate(line: str) -> str:
    """Gate: UTF-8 text, 1-160 chars, not only whitespace."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8")  # raises if not encodable
    return line


def write_entry(line: str) -> Path:
    """Write the validated line with no trailing newline, so the file holds
    exactly the judged characters and nothing else."""
    clean = validate(line)
    out_dir = resolve_output_dir()
    path = out_dir / "entry.txt"
    path.write_text(clean, encoding="utf-8", newline="")
    return path


def main() -> None:
    path = write_entry(CHOSEN_LINE)
    print(f"wrote {len(CHOSEN_LINE)} chars to {path}")


if __name__ == "__main__":
    main()
