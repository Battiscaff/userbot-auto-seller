from pyrogram import Client
from pyrogram.types import Message
from pyrogram import filters
from pyrogram.enums import ChatAction, ChatType
from app import gpt
from app import commands
import logging
import config

bot = Client(name=config.get_config("telegram_login"), 
             api_id=config.get_config("telegram_api_id"), 
             api_hash=config.get_config("telegram_api_hash"),
             phone_number=config.get_config("telegram_phone"),
            lang_code="ru")

HELP_TEXT = """Здравствуйте! Это меню userbot.

Чтобы проверить работу общения, напишите в этот чат любое сообщение (не команду)

Чтобы изменить параметры можно воспользоваться командами (напр. /change_example новое значене):
{0}Если прописать команду без нового значения (напр. /change_example), то я отправлю вам значение параметра.
"""


@bot.on_message(filters.chat("me") & filters.command(["help", "info", "commands", "menu"]))
async def help(client: Client, message: Message):
    commands_text = ""
    for i in config.get_all_config().keys():
        commands_text+="/change_"+i+" (новое значение без скобок)\n"
    await message.reply(HELP_TEXT.format(commands_text))

@bot.on_message(filters.chat("me") & filters.text)
async def change(client: Client, message: Message):
    list = message.text.split(" ")
    for item in config.get_all_config().items():
        key = item[0]
        last_value = item[1]
        if list[0] == "/change_" + key:
            if len(list) > 1:
                values = list[1:]
                new_value = ""
                for v in values:
                    new_value+=f"{v} "
                config.set_config(key, new_value)
                await message.reply(f"Значение задано!\nПрошлое значение:\n{last_value}\nЗаданное значение:\n{new_value}")
                break
            else:
                await message.reply(f"Значение:\n{last_value}")
                break
    else:
        if config.get_config("working"):
            await client.send_chat_action(message.chat.id, ChatAction.TYPING)
            text : str = await gpt.answer(message.text,str(message.from_user.id))
            for i in commands.COMMAND_DICT.keys():
                f = text.find(i)
                if f!=-1:
                    command = commands.COMMAND_DICT[text[f:f+len(i)]]
                    if "func" in command.keys():
                        text = commands.command(command, text, message, client)
                    else:
                        text = command["text"]
            await message.reply(text)

@bot.on_message(filters.text)
async def answer(client: Client, message: Message):
    if message.chat.type == ChatType.PRIVATE and config.get_config("working"):
        await client.send_chat_action(message.chat.id, ChatAction.TYPING)
        text : str = await gpt.answer(message.text,str(message.from_user.id))
        for i in commands.COMMAND_DICT.keys():
            f = text.find(i)
            if f!=-1:
                command = commands.COMMAND_DICT[text[f:f+len(i)]]
                if "func" in command.keys():
                    text = commands.command(command, text, message, client)
                else:
                    text = command["text"]
        await message.reply(text)

logging.basicConfig(level=logging.INFO)
bot.run()