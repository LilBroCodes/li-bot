import asyncio
import discord
import os
from typing import List

import lib
import config
import dotenv
dotenv.load_dotenv()

asyncio.set_event_loop(asyncio.new_event_loop())
bot = discord.AutoShardedBot()

cfg = config.Config()

logger = lib.utils.setup_logging("Li-Bot", cfg.log_dir)
lib.interactions.events.attach(bot, cfg, logger)

@bot.slash_command(name="robot", description="Toggles robot mode for the user.")
async def toggle_robot(ctx: discord.ApplicationContext):
    logger.info(f"Received robot toggle from {ctx.user.display_name}, executing...")
    robots: List[int] = cfg.read_robots()

    if ctx.user.id in robots:
        robots.remove(ctx.user.id)
        added = False
    else:
        robots.append(ctx.user.id)
        added = True

    cfg.write_robots(robots)

    await ctx.response.send_message(
        lib.interactions.wisdom.translate(
            "You are now a robot." if added else "You are no longer a robot.",
            added
        ),
        ephemeral=True
    )

@bot.event
async def on_ready():
    logger.info(f"Logged in as {bot.user}")

bot.run(os.environ.get("APP_TOKEN"))