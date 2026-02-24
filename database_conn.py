# from langchain_community.utilities import SQLDatabase
# from langchain_groq import ChatGroq
# from dotenv import load_dotenv
# from langchain_community.agent_toolkits import SQLDatabaseToolkit
# from langchain.agents import create_agent
# from langchain.agents import AgentExecutor
# from langchain import hub

# load_dotenv()

# db = SQLDatabase.from_uri("sqlite:///bank.db")

# print(db.get_usable_table_names())

# llm = ChatGroq(
#     model="llama-3.3-70B-versatile",
#     temperature=0
# )


# toolkit = SQLDatabaseToolkit(
#     db=db,
#     llm=llm
# )



# prompt = hub.pull("langchain-ai/sql-agent-system-prompt")

# agent = create_agent(
#     llm=llm,
#     tools=toolkit.get_tools(),
#     prompt=prompt
# )

# agent_executor = AgentExecutor(
#     agent=agent,
#     tools=toolkit.get_tools(),
#     verbose=True
# )

# agent_executor.invoke({
#     "input": "List top 5 customers with highest balance"
# })


from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent # Use the dedicated SQL agent creator
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

# 1. Setup Database
db = SQLDatabase.from_uri("sqlite:///bank.db")

# 2. Initialize LLM
llm = ChatGroq(
    model="llama-3.3-70B-versatile",
    temperature=0
)

# 3. Create SQL Agent
# This helper automatically pulls the tools and system prompts for you
agent_executor = create_sql_agent(
    llm=llm,
    db=db,
    agent_type="tool-calling", # Modern approach for Llama-3-70B
    verbose=True
)

# 4. Execute
agent_executor.invoke({
    "input": "Show me the names of all customer who adress is Biratnagar"
})