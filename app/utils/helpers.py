import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


DEFAULT_MODEL = os.getenv("GROQ_MODEL", "qwen/qwen3.8-27b")

ALLOWED_MODELS = {
    "openai/gpt-oss-120b",
   "openai/gpt-oss-20b",
}


def normalize_model_name(model_name:str | None)-> str:
    """
    Validate selected model.
    If model is missing or not allowed, fallback to DEFAULT_MODEL"""

    if not model_name:
        return DEFAULT_MODEL

    model_name = model_name.strip()

    if model_name not in ALLOWED_MODELS:
        return DEFAULT_MODEL

    return model_name


def build_model(model_name:str | None = None):

    selected_model = normalize_model_name(model_name)

    llm = ChatGroq(
        model = selected_model,
        temperature= 0,
    )

    return llm 


if __name__ == "__main__":
    result = build_model().invoke("hi")
    print(result)