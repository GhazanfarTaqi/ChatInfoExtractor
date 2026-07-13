from langchain_mistralai.chat_models import ChatMistralAI
from langchain_core.output_parsers import PydanticOutputParser
from model.infoClass import Information
from model.prompt import prompt
from dotenv import load_dotenv

load_dotenv()



def extract(history):
    parser = PydanticOutputParser(pydantic_object=Information)

    model = ChatMistralAI(
        model="mistral-large-latest",
        temperature = 0.7
    )

    finalPrompt = prompt.invoke({
        "formatInstractions":parser.get_format_instructions(),
        "history": history
    })

    reponses = model.invoke(finalPrompt)

    return reponses.content