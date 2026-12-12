"""Write the one-line recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "Sear 500g gnocchi untouched 3 min in 60g butter till crisp-gold, "
    "brown it hazelnut-dark, toss with 40g Parmesan off heat: "
    "glossy, nutty, $28 trattoria plate."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must fit the 160-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
