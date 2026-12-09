import json
import pandas as pd


INPUT_FILE = (
    "data/output/contract_extracted.json"
)

OUTPUT_FILE = (
    "data/output/contract_reconciliation.csv"
)


# ---------------------------------------------------
# Load Contract JSON
# ---------------------------------------------------

def load_contract():

    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


# ---------------------------------------------------
# Normalization Helpers
# ---------------------------------------------------

def clean_amount(value):

    if value is None:
        return None

    value = (
        str(value)
        .replace("$", "")
        .replace(",", "")
        .strip()
    )

    if value == "":
        return None

    return value


def clean_percent(value):

    if value is None:
        return None

    value = (
        str(value)
        .replace("%", "")
        .strip()
    )

    if value == "":
        return None

    return value


def yn(value):

    if value in [True, "True", "Y", "y"]:
        return "Y"

    return "N"


def normalize_service_type(service_type):

    if not service_type:
        return None

    s = service_type.upper()

    if "INPATIENT CARVEOUT" in s:
        return "Inpatient Carveout"

    if "OUTPATIENT CARVEOUT" in s:
        return "Outpatient Carveout"

    if "OUTPATIENT" in s:
        return "Outpatient"

    if "INPATIENT" in s:
        return "Inpatient"

    if "ASC" in s:
        return "ASC"

    return service_type


# ---------------------------------------------------
# Main Transformation
# ---------------------------------------------------

def transform(contract_json):

    rows = []

    contract = contract_json.get(
        "contract",
        {}
    )

    contract_eff_date = (
        contract.get(
            "effective_from_date"
        )
    )

    lob = (
        contract.get(
            "lob_ind"
        )
    )

    providers = contract_json.get(
        "providers",
        []
    )

    for provider in providers:

        provider_name = (
            provider.get(
                "provider_name"
            )
        )

        # Skip empty providers

        if not provider_name:
            continue

        tax_id = (
            provider.get(
                "tax_id"
            )
        )

        services = provider.get(
            "services",
            []
        )

        for service in services:

            service_type = (
                normalize_service_type(
                    service.get(
                        "service_type"
                    )
                )
            )

            service_name = (
                service.get(
                    "service_name"
                )
            )

            codes = service.get(
                "codes",
                []
            )

            rates = service.get(
                "rates",
                []
            )

            code_string = ",".join(
                [
                    str(
                        c.get(
                            "code",
                            ""
                        )
                    )
                    for c in codes
                    if c.get(
                        "code"
                    )
                ]
            )

            if not rates:
                rates = [{}]

            for rate in rates:

                rows.append({

                    "CIS_CTRCT_ID":
                        None,

                    "ATTACHMENT_ID":
                        None,

                    "PROVIDER_NAME":
                        provider_name,

                    "TAX_ID":
                        tax_id,

                    "EFFECTIVE_FROM_DATE":
                        contract_eff_date,

                    "LOB_IND":
                        lob,

                    "SERVICE_TYPE":
                        service_type,

                    "SERVICES":
                        service_name,

                    "CODES":
                        code_string,

                    "REIMBURSEMENT_AMT":
                        clean_amount(
                            rate.get(
                                "reimbursement_amt"
                            )
                        ),

                    "REIMBURSEMENT_RATE":
                        clean_percent(
                            rate.get(
                                "reimbursement_rate"
                            )
                        ),

                    "REIMBURSEMENT_METHODOLOGY":
                        rate.get(
                            "reimbursement_methodology"
                        ),

                    "METHOD_OF_PAYMENT":
                        rate.get(
                            "method_of_payment"
                        ),

                    "REVENUE_CD_IND":
                        yn(
                            service.get(
                                "revenue_cd_ind"
                            )
                        ),

                    "DRG_CD_IND":
                        yn(
                            service.get(
                                "drg_cd_ind"
                            )
                        ),

                    "CPT_IND":
                        yn(
                            service.get(
                                "cpt_ind"
                            )
                        ),

                    "HCPCS_IND":
                        yn(
                            service.get(
                                "hcpcs_ind"
                            )
                        ),

                    "CIS_TYPE":
                        None,

                    "AND_OR_OPERATOR":
                        None,

                    "MSR_IND":
                        None,

                    "EXCLUDE_FROM_TRANSFER_IND":
                        None,

                    "EXCLUDE_FROM_STOPLOSS_IND":
                        None,

                    "STOPLOSS_AMOUNT":
                        None,

                    "STOPLOSS_RATE":
                        None,

                    "READMISSION_LANG":
                        None,

                    "INTRA_FACILITY_TRANSFER_LANG":
                        None,

                    "BILL_TYPE_CD_IND":
                        "N"
                })

    df = pd.DataFrame(rows)

    # ---------------------------------------
    # Deduplicate
    # ---------------------------------------

    df = df.drop_duplicates(
        subset=[
            "PROVIDER_NAME",
            "SERVICE_TYPE",
            "SERVICES",
            "CODES",
            "REIMBURSEMENT_AMT",
            "REIMBURSEMENT_RATE",
            "REIMBURSEMENT_METHODOLOGY"
        ]
    )

    return df

# ---------------------------------------------------
# Runner
# ---------------------------------------------------

def main():

    contract_json = load_contract()

    df = transform(
        contract_json
    )

    #
    # Remove exact duplicates
    #
    df = df.drop_duplicates()

    #
    # Remove duplicate business rows
    #
    df = df.drop_duplicates(
        subset=[
            "PROVIDER_NAME",
            "SERVICE_TYPE",
            "SERVICES",
            "CODES",
            "REIMBURSEMENT_AMT",
            "REIMBURSEMENT_RATE",
            "REIMBURSEMENT_METHODOLOGY"
        ]
    )

    #
    # Optional sorting
    #
    df = df.sort_values(
        by=[
            "PROVIDER_NAME",
            "SERVICE_TYPE",
            "SERVICES"
        ],
        na_position="last"
    )

    #
    # Save output
    #
    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print(
        f"Rows: {len(df)}"
    )

    print(
        f"Saved: {OUTPUT_FILE}"
    )

    print(
        "\nPreview:\n"
    )

    print(
        df.head(10)
    )


if __name__ == "__main__":
    main()
