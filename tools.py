import random
from datetime import datetime
import matplotlib.pyplot as plt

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

def create_bar_chart(title: str, x_label: str, y_label: str, x_data: list, y_data: list) -> str:
    """Generate a bar chart and save it as an image.

    Args:
        title (str): The title of the bar chart.
        x_label (str): The label for the X-axis.
        y_label (str): The label for the Y-axis.
        x_data (list): The data for the X-axis (categories).
        y_data (list): The data for the Y-axis (values).

    Returns:
        str: The path to the saved image file.
    """
    plt.figure(figsize=(8, 5))
    plt.bar(x_data, y_data, color='skyblue')
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.title(title)
    plt.xticks(rotation=45)
    plt.tight_layout()

    image_path = "temp_img.png"
    plt.savefig(image_path)
    plt.close()

    return image_path
