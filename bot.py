import logging
from pathlib import Path

import discord
from discord import app_commands
from discord.ext import commands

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
        intents.members = settings.ENABLE_MEMBERS_INTENT
        super().__init__(command_prefix=commands.when_mentioned, intents=intents)

    async def setup_hook(self):
        for cog_name in settings.COGS:
            await self.load_extension(cog_name)
            log.info("Loaded %s", cog_name)

        self.tree.error(self.on_app_command_error)
        await self.sync_commands()

    async def sync_commands(self):
        if settings.TEST_SERVER_ID is not None:
            guild = discord.Object(id=settings.TEST_SERVER_ID)
            self.tree.copy_global_to(guild=guild)
            await self.tree.sync(guild=guild)
        else:
            await self.tree.sync()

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
