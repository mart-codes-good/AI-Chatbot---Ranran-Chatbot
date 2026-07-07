import threading
import time
import webview
import sys
import os

if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

os.chdir(BASE_DIR)

from ranbot_gradio import demo

def start_gradio():
    demo.launch(
        server_port=7860,
        prevent_thread_lock=True,  # ← lets Gradio run without blocking
        inbrowser=False,           # ← we handle the window ourselves now
        allowed_paths=["assets"],
        quiet=True                 # ← suppresses Gradio's console output
    )

if __name__ == "__main__":
    t = threading.Thread(target=start_gradio, daemon=True)
    t.start()

    time.sleep(2)

    # Open native desktop window
    window = webview.create_window(
        title="RanRan ChatBot",
        url="http://127.0.0.1:7860",
        width=720,
        height=820,
        resizable=True,
        text_select=False,
    )

    webview.start()