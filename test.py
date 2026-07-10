from core.transcriber import Transcriber
from utils.audio_processor import process_input
from core.transcriber import Transcriber
from core.summarizer import summarize, generate_title
from core.extractor import extract_action_items, extract_key_decisions, extract_questions

# chunks = process_input(source)
# print(chunks)

# print(transcribe_all(chunks=chunks,translate=True))
source = 'https://youtu.be/aPyDPImR5UM?si=u11yNX9r2y_okIBz'

chunks = process_input(source)

transcript = Transcriber().transcribe_all_chunks(chunks=chunks,translate=True)

title =  generate_title(transcript)

summary = summarize(transcript=transcript)


print('Title : \n',title)
print('Summary : \n',summary)



