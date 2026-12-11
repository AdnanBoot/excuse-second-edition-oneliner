from pathlib import Path


def main() -> None:
    excuse = (
        "A guy on a unicycle rear-ended my parked Prius, slipped me an expired "
        "Dave & Buster's card for insurance, and still talked the cop into "
        "citing me for weaving."
    )
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(excuse + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
