import discord
from discord import app_commands
from discord.ext import commands


@app_commands.guild_only()
class Roles(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="giverole", description="Give a role to a member")
    @app_commands.describe(member="Who gets the role", role="Which role")
    @app_commands.default_permissions(manage_roles=True)
    @app_commands.checks.has_permissions(manage_roles=True)
    @app_commands.checks.bot_has_permissions(manage_roles=True)
    async def giverole(self, interaction: discord.Interaction,
                       member: discord.Member, role: discord.Role):
        if role >= interaction.guild.me.top_role:
            await interaction.response.send_message(
                "That role is higher than mine. Drag my role above it in Server Settings > Roles.",
                ephemeral=True)
            return

        if role >= interaction.user.top_role and interaction.user != interaction.guild.owner:
            await interaction.response.send_message(
                "You can't give a role higher than your own.", ephemeral=True)
            return

        await member.add_roles(role, reason=f"Given by {interaction.user}")
        await interaction.response.send_message(f"✅ Gave {role.mention} to {member.mention}.",
                                                allowed_mentions=discord.AllowedMentions.none())

    @app_commands.command(name="removerole", description="Remove a role from a member")
    @app_commands.describe(member="Who loses the role", role="Which role")
    @app_commands.default_permissions(manage_roles=True)
    @app_commands.checks.has_permissions(manage_roles=True)
    @app_commands.checks.bot_has_permissions(manage_roles=True)
    async def removerole(self, interaction: discord.Interaction,
                         member: discord.Member, role: discord.Role):
        if role >= interaction.guild.me.top_role:
            await interaction.response.send_message(
                "That role is higher than mine. Drag my role above it in Server Settings > Roles.",
                ephemeral=True)
            return

        if role >= interaction.user.top_role and interaction.user != interaction.guild.owner:
            await interaction.response.send_message(
                "You can't remove a role higher than your own.", ephemeral=True)
            return

        await member.remove_roles(role, reason=f"Removed by {interaction.user}")
        await interaction.response.send_message(f"✅ Removed {role.mention} from {member.mention}.",
                                                allowed_mentions=discord.AllowedMentions.none())


async def setup(bot):
    await bot.add_cog(Roles(bot))
