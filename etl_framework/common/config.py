import json

def load_environment(environment: str):

    config_file = f"/Workspace/Users/mandrurajesh89@gmail.com/etl_framework/etl_framework/config/{environment}.json"

    with open(config_file, "r") as f:
        return json.load(f)


def load_tables():

    table_file = "/Workspace/Users/mandrurajesh89@gmail.com/etl_framework/etl_framework/metadata/tables.json"

    with open(table_file, "r") as f:
        return json.load(f)["tables"]