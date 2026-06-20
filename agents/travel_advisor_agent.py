from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()
llm = init_chat_model(
    "groq:llama-3.3-70b-versatile"
)

def travel_advisor_agent(state):

    prompt = f"""
    City: {state['city']}
    Temperature: {state['weather']['temperature']}

    Give travel recommendation.

    Max 100 words.
    """

    response = llm.invoke(prompt)

    return {
        "recommendation": response.content
    }