import discord
from discord.ext import commands


class Events(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    # Only works when ENABLE_MEMBERS_INTENT is True in settings.py.
    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):
        channel = member.guild.system_channel
        if channel is not None:
            await channel.send(f"Welcome to the server, {member.mention}! 🎉")


async def setup(bot):
    await bot.add_cog(Events(bot))
