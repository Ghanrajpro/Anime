import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():

    print(f'Logged in as {bot.user}')

bot.run('MTU4ODEyNDE0ODgzMDMwNjM1NQ.GpFGMf.8-ArWYvs1arvi6WkRsW6ZUdBtBUkBjZj9Gwvg8')
