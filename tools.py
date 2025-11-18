from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_classic.tools import Tool
from datetime import datetime

def save_to_txt(data: str, filename: str = "research_output.txt"):
    """
    Saves research data to a text file with a timestamp
    """

    timestamp = datetime.now().strftime("%Y-%m-%d %H-%M-%S")
    formatted_text = (
        f"--- Research Output ---\n"
        f"Timestamp: {timestamp}\n\n"
        f"{data}\n\n"
    )

    # Ensure consistent alignment and spacing
    formatted_text = formatted_text.replace(",", ",\n    ")
    formatted_text = formatted_text.replace("[", "[\n    ")
    formatted_text = formatted_text.replace("]", "\n]")

    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)

    return f"Data saved to {filename} at {timestamp}"


save_tool = Tool(
    name= "SaveToTextFile",
    func=  save_to_txt,
    description= "Saves the provided research data to a text file with a timestamp. Input is a string containing the data to be saved."
)

search = DuckDuckGoSearchRun()
search_tool = Tool(
    name = "search",
    func = search.run,
    description = "Useful for when you need to look up current information on the web to answer questions or find relevant sources."
)

api_wrapper = WikipediaAPIWrapper(top_k_results= 1, doc_content_chars_max= 100)
wiki_tool = WikipediaQueryRun(api_wrapper= api_wrapper)




