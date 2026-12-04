import json
import re


INPUT_FILE = (
    "data/output/document_intelligence_output.json"
)

OUTPUT_FILE = (
    "data/output/contract_packs.json"
)


SECTION_PATTERNS = [
    r"^SECTION\s+\d+",
    r"^ARTICLE\s+\d+",
    r"^ATTACHMENT\s+[A-Z0-9]+",
    r"^EXHIBIT\s+[A-Z0-9]+",
    r"^SCHEDULE\s+[A-Z0-9]+"
]


def is_section_header(text):

    text = text.strip().upper()

    for pattern in SECTION_PATTERNS:

        if re.match(
            pattern,
            text
        ):
            return True

    return False


def load_document():

    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def create_section_packs(
    paragraphs
):

    packs = []

    current_pack = None
    pack_counter = 1

    for paragraph in paragraphs:

        text = paragraph.get(
            "text",
            ""
        ).strip()

        if not text:
            continue

        if is_section_header(text):

            if current_pack:
                packs.append(
                    current_pack
                )

            current_pack = {
                "pack_id": pack_counter,
                "pack_type": "SECTION",
                "section_name": text,
                "content": ""
            }

            pack_counter += 1

            continue

        if current_pack is None:

            current_pack = {
                "pack_id": pack_counter,
                "pack_type": "PREAMBLE",
                "section_name": "DOCUMENT_START",
                "content": ""
            }

            pack_counter += 1

        current_pack["content"] += (
            text + "\n"
        )

    if current_pack:
        packs.append(
            current_pack
        )

    return packs


def create_table_packs(
    tables
):

    table_packs = []

    for idx, table in enumerate(
        tables,
        start=1
    ):

        table_packs.append(
            {
                "pack_id": f"TABLE_{idx}",
                "pack_type": "TABLE",
                "content": table
            }
        )

    return table_packs


def main():

    document = load_document()

    paragraphs = document.get(
        "paragraphs",
        []
    )

    tables = document.get(
        "tables",
        []
    )

    packs = []

    packs.extend(
        create_section_packs(
            paragraphs
        )
    )

    packs.extend(
        create_table_packs(
            tables
        )
    )

    result = {
        "total_packs": len(packs),
        "packs": packs
    }

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            result,
            file,
            indent=2,
            ensure_ascii=False
        )

    print(
        f"Created {len(packs)} packs"
    )

    print(
        f"Output -> {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()