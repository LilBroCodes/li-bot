import random
from logging import Logger
from datetime import datetime as dt

import discord.ext.commands
from . import wisdom, eightball


def attach(bot: discord.ext.commands.Bot, config, logger: Logger):
    @bot.event
    async def on_message(message):
        if message.author.bot:
            return

        if random.randint(0, config.reply_every()) == config.reply_every():
            if await sleep(message, config, logger): return
            logger.info("Giving unsolicited advice...")
            await wisdom.spread(message, eightball.shake(message.clean_content, logger), message.author.id in config.read_robots(), True)

        if bot.user in message.mentions:
            if await sleep(message, config, logger): return
            logger.info(f"Bot mentioned by {message.author.display_name}, spreading wisdom...")
            await wisdom.spread(message, eightball.shake(message.clean_content, logger), message.author.id in config.read_robots())
            return


async def sleep(message, config, logger: Logger):
    if dt.now().month == config.libe_month() and dt.now().day == config.libe_day():
        logger.info("Zzzzzzzzz...")
        await message.reply(wisdom.translate("<Li-Bot is asleep for now...>", message.author.id in config.read_robots()))
        return True

    return False