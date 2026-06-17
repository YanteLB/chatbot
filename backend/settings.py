from pydantic_settings import BaseSettings

class Env(BaseSettings):
    OPENAI_API_KEY:str
    OPENAI_CHAT_MODEL_NAME:str
    OPENAI_TEMPERATURE:float = 0.7
    OPENAI_BASE_URL:str 


env: Env = Env()