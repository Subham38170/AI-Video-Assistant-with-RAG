from typing import LiteralString

import yt_dlp
from pydub import AudioSegment
import os
from pathlib import Path


# Project root (parent of utils)
ROOT_DIR = Path(__file__).resolve().parent.parent

DOWNLOAD_DIR = ROOT_DIR / "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def download_youtube_audio(url: str)-> str:
    output_path = os.path.join(DOWNLOAD_DIR, "%(title)s", "audio.%(ext)s")

    #Refer : https://dev.to/_ken0x/downloading-and-converting-youtube-videos-to-mp3-using-yt-dlp-in-python-20c5
    ydl_opts = {
        'format' : 'bestaudio/best',
        'outtmpl': output_path,  # Save path and file name
        'postprocessors': [{  # Post-process to convert to MP3
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',  # Convert to mp3
            'preferredquality': '192',  # '0' means best quality, auto-determined by source
        }],

        'quiet': True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url=url,download=True)
        filename = os.path.splitext(ydl.prepare_filename(info))[0]+'.mp3'

    return filename

#print(download_youtube_audio('https://youtu.be/Ty8gcCKuwNI?si=8dvorBWIA1Nmtsrc'))

def convert_to_wav(input_path: str) -> str:
    """Convert any audio/video file to WAV format using pydub"""

    output_path = os.path.splitext(input_path)[0] + "_converted.wav"

    audio = AudioSegment.from_file(input_path)
    audio = audio.set_channels(1).set_frame_rate(16000) #16khz
    audio.export(output_path,format = 'wav')
    return output_path





#print(convert_to_wav(r'D:\AIML Projects\AI Video Assistant using RAG\downloads\What is RAG ？ ｜ Completely Explained in 15 Minutes\audio.mp3'))

def chunk_audio(wav_path: str,chunk_minutes: int=10) -> list:
    audio = AudioSegment.from_wav(wav_path)
    chunk_ms = chunk_minutes * 60 * 1000 #Converted into milli seconds

    chunks = []
    wav_path = Path(wav_path)

    for i, start in enumerate(range(0,len(audio),chunk_ms)):
        chunk = audio[start: start+chunk_ms]
        chunk_path = wav_path.parent / f"{wav_path.stem}_chunk_{i}.wav"

        chunk.export(chunk_path,format='wav')

        chunks.append(chunk_path)

    return chunks
    

#print(chunk_audio(r'D:\AIML Projects\AI Video Assistant using RAG\downloads\What is RAG ？ ｜ Completely Explained in 15 Minutes\audio_converted.wav'))


def process_input(source: str) -> list:
    if source.startswith('http:/') or source.startswith('https://'):
        print('Detecetted Youtube URL, Downloading audio.')
        mp3_path = download_youtube_audio(source)
        print(mp3_path)
        wav_path = convert_to_wav(mp3_path)
        

    else:
        print('Detected local file. converting to WAV...')
        wav_path = convert_to_wav(source)

    print(f'Wave path : {wav_path}')
    print('Chunking audio...')
    chunks = chunk_audio(wav_path)

    print(f'Audio ready - {len(chunks)}  chunks(s) created')

    return chunks


#print(process_input('https://youtu.be/aPyDPImR5UM?si=u11yNX9r2y_okIBz'))


