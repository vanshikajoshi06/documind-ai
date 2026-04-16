import gradio as gr
from app.rag.pipeline import run_qa


def create_ui():

    custom_css = """
    body {
        background: linear-gradient(135deg, #0f172a, #020617);
    }

    .gradio-container {
        font-family: 'Segoe UI', sans-serif;
    }

    /* 🔥 Header */
    .title {
        text-align: center;
        font-size: 32px;
        font-weight: 800;
        background: linear-gradient(90deg, #22d3ee, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: #94a3b8;
        margin-bottom: 20px;
    }

    /* 📦 Upload */
    .gr-file {
        padding: 15px !important;
        border-radius: 12px !important;
        border: 1.5px dashed #22d3ee !important;
        background: #020617 !important;
        transition: 0.2s;
    }

    .gr-file:hover {
        border-color: #a78bfa !important;
    }

    /* 🧾 Inputs */
    textarea {
        border-radius: 10px !important;
        background-color: #020617 !important;
        border: 1px solid #1e293b !important;
        color: white !important;
    }

    textarea:focus {
        border: 1px solid #22d3ee !important;
        box-shadow: 0 0 6px #22d3ee;
    }

    /* 🔘 Buttons */
    button {
        border-radius: 10px !important;
        font-weight: 600 !important;
        transition: 0.2s;
    }

    button.primary {
        background: linear-gradient(90deg, #22d3ee, #a78bfa) !important;
        color: black !important;
    }

    button:hover {
        transform: scale(1.02);
    }

    /* 📄 Answer */
    textarea[readonly] {
        background-color: #020617 !important;
        border: 1px solid #1e293b !important;
    }

    /* ✨ Suggested buttons */
    .suggest-btn button {
        background: #020617 !important;
        border: 1px solid #334155 !important;
        color: #e2e8f0 !important;
        font-size: 12px !important;
        padding: 6px 10px !important;
    }

    .suggest-btn button:hover {
        background: #1e293b !important;
    }
    """

    with gr.Blocks(css=custom_css) as demo:

        # 🔥 Header
        gr.Markdown('<div class="title">✨ DocuMind AI</div>')
        gr.Markdown('<div class="subtitle">Chat with PDFs & Images effortlessly</div>')

        with gr.Row():

            # LEFT
            with gr.Column(scale=1):
                files = gr.File(
                    label="Upload Files",
                    file_types=['.pdf', '.png', '.jpg', '.jpeg'],
                    file_count="multiple",
                    type="filepath",
                    elem_classes="gr-file"
                )

                query = gr.Textbox(
                    label="Ask your question",
                    lines=2,
                    placeholder="Type your question..."
                )

                # ✅ Suggested Question Buttons (ADDED ONLY THIS)
                with gr.Row(elem_classes="suggest-btn"):
                    btn1 = gr.Button("📄 Summarize")
                    btn2 = gr.Button("🔑 Key Points")
                    btn3 = gr.Button("🧠 Explain")

                with gr.Row():
                    clear = gr.Button("Clear")
                    submit = gr.Button("Submit", variant="primary")

            # RIGHT
            with gr.Column(scale=1):
                answer = gr.Textbox(
                    label="Answer",
                    lines=14,
                    max_lines=30,
                    interactive=False,
                    show_copy_button=True
                )

                flag = gr.Button("Flag")

        # ✅ Button actions (safe, no backend change)
        btn1.click(lambda: "Summarize the document", outputs=query)
        btn2.click(lambda: "Give key points from the document", outputs=query)
        btn3.click(lambda: "Explain this document in simple terms", outputs=query)

        # 🔗 Logic (unchanged)
        submit.click(fn=run_qa, inputs=[files, query], outputs=answer)
        clear.click(lambda: ("", ""), None, [query, answer])

    return demo