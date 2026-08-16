# 🔐 Set your Telegram user ID here. Only this ID can use bot commands.
OWNER_ID = "your_owner_id"  # Replace only if your ID changes

def is_owner(event):
    """
    🔒 Checks if the message sender is the bot owner.
    Usage in any module:
    >>> from permission import is_owner
    >>> if not is_owner(event): return
    """
    return event.sender_id == OWNER_ID
