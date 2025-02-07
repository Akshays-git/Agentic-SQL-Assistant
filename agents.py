from phi.agent import Agent
from phi.model.groq import Groq
from phi.model.google import Gemini
from phi.tools.sql import SQLTools
from phi.tools.python import PythonTools
from dotenv import load_dotenv
from urllib.parse import quote_plus
from tools import GetDateTime, create_bar_chart
import os

load_dotenv()

username = os.getenv('MYSQL_USER')
password = os.getenv('MYSQL_PASSWORD')
db_url = f"mysql+pymysql://{username}:{quote_plus(password)}@localhost:3306/company"

sql_agent = Agent(
    model=Groq(id="llama-3.3-70b-specdec"),
    # model=Gemini(id="gemini-1.0-pro"),
    description="""You have access to a company database. Answer user queries using SQL.
                    Along with user query, You will also be given the Database Schema and sample rows
                   """,
    instructions=[
        "The database is MySQL. Always check table structure first before querying.",
        """
        You will return the only the value of the SQL query and will make no assumptions about what the answer could be. If required you can look into the table run code to inspect rows of a table.""",
        """Always return your response in this format:
        ```
            {
                "question": "<User Question>",
                "data": <Structured Data>
            }
        ```
        Do NOT include anything outside this JSON format.
        """
    ],
    tools=[SQLTools(db_url=db_url), GetDateTime],
    show_tool_calls=True,
    read_chat_history=True,
    markdown=True,
    debug_mode=True
)

visualisation_agent = Agent(
    model=Groq(id="llama-3.3-70b-specdec"),
    # model=Gemini(id="gemini-1.0-pro"),
    description="""You are a Data Visualization Expert.
                   Your task is to generate bar charts for data analysis.
                   When given a dataset, create a meaningful bar chart to represent the data.
                   Always save the image as 'temp_img.png' and return a success message.""",

    instructions=[
        "When you receive structured data, extract meaningful numerical values for visualization.",
        "Always call the CreateBarChart tool with appropriate labels and data points.",
        "If visualization is not possible, summarize the data in a structured text format.",
        "Never generate Python code, just call the provided function."
    ],

    tools=[create_bar_chart],
    show_tool_calls=True,
    read_chat_history=True,
    markdown=True,
    debug_mode=True
)
