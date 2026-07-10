from core.transcriber import Transcriber
# chunks = process_input(source)
# print(chunks)

# print(transcribe_all(chunks=chunks,translate=True))

try:
    transcriber = Transcriber()

    print(transcriber.transcribe_chunk(
        chunk_path=r"D:\AIML Projects\AI Video Assistant using RAG\downloads\L.86 Diameter of Binary Tree\audio_converted_chunk_1.wav",
        translate=True
    ))
except Exception as e:
    print(e)