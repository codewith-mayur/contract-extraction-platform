import json
import pandas as pd


INPUT_FILE = (
    "data/output/contract_extracted.json"
)


def load_contract():

    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def build_provider_df(contract):

    rows = []

    providers = contract.get(
        "providers",
        []
    )

    for provider in providers:

        rows.append(
            {
                "provider_name":
                    provider.get(
                        "provider_name"
                    ),

                "tax_id":
                    provider.get(
                        "tax_id"
                    ),

                "effective_from_date":
                    provider.get(
                        "effective_from_date"
                    ),

                "effective_to_date":
                    provider.get(
                        "effective_to_date"
                    )
            }
        )

    return pd.DataFrame(rows)


def build_service_df(contract):

    rows = []

    providers = contract.get(
        "providers",
        []
    )

    for provider in providers:

        provider_name = (
            provider.get(
                "provider_name"
            )
        )

        for service in provider.get(
            "services",
            []
        ):

            rows.append(
                {
                    "provider_name":
                        provider_name,

                    "service_type":
                        service.get(
                            "service_type"
                        ),

                    "service_name":
                        service.get(
                            "service_name"
                        )
                }
            )

    return pd.DataFrame(rows)


def build_code_df(contract):

    rows = []

    providers = contract.get(
        "providers",
        []
    )

    for provider in providers:

        provider_name = (
            provider.get(
                "provider_name"
            )
        )

        for service in provider.get(
            "services",
            []
        ):

            service_name = (
                service.get(
                    "service_name"
                )
            )

            for code in service.get(
                "codes",
                []
            ):

                rows.append(
                    {
                        "provider_name":
                            provider_name,

                        "service_name":
                            service_name,

                        "code_type":
                            code.get(
                                "code_type"
                            ),

                        "code":
                            code.get(
                                "code"
                            ),

                        "effective_from_date":
                            code.get(
                                "effective_from_date"
                            ),

                        "effective_to_date":
                            code.get(
                                "effective_to_date"
                            )
                    }
                )

    return pd.DataFrame(rows)


def build_rate_df(contract):

    rows = []

    providers = contract.get(
        "providers",
        []
    )

    for provider in providers:

        provider_name = (
            provider.get(
                "provider_name"
            )
        )

        for service in provider.get(
            "services",
            []
        ):

            service_name = (
                service.get(
                    "service_name"
                )
            )

            for rate in service.get(
                "rates",
                []
            ):

                rows.append(
                    {
                        "provider_name":
                            provider_name,

                        "service_name":
                            service_name,

                        "effective_from_date":
                            rate.get(
                                "effective_from_date"
                            ),

                        "effective_to_date":
                            rate.get(
                                "effective_to_date"
                            ),

                        "reimbursement_amt":
                            rate.get(
                                "reimbursement_amt"
                            ),

                        "reimbursement_rate":
                            rate.get(
                                "reimbursement_rate"
                            ),

                        "reimbursement_methodology":
                            rate.get(
                                "reimbursement_methodology"
                            ),

                        "method_of_payment":
                            rate.get(
                                "method_of_payment"
                            )
                    }
                )

    return pd.DataFrame(rows)


def main():

    contract = load_contract()

    provider_df = (
        build_provider_df(contract)
    )

    service_df = (
        build_service_df(contract)
    )

    code_df = (
        build_code_df(contract)
    )

    rate_df = (
        build_rate_df(contract)
    )

    print(
        "\nProvider DF\n"
    )

    print(
        provider_df.head()
    )

    print(
        "\nService DF\n"
    )

    print(
        service_df.head()
    )

    print(
        "\nCode DF\n"
    )

    print(
        code_df.head()
    )

    print(
        "\nRate DF\n"
    )

    print(
        rate_df.head()
    )

    provider_df.to_csv(
        "data/output/provider_df.csv",
        index=False
    )

    service_df.to_csv(
        "data/output/service_df.csv",
        index=False
    )

    code_df.to_csv(
        "data/output/code_df.csv",
        index=False
    )

    rate_df.to_csv(
        "data/output/rate_df.csv",
        index=False
    )

    print(
        "\nDataFrames created successfully"
    )


if __name__ == "__main__":
    main()