"""Prompt generator that feels like a quick caffeine break brainstorm."""

from datetime import datetime, timedelta
import random

PROMPTS = [
    "Sketch a tiny UI that would fit in the corner of my IDE.",
    "List five tiny automations I could write in the next hour.",
    "Describe a moment from tonight that surprised me and why it stuck.",
    "Imagine a bot that writes friendly reminders for my future self.",
]


def random_prompt() -> str:
    """Return a random idea prompt with a timestamp."""
    prompt = random.choice(PROMPTS)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    return f"[{timestamp}] {prompt}"


def main() -> None:
    """Print a prompt to the terminal."""
    print(random_prompt())


if __name__ == "__main__":
    main()
