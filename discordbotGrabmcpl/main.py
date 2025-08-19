import discord
from discord.ext import commands

import logging
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_member_join():
    await bot.get_channel(1270748301448183891).send("Witaj na serwerze {member.mention}!")
    await bot.get_channel(1270748301448183891).send("mam nadzieję, że będziesz się dobrze bawić!")

bot.run(token)