import discord
from discord import app_commands
from discord.ext import commands


async def is_bot_owner(interaction: discord.Interaction):
    return await interaction.client.is_owner(interaction.user)


class Admin(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="reload", description="Reload the bot's code (owner only)")
    @app_commands.check(is_bot_owner)
    @app_commands.default_permissions(administrator=True)
    async def reload(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)

        for extension in list(self.bot.extensions):
            await self.bot.reload_extension(extension)

        await self.bot.sync_commands()
        await interaction.followup.send("♻️ Reloaded everything!", ephemeral=True)


async def setup(bot):
    await bot.add_cog(Admin(bot))
