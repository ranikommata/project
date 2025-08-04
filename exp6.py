import gradio as gr 
from gtts import gTTS 


def text_to_speech(text):
    tts=gTTS(text)
    filepath="output.mp3"
    tts.save(filepath)
    return filepath
demo=gr.Interface(fn=text_to_speech,inputs="text",outputs="audio",title="text to speech")
demo.launch()


filter1=df[df['usage_']>0.12]
print(filter1)

df.fillna(0)