import os
from dotenv import load_dotenv
import discord
from discord.ext import commands
from datetime import datetime
import random

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}!")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong! 🏓")

@bot.command()
async def time(ctx):
    now = datetime.now().strftime("%H:%M:%S")
    await ctx.send(f"🕒 Current time is: {now}")

@bot.command()
async def date(ctx):
    today = datetime.now().strftime("%Y-%m-%d")
    await ctx.send(f"📅 Today's date is: {today}")

@bot.command()
async def roll(ctx):
    num = random.randint(1, 100)
    await ctx.send(f"🎲 You rolled: {num}")

@bot.command()
async def helpme(ctx):
    commands = """
🧠 **Available Commands**
`!hello` - Greet the bot  
`!ping` - Check if the bot is online  
`!time` - Get current time  
`!date` - Get today's date  
`!roll` - Roll a random number  
`!helpme` - Show this message
    """
    await ctx.send(commands)

@bot.command()
async def drive_off(ctx):
    await ctx.send(f"I don't like you {ctx.author.mention}")

@bot.command()
async def pinguser(ctx, member: discord.Member):
    await ctx.send(f"{ctx.author.mention} wants your attention, {member.mention}! 👀")


bot.run(TOKEN)
