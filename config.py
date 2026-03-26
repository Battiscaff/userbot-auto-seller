import json

def get_config(key : str):
    with open("config.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    return data[key]

def get_all_config():
    with open("config.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    return data

def set_config(key : str, value):
    with open("config.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    data[key] = value
    with open("config.json", "w", encoding="utf-8") as f:
        data = json.dump(data,f)