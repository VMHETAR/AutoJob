from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    llm_provider:str = "gemini"

    gemini_api_key:str = ""
    gemini_model:str = "gemini-2.5-flash"

    jina_api_key:str = ""
    tavily_api_key:str = ""

    google_service_account_file:str = (
        "credentials/service_account.json"
    )
    google_sheet_id:str = ""
