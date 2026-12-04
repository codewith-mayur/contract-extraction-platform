import json


INPUT_FILE = (
    "data/output/pack_results.json"
)

OUTPUT_FILE = (
    "data/output/contract_extracted.json"
)


def load_results():

    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def parse_llm_json(text):

    text = (
        text
        .replace("```json", "")
        .replace("```", "")
        .strip()
    )

    try:
        return json.loads(text)

    except Exception:
        return None


def merge_results(pack_results):

    merged = {
        "contract": {},
        "providers": []
    }

    provider_map = {}

    for pack in pack_results:

        llm_output = (
            pack.get(
                "extracted_data",
                ""
            )
        )

        parsed = (
            parse_llm_json(
                llm_output
            )
        )

        if not parsed:
            continue

        contract = parsed.get(
            "Contract",
            {}
        )

        providers = contract.get(
            "Providers",
            []
        )

        for provider in providers:

            name = provider.get(
                "Name",
                "UNKNOWN"
            )

            if name not in provider_map:

                provider_map[name] = provider

            else:

                existing_services = (
                    provider_map[name]
                    .get(
                        "Services",
                        []
                    )
                )

                new_services = (
                    provider.get(
                        "Services",
                        []
                    )
                )

                existing_services.extend(
                    new_services
                )

                provider_map[name][
                    "Services"
                ] = existing_services

    merged["providers"] = list(
        provider_map.values()
    )

    return merged


def main():

    results = load_results()

    contract_json = (
        merge_results(results)
    )

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            contract_json,
            file,
            indent=2,
            ensure_ascii=False
        )

    print(
        f"Created -> {OUTPUT_FILE}"
    )

    print(
        f"Providers -> "
        f"{len(contract_json['providers'])}"
    )


if __name__ == "__main__":
    main()