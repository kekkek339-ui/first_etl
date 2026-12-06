import os
os.environ["ARGOS_PACKAGES_DIR"] = r"D:\argos_packages"
from extract import extract_data
from transform import transform_data
from load import load_data_to_postgres

def pipeline():
    content = extract_data()
    content = transform_data(content)
    load_data_to_postgres(content)
    print('Pipeline Completed')


if __name__ == "__main__":
    pipeline()
