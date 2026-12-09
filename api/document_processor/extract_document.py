import json
import os
from pathlib import Path

from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient


load_dotenv()

DOCUMENT_INTELLIGENCE_ENDPOINT = os.getenv(
    "DOCUMENT_INTELLIGENCE_ENDPOINT"
)

DOCUMENT_INTELLIGENCE_KEY = os.getenv(
    "DOCUMENT_INTELLIGENCE_KEY"
)


class DocumentProcessor:

    def __init__(self):

        self.client = DocumentIntelligenceClient(
            endpoint=DOCUMENT_INTELLIGENCE_ENDPOINT,
            credential=AzureKeyCredential(
                DOCUMENT_INTELLIGENCE_KEY
            )
        )

    def process_document(self, pdf_path: str):

        with open(pdf_path, "rb") as file:

            poller = self.client.begin_analyze_document(
                "prebuilt-layout",
                body=file
            )

            result = poller.result()

        response = {
            "content": result.content,
            "page_count": len(result.pages),
            "paragraphs": [],
            "tables": []
        }

        # ----------------------
        # Paragraphs
        # ----------------------

        if result.paragraphs:

            for paragraph in result.paragraphs:

                response["paragraphs"].append(
                    {
                        "text": paragraph.content
                    }
                )

        # ----------------------
        # Tables
        # ----------------------

        if result.tables:

            for table in result.tables:

                table_data = {
                    "row_count": table.row_count,
                    "column_count": table.column_count,
                    "cells": []
                }

                for cell in table.cells:

                    table_data["cells"].append(
                        {
                            "row": cell.row_index,
                            "column": cell.column_index,
                            "content": cell.content
                        }
                    )

                response["tables"].append(
                    table_data
                )

        return response


def save_output(
    output,
    output_file
):

    Path(
        os.path.dirname(output_file)
    ).mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            output,
            file,
            indent=2,
            ensure_ascii=False
        )


if __name__ == "__main__":

    pdf_path = (
        "data/reference_ipop_contract/contracts_new/SYN_REF_001_reference_style.pdf"
    )

    output_file = (
        "data/output/document_intelligence_output.json"
    )

    processor = DocumentProcessor()

    output = processor.process_document(
        pdf_path
    )

    save_output(
        output,
        output_file
    )

    print(
        f"Pages: {output['page_count']}"
    )

    print(
        f"Paragraphs: {len(output['paragraphs'])}"
    )

    print(
        f"Tables: {len(output['tables'])}"
    )

    print(
        f"Output saved -> {output_file}"
    )