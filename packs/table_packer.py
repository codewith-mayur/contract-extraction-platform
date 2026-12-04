def create_table_pack(
        table_id,
        table
):

    return {
        "pack_id": f"TABLE_{table_id}",
        "pack_type": "TABLE",
        "table": table
    }