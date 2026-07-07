import gradio as gr
import random
from ranbotapi import get_llm_response

# Random greeting
welcome_messages = [
    "Hello, I'm RanRan, wassup?",
    "Tell me about your favourite movie!",
    "How was your day today?",
    "Tell me about your favourite food!",
    "Any great ideas you want to explore?"
]

greeting = random.choice(welcome_messages)

# User message 
def respond(user_message, history):
    if not user_message.strip():
        return history, ""

    bot_reply = get_llm_response(user_message)

    history.append({"role": "user",      "content": user_message})
    history.append({"role": "assistant", "content": bot_reply})

    return history, ""

def suggest_and_hide(message, history):
    updated_history, cleared_input = respond(message, history)
    return updated_history, cleared_input, gr.update(visible=False), gr.update(visible=False)

# UI
with gr.Blocks(title="RanRan ChatBot") as demo:

    gr.Markdown("## Lets Chat With RanRan!:")

    chatbot = gr.Chatbot(
        value=[{"role": "assistant", "content": f"RanRan Bot: {greeting}"}],
        height=600,
        show_label=False,
        avatar_images=(None, "assets/idlerrb.gif")
    )

    with gr.Row():
        msg_input = gr.Textbox(
            placeholder="Type your message here...",
            show_label=False,
            scale=8,
            autofocus=True
        )
        send_btn = gr.Button("Send", variant="primary", scale=1)
        mic_btn  = gr.Button("MIC (N/A)", variant="secondary", scale=1)

    with gr.Row():
        suggest1 = gr.Button("I want to find a new hobby!",    variant="primary")
        suggest2 = gr.Button("I want to learn something new!", variant="primary")

    gr.HTML("""
        <div style="display: flex; justify-content: center; width: 100%; margin-top: 10px;">
            <img src="/gradio_api/file=assets/idlerrb.gif" width="180" height="180"/>
        </div>
    """)

    send_btn.click(
        fn=respond,
        inputs=[msg_input, chatbot],
        outputs=[chatbot, msg_input]
    )

    msg_input.submit(
        fn=respond,
        inputs=[msg_input, chatbot],
        outputs=[chatbot, msg_input]
    )

    suggest1.click(
        fn=lambda history: suggest_and_hide("I want to find a new hobby!", history),
        inputs=[chatbot],
        outputs=[chatbot, msg_input, suggest1, suggest2]
    )

    suggest2.click(
        fn=lambda history: suggest_and_hide("I want to learn something new!", history),
        inputs=[chatbot],
        outputs=[chatbot, msg_input, suggest1, suggest2]
    )

if __name__ == "__main__":
    demo.launch(
        allowed_paths=["assets"],
        theme=gr.themes.Soft(primary_hue="red", neutral_hue="slate"),
        css="""
            footer { display: none !important; }

            .gradio-container {
                background-color: #313638 !important;
                max-width: 700px !important;
                margin: auto !important;
                padding: 8px !important;
            }

            h2 {
                background-color: #C1292E;
                color: white !important;
                padding: 8px !important;
                border-radius: 8px;
            }

            .avatar-container {
                width: 45px !important;
                height: 45px !important;
                min-width: 45px !important;
            }

            .avatar-container img {
                width: 45px !important;
                height: 45px !important;
            }

            .message-actions {
                display: none !important;
            }
        """
    )