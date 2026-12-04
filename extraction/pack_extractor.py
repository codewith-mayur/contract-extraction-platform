import json
from pathlib import Path

from extraction.llm_client import get_llm_client


PACK_FILE = (
    "data/output/contract_packs.json"
)

PROMPT_FILE = (
    "extraction/prompts/contract_extraction_prompt.txt"
)

OUTPUT_FILE = (
    "data/output/pack_results.json"
)


def load_packs():

    with open(
        PACK_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def load_prompt():

    return Path(
        PROMPT_FILE
    ).read_text(
        encoding="utf-8"
    )


def extract_single_pack(
    client,
    prompt,
    pack
):

    response = (
        client.chat.completions.create(
            model="openai/gpt-4o",
            temperature=0,
            messages=[
                {
                    "role": "system",
                    "content": prompt
                },
                {
                    "role": "user",
                    "content": json.dumps(
                        pack,
                        ensure_ascii=False
                    )
                }
            ]
        )
    )

    result = (
        response
        .choices[0]
        .message
        .content
    )

    return {
        "pack_id": pack["pack_id"],
        "pack_type": pack["pack_type"],
        "extracted_data": result
    }


def main():

    client = get_llm_client()

    prompt = load_prompt()

    data = load_packs()

    packs = data.get(
        "packs",
        []
    )

    results = []

    total = len(packs)

    for idx, pack in enumerate(
        packs,
        start=1
    ):

        print(
            f"Processing Pack "
            f"{idx}/{total}"
        )

        result = extract_single_pack(
            client,
            prompt,
            pack
        )

        results.append(
            result
        )

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            results,
            file,
            indent=2,
            ensure_ascii=False
        )

    print(
        f"Saved -> {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()