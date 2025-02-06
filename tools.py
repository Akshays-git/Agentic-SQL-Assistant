import random
from datetime import datetime

def GenerateRandom(min: int, max: int) -> str:
    """Use this function to generate a Random Number
    Args:
        min (int): Minimum Value
        max (int): Maximum Value
    Returns:
        int: Random Number
    """
    return f"{random.randint(min, max)}"

def GetDateTime() -> str:
    """Use this function for any Date or Time related tasks by retrieving Current Date and Time
    Args:
        None
    Returns:
        str: Current Date and time
    """
    return f"{datetime.now()}"
