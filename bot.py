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
