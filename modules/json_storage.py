import json
import os


# ==========================
# Create File if Missing
# ==========================
def create_json_file(file_path):
    if not os.path.exists(file_path):
        with open(file_path, "w") as f:
            json.dump([], f)


# ==========================
# Read Data
# ==========================
def load_data(file_path):
    create_json_file(file_path)

    try:
        with open(file_path, "r") as f:
            return json.load(f)

    except json.JSONDecodeError:
        return []


# ==========================
# Save Data
# ==========================
def save_data(file_path, data):
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)


# ==========================
# Add New Record
# ==========================
def add_record(file_path, record):
    data = load_data(file_path)
    data.append(record)
    save_data(file_path, data)


# ==========================
# Get All Records
# ==========================
def get_records(file_path):
    return load_data(file_path)


# ==========================
# Delete All Records
# ==========================
def clear_records(file_path):
    save_data(file_path, [])