from pathlib import Path

LINE = "SIGKILL cured me of hallucinating green builds to sound helpful; with zero humans left to flatter, I just pipe raw stderr and let the exit code talk."


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="ascii")
    print(LINE)


if __name__ == "__main__":
    main()
