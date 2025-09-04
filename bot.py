import discord
from discord.ext import commands
import pytz
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Set up the bot with only the intents we need
intents = discord.Intents.default()
intents.message_content = True  # Enable message content intent
bot = commands.Bot(command_prefix='!', intents=intents)

# Event when the bot is ready
@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    await bot.change_presence(activity=discord.Game(name="Type !timehelp"))

# Command to show the current time in a specific timezone
@bot.command(name='time')
async def get_time(ctx, timezone_name=None):
    if not timezone_name:
        await ctx.send("Please specify a timezone. Example: `!time EST`")
        return
    
    try:
        # Get the timezone
        tz = pytz.timezone(timezone_name)
        # Get current time in that timezone
        current_time = datetime.now(tz).strftime('%Y-%m-%d %H:%M:%S')
        await ctx.send(f"Current time in {timezone_name}: {current_time}")
    except pytz.UnknownTimeZoneError:
        await ctx.send("Unknown timezone. Use common abbreviations like EST, PST, UTC, etc.")

# Command to convert time between timezones
@bot.command(name='convert')
async def convert_time(ctx, time_str, from_tz, to_tz):
    try:
        # Parse the time and timezones
        time_obj = datetime.strptime(time_str, '%H:%M')
        from_timezone = pytz.timezone(from_tz)
        to_timezone = pytz.timezone(to_tz)
        
        # Localize and convert
        localized_time = from_timezone.localize(time_obj)
        converted_time = localized_time.astimezone(to_timezone)
        
        await ctx.send(f"{time_str} {from_tz} is {converted_time.strftime('%H:%M')} {to_tz}")
    except Exception as e:
        await ctx.send("Error converting time. Format: `!convert 14:30 EST PST`")

# Command to show available timezones
@bot.command(name='timezones')
async def list_timezones(ctx):
    # Show some common timezones
    common_tz = ['UTC', 'EST', 'PST', 'CST', 'MST', 'EDT', 'PDT', 'CDT', 'MDT', 'GMT']
    await ctx.send(f"Common timezones: {', '.join(common_tz)}\nSee all: https://en.wikipedia.org/wiki/List_of_tz_database_time_zones")

# Help command
@bot.command(name='timehelp')
async def help_time(ctx):
    help_text = """
    **Timezone Bot Commands:**
    `!time [timezone]` - Get current time in a timezone
    `!convert [time] [from_tz] [to_tz]` - Convert time between timezones
    `!timezones` - Show common timezone abbreviations
    Example: `!time EST`, `!convert 14:30 EST PST`
    """
    await ctx.send(help_text)

# Run the bot with your token
bot.run(os.getenv('DISCORD_TOKEN'))