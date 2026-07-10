from faster_whisper import WhisperModel, BatchedInferencePipeline
from config import settings
from utils.logger import get_logger
from utils.exceptions import (
    TranscriptionError,
    TranscriptionModelLoadingError
)
import time

logger = get_logger(__name__) 
performance_logger = get_logger("performance.whisper") #For examining the performance of whisper model


class Transcriber:
    def __init__(self) -> None:
        self._model = None  # Faster-whisper model
        self._pipeline = None  # Batch processing pipeline with whisper model
        self._load_model()  # Loads the model

    # Loads the faster-whisper model
    def _load_model(self):
        logger.info("Loading Transcriber model...")

        start = time.perf_counter()

        try:
            self._model = WhisperModel(
                model_size_or_path=settings.whisper_model,  # Faster-Whisper model size i.e small, tiny, large etc
                device=settings.DEVICE,  # Device where to run i.e. cpu or gpu
                download_root=str(settings.WHISPER_MODEL_DOWNLOAD_PATH),  # Downloaded model path
                use_auth_token=settings.HF_TOKEN.get_secret_value(),  # HF token to download the model from Hugging Face Hub
                cpu_threads=settings.CPU_THREADS  # No. of threads which can be used to run this model
            )

            self._pipeline = BatchedInferencePipeline(self._model)  # Batched inference pipeline

        except Exception as e:
            logger.exception(e)
            raise TranscriptionModelLoadingError(str(e))

        else:
            elapsed = time.perf_counter() - start

            performance_logger.info(
                "Whisper Model loaded successfully | Model=%s | Time=%.2f sec",
                settings.whisper_model,
                elapsed,
            )

            logger.info("Transcriber Loaded Successfully")

    # Transcribes the chunk of provided file path of the audio (.wav) file
    def transcribe_chunk(
        self,
        chunk_path: str,
        translate: bool = False
    ) -> str:

        logger.info(f"Transcribing {chunk_path}")

        start = time.perf_counter()

        try:
            task = "translate" if translate else "transcribe"  # Task either translation or transcription

            segments, info = self._pipeline.transcribe(
                chunk_path,  # Audio chunk path i.e .wav file
                task=task,
                batch_size=settings.TRANSCRIBER_BATCH_SIZE  # Batch size i.e how many chunks can be transcribed in batches at a time
            )

            text = ""

            for segment in segments:
                text += segment.text

        except Exception as e:
            logger.exception(e)
            raise TranscriptionError(str(e))

        else:
            elapsed = time.perf_counter() - start

            performance_logger.info(
                "Chunk=%s | Time=%.2f sec | Characters=%d",
                chunk_path,
                elapsed,
                len(text),
            )

            return text

    # Transcribes all audio chunks of provided path and returns its transcription
    def transcribe_all_chunks(
        self,
        chunks: list[str],
        translate: bool = False
    ) -> str:

        logger.info("Starting full transcription")

        start = time.perf_counter()

        transcript = ""

        try:
            for chunk in chunks:
                transcript += self.transcribe_chunk(
                    chunk_path=chunk,
                    translate=translate
                )

        except Exception as e:
            logger.exception(e)
            raise

        else:
            elapsed = time.perf_counter() - start

            performance_logger.info(
                "Total transcription completed | Chunks=%d | Time=%.2f sec | Characters=%d",
                len(chunks),
                elapsed,
                len(transcript),
            )

            logger.info("Finished transcription")

            return transcript