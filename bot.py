import logging
from pathlib import Path

import discord
from discord.ext import commands
from discord import app_commands

import settings

log = logging.getLogger("bot")

def read_token():
    token_file = Path(__file__).parent / "token.txt"
    try:
        token = token_file.read_text().strip()
    except FileNotFoundError:
        raise SystemExit("ERROR: token.txt not found.")

    if token == "" or token.startswith("PASTE"):
        raise SystemExit("ERROR: token.txt has no token in it yet.")
    return token

class MyBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(
            command_prefix=settings.COMMAND_PREFIX,
            intents=intents,
            application_id=settings.APPLICATION_ID,
        )

    async def setup_hook(self):
        # Load cogs
        for cog in settings.COGS:
            await self.load_extension(cog)
            log.info(f"Loaded cog: {cog}")

        # Sync commands with Discord
        await self.tree.sync()
        log.info("Synced commands with Discord.")

   async def on_ready(self):
        log.info("Logged in as %s. The bot is ready!", self.user)

    async def on_app_command_error(self, interaction, error):
        if isinstance(error, app_commands.MissingPermissions):
            message = "You don't have permission to use that command."
        elif isinstance(error, app_commands.BotMissingPermissions):
            message = "I'm missing these permissions: " + ", ".join(error.missing_permissions)
        elif isinstance(error, app_commands.CheckFailure):
            message = "You can't use that command."
        else:
            message = "Something went wrong running that command."
            log.error("A command crashed:", exc_info=error)

        if interaction.response.is_done():
            await interaction.followup.send(message, ephemeral=True)
        else:
            await interaction.response.send_message(message, ephemeral=True)


if __name__ == "__main__":
    bot = MyBot()
    bot.run(read_token())
