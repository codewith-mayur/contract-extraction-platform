def create_contract_pack(
        pack_id,
        section_name,
        content
):

    return {
        "pack_id": pack_id,
        "pack_type": "CONTRACT_SECTION",
        "section_name": section_name,
        "content": content
    }