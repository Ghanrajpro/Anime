import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if "hello" in message.content.lower():
        await message.reply("Hello there!")
    await bot.process_commands(message)

bot.run('MTU4ODEyNDE0ODgzMDMwNjM1NQ.GboNlO.9KEdEAeecFJBnYDZStaQ0ifJ3X4-8Vy-jTuyjU')
