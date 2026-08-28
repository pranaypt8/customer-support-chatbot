"""
Support Assistant - AIML-based customer support chatbot
Loads all .aiml files from the aiml/ folder and runs an interactive chat loop.
"""

import os
import glob
import aiml

AIML_DIR = os.path.join(os.path.dirname(__file__), "aiml")
BRAIN_FILE = os.path.join(os.path.dirname(__file__), "bot_brain.brn")


def build_kernel():
    kernel = aiml.Kernel()

    # If a pre-saved "brain" exists, load it (much faster startup).
    if os.path.isfile(BRAIN_FILE):
        kernel.bootstrap(brainFile=BRAIN_FILE)
        return kernel

    # Otherwise, load every .aiml file. fallback.aiml is loaded last since
    # AIML gives priority to more specific patterns, but keeping the
    # catch-all "*" in its own file, loaded last, keeps things organized.
    aiml_files = sorted(glob.glob(os.path.join(AIML_DIR, "*.aiml")))
    aiml_files = [f for f in aiml_files if not f.endswith("fallback.aiml")]
    fallback = os.path.join(AIML_DIR, "fallback.aiml")

    for f in aiml_files:
        kernel.learn(f)
    if os.path.isfile(fallback):
        kernel.learn(fallback)

    kernel.saveBrain(BRAIN_FILE)
    return kernel


def chat():
    kernel = build_kernel()
    print("Support Assistant is ready! Type 'quit' to exit.\n")

    while True:
        try:
            message = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nSupport Assistant: Goodbye!")
            break

        if message.lower() in ("quit", "exit"):
            print("Support Assistant: Goodbye!")
            break

        if not message:
            continue

        response = kernel.respond(message)
        print(f"Support Assistant: {response}\n")


if __name__ == "__main__":
    chat()
