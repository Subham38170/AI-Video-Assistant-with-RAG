


class TranscriptionError(Exception):
    """Raised when the transcription fails."""
    pass

class TranscriptionModelLoadingError(Exception):
    """Raised when the whisper model fails to load."""
    pass
