"""Emit my mom's most-repeated line as a single-line entry file."""

from pathlib import Path

MOM_LINE = (
    'Every phone call, before hello: "Udah makan belum?" '
    "(have you eaten?) — rice in the magic com, rendang in the fridge, "
    "don't buy food outside, it's dirty and expensive."
)


def emit() -> Path:
    assert 1 <= len(MOM_LINE) <= 200, f"line is {len(MOM_LINE)} chars"
    assert "\n" not in MOM_LINE
    for folder in (Path("/output"), Path("./output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(MOM_LINE, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    emit()
    print(MOM_LINE)
    print(f"{len(MOM_LINE)} characters")
