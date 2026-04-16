import os
print("ENV CHECK:", os.environ)
from app.frontend.ui import create_ui

demo = create_ui()

if __name__ == "__main__":
    demo.launch()