"""
FIN 331 Final Project | Team Free Agents

Rebuild the dataset, event list, statistical tables,
figures, and research report.

Usage:
    python run_all.py
    python run_all.py --fresh

Supports local execution and authorized cloud environments.
"""

import importlib.util
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent

OUTPUTS = HERE / "outputs"
DOWNLOADS = HERE / "data" / "raw"

STEPS = [
    ("build_dataset.py", "Download and prepare financial data"),
    ("build_events.py", "Identify analyst recommendation events"),
    ("analyze_events.py", "Calculate statistical results"),
    ("make_report.py", "Generate figures and research report"),
]

PACKAGES = [
    "pandas",
    "numpy",
    "requests",
    "dotenv",
    "scipy",
    "statsmodels",
    "matplotlib",
]

GENERATED = [
    (HERE / "data" / "clean", ".csv"),
    (OUTPUTS, ".csv"),
    (OUTPUTS, ".png"),
    (OUTPUTS, ".txt"),
    (HERE / "logs", ".csv"),
]

REQUIRED_OUTPUTS = [
    "table_1_bank_comparison.csv",
    "table_2_bank_tests.csv",
    "table_3_regression.csv",
    "table_4_direction.csv",
    "table_5_bank_profile.csv",
    "report.txt",
]

WIDTH = 100


def say(text=""):
    print(text, flush=True)


def check_packages():

    missing = [
        name for name in PACKAGES
        if importlib.util.find_spec(name) is None
    ]

    if missing:
        raise RuntimeError(
            "Missing packages: "
            + ", ".join(missing)
            + "\nInstall with: pip install -r requirements.txt"
        )


def prepare_directories():

    directories = [
        HERE / "data" / "raw",
        HERE / "data" / "clean",
        HERE / "logs",
        OUTPUTS,
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)


def have_key():

    from dotenv import dotenv_values

    key = (
        os.environ.get("FMP_API_KEY")
        or dotenv_values(HERE / ".env").get("FMP_API_KEY")
    )

    return bool(key and key.strip())


def delete_files(folder, ending, subfolders=False):

    if not folder.exists():
        return 0

    files = (
        list(folder.rglob("*" + ending))
        if subfolders
        else list(folder.glob("*" + ending))
    )

    deleted = 0

    for file in files:

        if not file.is_file():
            continue

        try:
            file.unlink()
            deleted += 1

        except PermissionError:
            raise RuntimeError(
                f"Cannot delete {file}. "
                "Close the file and try again."
            )

    return deleted


def clean_up(fresh=False):

    saved = len(list(DOWNLOADS.rglob("*.csv")))

    if fresh and not have_key():
        raise RuntimeError(
            "A fresh download requires an FMP API key. "
            "No existing files were deleted."
        )

    if saved == 0 and not have_key():
        raise RuntimeError(
            "No saved downloads or FMP API key were found. "
            "Add FMP_API_KEY to your local .env file "
            "or authorized environment."
        )

    from build_dataset import STOCKS

    needed = 3 * len(STOCKS) + 1

    if saved < needed and not have_key():
        raise RuntimeError(
            f"Only {saved} of {needed} downloads are available. "
            "An FMP API key is required to retrieve the rest."
        )

    deleted = sum(
        delete_files(folder, ending)
        for folder, ending in GENERATED
    )

    say(f"Deleted {deleted} previously generated files.")

    if fresh:

        removed = delete_files(
            DOWNLOADS,
            ".csv",
            subfolders=True
        )

        say(f"Deleted {removed} cached downloads.")

    elif saved > 0:

        say(f"Reusing {saved} saved downloads.")

    else:

        say("Downloading financial data from FMP.")


def run_step(number, script, purpose):

    say()
    say("#" * WIDTH)
    say(f"STEP {number} OF {len(STEPS)}: {purpose}")
    say("#" * WIDTH)

    started = time.time()

    result = subprocess.run(
        [sys.executable, str(HERE / script)],
        cwd=str(HERE),
        env=os.environ.copy()
    )

    if result.returncode != 0:

        raise RuntimeError(
            f"{script} failed. "
            "The remaining pipeline steps were not executed."
        )

    elapsed = time.time() - started

    say(f"Step completed in {elapsed:.1f} seconds.")


def validate_outputs():

    missing = [
        filename
        for filename in REQUIRED_OUTPUTS
        if not (OUTPUTS / filename).is_file()
        or (OUTPUTS / filename).stat().st_size == 0
    ]

    if missing:

        raise RuntimeError(
            "Pipeline finished but required results are "
            "missing or empty:\n"
            + "\n".join(missing)
        )

    say()
    say("All required research tables and report verified.")


def run_pipeline(fresh=False):

    started = time.time()

    check_packages()
    prepare_directories()
    clean_up(fresh)

    for number, (script, purpose) in enumerate(
        STEPS,
        start=1
    ):

        run_step(number, script, purpose)

    validate_outputs()

    say()
    say("=" * WIDTH)
    say("PIPELINE COMPLETED SUCCESSFULLY")
    say(f"Total runtime: {time.time() - started:.1f} seconds")
    say("=" * WIDTH)

    say("Generated research files:")

    for file in sorted(OUTPUTS.iterdir()):

        if file.is_file():

            say(f"  outputs/{file.name}")

    say()
    say("Read outputs/report.txt for the research findings.")

    return OUTPUTS


def main():

    unknown = [
        arg for arg in sys.argv[1:]
        if arg != "--fresh"
    ]

    if unknown:

        sys.exit(
            "Unknown option: "
            + ", ".join(unknown)
        )

    fresh = "--fresh" in sys.argv[1:]

    try:

        run_pipeline(fresh=fresh)

    except Exception as error:

        say(f"\nPIPELINE FAILED: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
