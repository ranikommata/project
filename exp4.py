import gradio as gr 


def greeting(name):
    return f"Hello {name}"
gr.Interface(fn=greeting,inputs="text",outputs="text").launch()
