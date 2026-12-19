import discord
from discord import app_commands
from discord.ext import commands


class General(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="ping", description="Check that the bot is alive")
    async def ping(self, interaction: discord.Interaction):
        latency_ms = round(self.bot.latency * 1000)
        await interaction.response.send_message(f"Pong! {latency_ms}ms")

    @app_commands.command(name="hello", description="Say hello to someone")
    @app_commands.describe(member="Who do you want to greet?")
    async def hello(self, interaction: discord.Interaction, member: discord.Member):
        await interaction.response.send_message(f"Hello {member.mention}! 👋")

    @app_commands.command(name="say", description="Make the bot say something")
    @app_commands.describe(text="What should I say?")
    async def say(self, interaction: discord.Interaction, text: str):
        # Stops people sneaking @everyone into the text.
        await interaction.response.send_message(
            text, allowed_mentions=discord.AllowedMentions.none()
        )


async def setup(bot):
    await bot.add_cog(General(bot))
