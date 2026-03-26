import db
from pyrogram.types import Message

def bye(args, message : Message, bot):
    db.clear_history(str(message.from_user.id))
    return "Пока пупсик"

def payment(args, message, bot):
    text = f"Оплата: {args['0']}"
    return text

COMMAND_DICT = {
    "/start" : {"text" : "Привет пупсик!"},
    "/payment" : {"func" : payment},
    "/bye" : {"func" : bye}
}

def command(command, text, message, bot):
    args = text.split(" ")[1:]
    func = command["func"]

    return func(args, message, bot)
    