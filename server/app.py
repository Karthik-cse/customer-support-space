# server/app.py
from my_env.my_env_v4 import MyEnvV4Env, MyEnvV4Action  # your environment classes
import gradio as gr

# Initialize your environment
env = MyEnvV4Env()

# Example function to interact with the environment
def handle_email(email_text):
    """
    Simulate the environment's response for a given email text.
    Returns classification and response.
    """
    action = env.step(email_text)  # assume step() method exists
    classification = action.classification
    response = action.response
    return classification, response

# Create Gradio interface
with gr.Blocks() as demo:
    gr.Markdown("## OpenEnv Customer Support Environment")
    email_input = gr.Textbox(label="Enter customer email text")
    classification_output = gr.Textbox(label="Classification")
    response_output = gr.Textbox(label="Suggested Response")
    submit_btn = gr.Button("Submit")

    submit_btn.click(
        fn=handle_email,
        inputs=email_input,
        outputs=[classification_output, response_output]
    )

# Wrap the launch in a function
def run_app():
    demo.launch(server_name="0.0.0.0", server_port=7860)

# Required for Hugging Face Spaces
if __name__ == "__main__":
    run_app()