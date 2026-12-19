# Your playground. Exercises are in docs/4_EXERCISES.md.

import random

import discord
from discord import app_commands
from discord.ext import commands


class MyStuff(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="mystery", description="My very first command!")
    async def mystery(self, interaction: discord.Interaction):
        answers = ["Yes!", "No.", "Maybe...", "Ask again later."]
        await interaction.response.send_message(random.choice(answers))

    @app_commands.command(name="greet", description="Greets whoever uses it")
    async def greet(self, interaction: discord.Interaction):
        await interaction.response.send_message(f"Hi {interaction.user.display_name}, nice to meet you!")

    # Write your own commands below this line.


async def setup(bot):
    await bot.add_cog(MyStuff(bot))
