import discord
from discord import app_commands
from discord.ext import commands


class ClickerView(discord.ui.View):

    def __init__(self):
        super().__init__(timeout=120)
        self.count = 0

    @discord.ui.button(label="Click me!", style=discord.ButtonStyle.primary, emoji="👆")
    async def click_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.count += 1
        await interaction.response.edit_message(
            content=f"Clicked **{self.count}** time(s)!", view=self
        )


class FoodMenu(discord.ui.Select):

    def __init__(self):
        choices = [
            discord.SelectOption(label="Pizza", emoji="🍕"),
            discord.SelectOption(label="Burger", emoji="🍔"),
            discord.SelectOption(label="Sushi", emoji="🍣"),
        ]
        super().__init__(placeholder="Pick your favourite food...", options=choices)

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.send_message(f"Great choice: {self.values[0]}!")


class FoodView(discord.ui.View):

    def __init__(self):
        super().__init__(timeout=120)
        self.add_item(FoodMenu())


class Buttons(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="clicker", description="A button that counts clicks")
    async def clicker(self, interaction: discord.Interaction):
        await interaction.response.send_message("Clicked **0** time(s)!", view=ClickerView())

    @app_commands.command(name="dropdown", description="A dropdown menu example")
    async def dropdown(self, interaction: discord.Interaction):
        await interaction.response.send_message("What's your favourite food?", view=FoodView())


async def setup(bot):
    await bot.add_cog(Buttons(bot))
