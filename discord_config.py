# Discord bot configuration

# Discord channel ID to monitor
DISCORD_CHANNEL_ID = 1431364426149138622

# Discord bot token (loaded from environment variable)
DISCORD_TOKEN = None  # Will be loaded from .env

# Bot status message
BOT_STATUS = "Monitoring Roblox servers"

# Message processing settings
PROCESS_EDIT_MESSAGES = True
PROCESS_DELETED_MESSAGES = False

# Logging settings
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_FILE = "discord_bot.log"

# Message filtering (if needed)
BLACKLISTED_WORDS = []  # Add any words to filter out
WHITELISTED_WORDS = []  # Only process messages containing these words (if list is not empty)
