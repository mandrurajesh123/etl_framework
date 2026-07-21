from datetime import datetime


def file_exists(dbutils, file_path):

    try:

        dbutils.fs.ls(file_path)

        return True

    except Exception:

        return False


def move_to_archive(
        dbutils,
        source_path,
        archive_path,
        file_name,
        batch_id):

    archive_folder = f"{archive_path}/{batch_id}"

    dbutils.fs.mkdirs(archive_folder)

    dbutils.fs.mv(
        f"{source_path}/{file_name}",
        f"{archive_folder}/{file_name}"
    )


def generate_batch_id():

    return datetime.now().strftime("%Y%m%d_%H%M%S")