import discord
from discord.ext import commands
# This brings in the tools
from dotenv import load_dotenv
from src.monitor import check_all
import os

# This actually reads the .env file
load_dotenv()

# This fetches a specific value
token = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Bot connected as {bot.user}")

@bot.command(name="status")
async def status(ctx):
    # 1. send a "checking..." message so user knows bot is working
    await ctx.send("Checking services...")
    # 2. call check_all() and store results
    results = await check_all()
    # 3. loop through results and send a message for each one
    for result in results:
        emoji = "✅" if result["is_online"] else "❌"
        message = f"{emoji} **{result['name']}** — {result['status']}\n🔗 {result['url']}"
        await ctx.send(message)
    
bot.run(token)