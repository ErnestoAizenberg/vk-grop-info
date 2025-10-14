import os
import logging

import dotenv
from vkbottle import Bot, API


def handler(_) -> str:
    return "Hello, World!"

def main():
    dotenv.load_dotenv()
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    api = API(
        token=BOT_TOKEN
    )
    bot: Bot = Bot(api=api)
    #bot.labeler.vbml_ignore_case = True
    bot.on.message()(handler)
    bot.run_forever()

if __name__ == "__main__":
    main()