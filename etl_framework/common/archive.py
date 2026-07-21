from common.logger import info


def archive_files(
        dbutils,
        source_path,
        archive_path,
        tables,
        batch_id):

    archive_folder = f"{archive_path}/{batch_id}"

    dbutils.fs.mkdirs(archive_folder)

    for table in tables:

        file_name = table["file_name"]

        dbutils.fs.mv(

            f"{source_path}/{file_name}",

            f"{archive_folder}/{file_name}"

        )

        info(f"{file_name} archived")

    return archive_folder