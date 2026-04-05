import gradio as gr
from openenv_core import MyEnvV4Env  # your environment

# Your demo/app code
demo = gr.Interface(
    fn=lambda x: x,
    inputs="text",
    outputs="text",
    title="My OpenEnv Demo"
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        ssr_mode=False,  # disables experimental SSR to avoid warnings
        prevent_thread_lock=True  # optional, cleaner shutdown
    )