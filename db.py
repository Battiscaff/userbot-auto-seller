import json
def get_history(user_id):
    with open("histories.json", "r", encoding="utf-8") as f:
        histories = json.load(f)
    if user_id in histories.keys():
        history = histories[user_id]
    else:
        history = []
    
    return history

def write_history(user_id, history):
    with open("histories.json", "r", encoding="utf-8") as f:
        histories = json.load(f)
    histories[user_id] = history
    with open("histories.json", "w", encoding="utf-8") as f:
        json.dump(histories, f)

def clear_history(user_id):
    with open("histories.json", "r", encoding="utf-8") as f:
        histories = json.load(f)
    del histories[user_id]
    with open("histories.json", "w", encoding="utf-8") as f:
        json.dump(histories, f)