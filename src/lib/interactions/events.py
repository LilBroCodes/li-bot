from logging import Logger

import discord.ext.commands
from . import wisdom, eightball


def attach(bot: discord.ext.commands.Bot, config, logger: Logger):

    @bot.event
    async def on_message(message):
        if message.author.bot:
            return

        if bot.user in message.mentions:
            logger.info(f"Bot mentioned by {message.author.display_name}, spreading wisdom...")
            await wisdom.spread(message.channel, eightball.shake(message.clean_content, logger).weight, message.author.id in config.read_robots())
