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
        log.info(f"Logged in as {self.user} (ID: {self.user.id})")
        log.info("------")

        async def on_ready(self):
            log.info(f"Logged in as {self.user} (ID: {self.user.id})")
            log.info("------")

            async def on_app_command_error(self, interaction: discord.Interaction, error: app_commands.AppCommandError):
                log.error(f"Error in command '{interaction.command}': {error}")
                await interaction.response.send_message(f"An error occurred: {error}", ephemeral=True)

                