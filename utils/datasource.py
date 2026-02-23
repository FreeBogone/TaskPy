import sys
import yaml
import subprocess
from sqlalchemy import create_engine

def get_mssql_engine():
    with open('config/config.yaml', 'r', encoding="utf-8") as f:
        config = yaml.safe_load(f)

    engine = create_engine(
        config["datasources"]["sql01"]["sql_alchemy_string"],
        fast_executemany=True
    )

    return engine

def get_datalake_engine():
    with open('config/config.yaml', 'r', encoding="utf-8") as f:
        config = yaml.safe_load(f)

    engine = create_engine(
        config["datasources"]["datalake"]["sql_alchemy_string"],
    )

    return engine

def get_oracle_engine():
    with open('config/config.yaml', 'r', encoding="utf-8") as f:
        config = yaml.safe_load(f)

    engine = create_engine(
        config["datasources"]["oracle"]["sql_alchemy_string"],
    )

    return engine

def mount_share(path, username, password):
    """Mount a Windows network share."""
    subprocess.run(["net", "use", path, f"/user:{username}", password], shell=True)

def unmount_share(path):
    """Unmount a Windows network share."""
    subprocess.run(["net", "use", path, "/delete"], shell=True)