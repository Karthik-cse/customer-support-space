import asyncio
import sys
import gradio as gr
from openenv_core import BaseEnv, ObservationType, ActionType, RewardType  # your env
from my_env.my_env_v4 import MyEnvV4Env, MyEnvV4Action  # your custom classes
# Fix asyncio cleanup error (Python 3.12 + HF Spaces)
if sys.platform != "win32":
    asyncio.set_event_loop_policy(asyncio.DefaultEventLoopPolicy())


# Example: Create environment instance
env = MyEnvV4Env()

def handle_email_input(email_text):
    # Your processing logic
    action = MyEnvV4Action(classification="high", response=f"Received: {email_text}")
    return action.response

# Gradio interface
demo = gr.Interface(
    fn=handle_email_input,
    inputs=gr.Textbox(lines=2, placeholder="Enter your email here..."),
    outputs=gr.Textbox(label="Response"),
    title="OpenEnv Customer Support",
    description="Enter email text to get automated customer support response."
)

def run_app():
    demo.launch(
        server_name="0.0.0.0",   # Needed for Hugging Face Spaces
        server_port=7860,
        show_error=True,
        ssr_mode=False           # Disable SSR to avoid asyncio warnings
                      # Set True if you want a public link
    )

if __name__ == "__main__":
    run_app()