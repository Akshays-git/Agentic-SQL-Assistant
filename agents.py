from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.sql import SQLTools
from phi.tools.python import PythonTools
from dotenv import load_dotenv
from urllib.parse import quote_plus
from tools import GetDateTime
import os

load_dotenv()

username = os.getenv('MYSQL_USER')
password = os.getenv('MYSQL_PASSWORD')
db_url = f"mysql+pymysql://{username}:{quote_plus(password)}@localhost:3306/company"

sql_agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    # model=Gemini(id="gemini-1.0-pro"),
    description="""You have access to a company database. Answer user queries using SQL.
                   You will return the only the value of the SQL query and will make no assumptions about what the answer could be. If required you can look into the table run code to inspect rows of a table etc.
                   If the query results in numerical data or trends, indicate that visualization may be needed.
                   Always return your response in this format:
                   ```
                   {
                       "question": "<User Question>",
                       "data": <Structured Data>,
                       "needs_visualization": <true/false>
                   }
                   ```
                   Do NOT include anything outside this JSON format.""",
    instructions=["The database is MySQL. Always check table structure first before querying."],
    tools=[SQLTools(db_url=db_url), GetDateTime],
    show_tool_calls=True,
    read_chat_history=True,
    markdown=True,
    debug_mode=True
)

visualisation_agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    # model=Gemini(id="gemini-1.0-pro"),
    description="""You are a Python coder specializing in data visualization.
                   You are given a question and a structured data regarding that question,your job is to generate Python code using matplotlib and save the image if visualization is needed and answer the users query. else generate the answer is a nice manner using the data without any visualization
                   if visualisation is required, the name of the python file will be temp.py and name of the image will be temp_img.png""",

    tools=[PythonTools()],
    show_tool_calls=True,
    read_chat_history=True,
    markdown=True,
    debug_mode=True
)
