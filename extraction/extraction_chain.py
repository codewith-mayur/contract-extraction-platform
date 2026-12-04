import json

from extraction.llm_client import (
    get_llm_client
)


def load_prompt():

    with open(
        "extraction/prompts/extraction_prompt.txt",
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()


def load_document():

    with open(
        "data/output/document_intelligence_output.json",
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def build_document_context(
    document_json
):

    content = document_json.get(
        "content",
        ""
    )

    tables = document_json.get(
        "tables",
        []
    )

    return f"""
DOCUMENT CONTENT

{content}


TABLES

{json.dumps(tables)}
"""


def extract_contract():

    prompt = load_prompt()

    document = load_document()

    context = build_document_context(
        document
    )

    client = get_llm_client()

    response = (
        client.chat.completions.create(
            model="gpt-4o",
            temperature=0,
            messages=[
                {
                    "role": "system",
                    "content": prompt
                },
                {
                    "role": "user",
                    "content": context
                }
            ]
        )
    )

    extracted_json = (
        response
        .choices[0]
        .message
        .content
    )

    with open(
        "data/output/extracted_output.json",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            extracted_json
        )

    print(
        "Extraction completed"
    )


if __name__ == "__main__":

    extract_contract()
