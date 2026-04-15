import os
import warnings

from app.frontend.ui import create_ui

os.environ["ANONYMIZED_TELEMETRY"] = "False"
warnings.filterwarnings('ignore')


if __name__ == "__main__":
    app = create_ui()
    app.launch(share=True)