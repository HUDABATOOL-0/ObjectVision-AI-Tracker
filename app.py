"""
app.py — ObjectVision (entry point)
Run:  python app.py
Opens: http://127.0.0.1:7860
"""

from dashboard import build_ui
from styles import CSS

if __name__ == "__main__":
    print("\n" + "=" * 48)
    print("  ObjectVision — AI Object Detection")
    print("  http://127.0.0.1:7860")
    print("=" * 48 + "\n")

    app = build_ui()
    app.launch(
        server_name = "127.0.0.1",
        server_port = 7860,
        share       = False,
        inbrowser   = True,
        css         = CSS,          # Gradio 6: css goes here
    )