
from flask import Flask
import gradio as gr

app = Flask(__name__)

def scrape_facebook_ads(url):
    return f"Procesando: {url}"

iface = gr.Interface(fn=scrape_facebook_ads, inputs="text", outputs="text", title="ScraperGPT Pro++")
app = gr.mount_gradio_app(app, iface, path="/")
