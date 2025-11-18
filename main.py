from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI 
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from tools import search_tool, wiki_tool, save_tool

load_dotenv() # Load environment variables from .env file

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]


llm = ChatOpenAI(model_name='gpt-4o-mini')
parser = PydanticOutputParser(pydantic_object=ResearchResponse)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a research assistant that will help generate a research paper.
            Answer the user query and use neccessary tools. 
            Wrap the output in this format and provide no other text\n{format_instructions}
            """,

        ),
        ("placeholder","{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions= parser.get_format_instructions())

tools = [search_tool, wiki_tool, save_tool]

agent = create_tool_calling_agent(
    llm= llm,
    prompt= prompt,
    tools= tools
)


agent_executor = AgentExecutor(agent= agent, tools= tools, verbose= True)
query = input("What can i help you research? ")
raw_response = agent_executor.invoke({"query": query})

try:   
    output_str = raw_response.get("output", "")    
    structured_response = parser.parse(output_str)
    print(structured_response)
    save_tool.run(str(structured_response))
    
except Exception as e:
    print("Failed to parse response:", e)
    print("Raw response:", raw_response)















