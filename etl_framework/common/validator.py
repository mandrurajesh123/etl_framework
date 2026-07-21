def validate_files(
        dbutils,
        source_path,
        tables):

    missing_files = []

    for table in tables:

        file_name = table["file_name"]

        try:

            dbutils.fs.ls(
                f"{source_path}/{file_name}"
            )

        except Exception:

            missing_files.append(file_name)

    if missing_files:

        raise Exception(
            f"Missing Files : {missing_files}"
        )