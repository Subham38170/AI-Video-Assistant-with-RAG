from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr 
#Secret data is mainly used for wrapping sensitive data such as api keys etc . WHile printing it will print like "*****"
from pathlib import Path

class Settings(BaseSettings):

    whisper_model: str = "small"
    HF_TOKEN: SecretStr | None = None
    MISTRAL_API_KEY : SecretStr | None = None
    
    CPU_THREADS : int = 6
    WHISPER_MODEL_DOWNLOAD_PATH: Path = Path(r"D:\.cache\hugging_face")
    DEVICE: str = 'cpu'
    TRANSCRIBER_BATCH_SIZE: int = 8
    
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding="utf-8" ,
        extra='ignore'
    )

settings = Settings()
