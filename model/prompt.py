from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate([
    ('system', 
    """
    You are an expert Information Extraction AI.

Your task is to analyze a conversation between one or more people and extract the important information into a structured JSON object.
    {formatInstractions}
    """),
    ('human',"{history}")
])