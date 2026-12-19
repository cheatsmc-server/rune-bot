import datetime

import discord
from discord import app_commands
from discord.ext import commands

import settings


def check_target(interaction, target):
    # saying "you can't do that to yourself" is a bit of a lie, but it's better than the bot crashing.
    if target == interaction.user:
        return "You can't do that to yourself."
    if target == interaction.guild.me:
        return "I'm not going to do that to myself."
    if target == interaction.guild.owner:
        return "You can't do that to the server owner."
    if target.top_role >= interaction.user.top_role and interaction.user != interaction.guild.owner:
        return "That person's top role is equal to or higher than yours."
    if target.top_role >= interaction.guild.me.top_role:
        return "That person's top role is higher than mine. Drag my role up in Server Settings > Roles."
    return None


@app_commands.guild_only()
class Moderation(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    async def send_log(self, guild, text):
        if settings.LOG_CHANNEL_ID is None:
            return
        channel = guild.get_channel(settings.LOG_CHANNEL_ID)
        if channel is not None:
            await channel.send(text)

    @app_commands.command(name="kick", description="Kick a member from the server")
    @app_commands.describe(member="Who to kick", reason="Why?")
    @app_commands.default_permissions(kick_members=True)
    @app_commands.checks.has_permissions(kick_members=True)
    @app_commands.checks.bot_has_permissions(kick_members=True)
    async def kick(self, interaction: discord.Interaction,
                   member: discord.Member, reason: str = "No reason given"):
        problem = check_target(interaction, member)
        if problem is not None:
            await interaction.response.send_message(problem, ephemeral=True)
            return

        await member.kick(reason=f"{reason} (by {interaction.user})")
        await interaction.response.send_message(f"👢 Kicked **{member}**. Reason: {reason}")
        await self.send_log(interaction.guild,
                            f"👢 **Kick** | {member} by {interaction.user}. Reason: {reason}")

    @app_commands.command(name="ban", description="Ban a member from the server")
    @app_commands.describe(member="Who to ban", reason="Why?")
    @app_commands.default_permissions(ban_members=True)
    @app_commands.checks.has_permissions(ban_members=True)
    @app_commands.checks.bot_has_permissions(ban_members=True)
    async def ban(self, interaction: discord.Interaction,
                  member: discord.Member, reason: str = "No reason given"):
        problem = check_target(interaction, member)
        if problem is not None:
            await interaction.response.send_message(problem, ephemeral=True)
            return

        await member.ban(reason=f"{reason} (by {interaction.user})")
        await interaction.response.send_message(f"🔨 Banned **{member}**. Reason: {reason}")
        await self.send_log(interaction.guild,
                            f"🔨 **Ban** | {member} by {interaction.user}. Reason: {reason}")

    @app_commands.command(name="unban", description="Unban a user by their ID number")
    @app_commands.describe(user_id="Their ID (Developer Mode on, right-click them > Copy User ID)")
    @app_commands.default_permissions(ban_members=True)
    @app_commands.checks.has_permissions(ban_members=True)
    @app_commands.checks.bot_has_permissions(ban_members=True)
    async def unban(self, interaction: discord.Interaction, user_id: str):
        if not user_id.isdigit():
            await interaction.response.send_message(
                "That doesn't look like an ID. It should be a long number.", ephemeral=True)
            return

        try:
            await interaction.guild.unban(discord.Object(id=int(user_id)),
                                          reason=f"Unbanned by {interaction.user}")
        except discord.NotFound:
            await interaction.response.send_message("That person isn't banned.", ephemeral=True)
            return

        await interaction.response.send_message(f"✅ Unbanned user `{user_id}`.")
        await self.send_log(interaction.guild,
                            f"✅ **Unban** | `{user_id}` by {interaction.user}.")

    @app_commands.command(name="timeout", description="Stop a member from chatting for a while")
    @app_commands.describe(member="Who", minutes="How many minutes (max 40320)", reason="Why?")
    @app_commands.default_permissions(moderate_members=True)
    @app_commands.checks.has_permissions(moderate_members=True)
    @app_commands.checks.bot_has_permissions(moderate_members=True)
    async def timeout(self, interaction: discord.Interaction, member: discord.Member,
                      minutes: app_commands.Range[int, 1, 40320], reason: str = "No reason given"):
        problem = check_target(interaction, member)
        if problem is not None:
            await interaction.response.send_message(problem, ephemeral=True)
            return

        length = datetime.timedelta(minutes=minutes)
        await member.timeout(length, reason=f"{reason} (by {interaction.user})")
        await interaction.response.send_message(
            f"🔇 Timed out **{member}** for {minutes} minute(s). Reason: {reason}")
        await self.send_log(interaction.guild,
                            f"🔇 **Timeout** | {member}, {minutes} min, by {interaction.user}. Reason: {reason}")

    @app_commands.command(name="untimeout", description="Remove a member's timeout")
    @app_commands.describe(member="Who")
    @app_commands.default_permissions(moderate_members=True)
    @app_commands.checks.has_permissions(moderate_members=True)
    @app_commands.checks.bot_has_permissions(moderate_members=True)
    async def untimeout(self, interaction: discord.Interaction, member: discord.Member):
        await member.timeout(None, reason=f"Timeout removed by {interaction.user}")
        await interaction.response.send_message(f"🔊 Removed the timeout from **{member}**.")
        await self.send_log(interaction.guild,
                            f"🔊 **Untimeout** | {member} by {interaction.user}.")

    @app_commands.command(name="purge", description="Delete recent messages in this channel")
    @app_commands.describe(amount="How many messages (1-100)")
    @app_commands.default_permissions(manage_messages=True)
    @app_commands.checks.has_permissions(manage_messages=True)
    @app_commands.checks.bot_has_permissions(manage_messages=True)
    async def purge(self, interaction: discord.Interaction, amount: app_commands.Range[int, 1, 100]):
        await interaction.response.defer(ephemeral=True)
        deleted = await interaction.channel.purge(limit=amount)
        await interaction.followup.send(f"🧹 Deleted {len(deleted)} message(s).", ephemeral=True)
        await self.send_log(interaction.guild,
                            f"🧹 **Purge** | {len(deleted)} messages in {interaction.channel.mention} by {interaction.user}.")


async def setup(bot):
    await bot.add_cog(Moderation(bot))
