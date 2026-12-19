import random

import discord
from discord import app_commands
from discord.ext import commands


class Fun(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="roll", description="Roll some dice")
    @app_commands.describe(sides="Sides on each die", count="How many dice")
    async def roll(self, interaction: discord.Interaction,
                   sides: app_commands.Range[int, 2, 1000] = 6,
                   count: app_commands.Range[int, 1, 20] = 1):
        results = []
        for _ in range(count):
            results.append(random.randint(1, sides))

        total = sum(results)
        text_results = ", ".join(str(n) for n in results)
        await interaction.response.send_message(
            f"🎲 You rolled {count}d{sides}: **{text_results}** (total: {total})"
        )

    @app_commands.command(name="coinflip", description="Flip a coin")
    async def coinflip(self, interaction: discord.Interaction):
        side = random.choice(["Heads", "Tails"])
        await interaction.response.send_message(f"🪙 {side}!")

    @app_commands.command(name="8ball", description="Ask the magic 8-ball a question")
    @app_commands.describe(question="Your yes/no question")
    async def eightball(self, interaction: discord.Interaction, question: str):
        answers = [
            "Yes, definitely.",
            "It is certain.",
            "Probably.",
            "Ask again later.",
            "I can't say right now.",
            "Don't count on it.",
            "Very doubtful.",
            "No.",
        ]
        answer = random.choice(answers)
        await interaction.response.send_message(f"🎱 **{question}**\n{answer}")

    @app_commands.command(name="choose", description="Pick one option for me")
    @app_commands.describe(options="Separate options with commas, e.g. pizza, burger, sushi")
    async def choose(self, interaction: discord.Interaction, options: str):
        cleaned = []
        for piece in options.split(","):
            piece = piece.strip()
            if piece != "":
                cleaned.append(piece)

        if len(cleaned) < 2:
            await interaction.response.send_message(
                "Give me at least two options, separated by commas.", ephemeral=True
            )
            return

        await interaction.response.send_message(f"I choose: **{random.choice(cleaned)}**")


async def setup(bot):
    await bot.add_cog(Fun(bot))
