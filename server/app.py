# server/app.py
# server/app.py

def run_app():
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        ssr_mode=False,   # Disable experimental SSR to avoid asyncio warnings
        share=False       # Optional: if you want a public Hugging Face link, set True
    )

if __name__ == "__main__":
    run_app()