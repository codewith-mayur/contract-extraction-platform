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

    try:

        text = (
            text
            .replace("```json", "")
            .replace("```", "")
            .replace("\\json", "")
            .strip()
        )

        return json.loads(text)

    except Exception as e:

        print(
            "JSON Parse Error:",
            e
        )

        return None


def merge_services(
    existing_services,
    new_services
):

    existing_services.extend(
        new_services
    )

    return existing_services


def merge_results(pack_results):

    merged = {
        "contract": {},
        "providers": []
    }

    provider_map = {}

    for pack in pack_results:

        parsed = parse_llm_json(
            pack.get(
                "extracted_data",
                ""
            )
        )

        if not parsed:
            continue

        #
        # Merge Contract
        #

        contract = parsed.get(
            "contract",
            {}
        )

        for key, value in contract.items():

            if value is not None:

                merged["contract"][
                    key
                ] = value

        #
        # Merge Providers
        #

        providers = parsed.get(
            "providers",
            []
        )

        for provider in providers:

            provider_name = (
                provider.get(
                    "provider_name"
                )
                or "UNKNOWN_PROVIDER"
            )

            if provider_name not in provider_map:

                provider_map[
                    provider_name
                ] = provider

            else:

                existing = (
                    provider_map[
                        provider_name
                    ]
                )

                existing_services = (
                    existing.get(
                        "services",
                        []
                    )
                )

                new_services = (
                    provider.get(
                        "services",
                        []
                    )
                )

                existing[
                    "services"
                ] = merge_services(
                    existing_services,
                    new_services
                )

    merged["providers"] = list(
        provider_map.values()
    )

    return merged


def main():

    results = load_results()

    output = merge_results(
        results
    )

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            output,
            file,
            indent=2,
            ensure_ascii=False
        )

    print(
        f"Created -> {OUTPUT_FILE}"
    )

    print(
        f"Providers -> "
        f"{len(output['providers'])}"
    )

    print(
        f"Services -> "
        f"{sum(len(p.get('services', [])) for p in output['providers'])}"
    )


if __name__ == "__main__":

    main()