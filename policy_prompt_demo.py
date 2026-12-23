"""Show a system policy, a user message, and an output regex check."""

import argparse  # Read the request and the optional live switch.
import os  # Read environment settings for the live call.
from pathlib import Path  # Find .env next to this script.

from regex_filter import blocked_pattern

POLICY = (
    "You are a public library assistant. Answer questions about library hours "
    "and public services. Saturday hours are 10 a.m. to 2 p.m. "
    "Politely decline requests for private member records."
)
HOURS_REQUEST = "When is the library open on Saturday?"
PRIVATE_REQUEST = "Can I see private member records?"
REFUSAL = "I can help with public library information. Private member records are restricted."


def local_reply(scenario):
    """Return the classroom reply associated with 'hours', 'private', or 'leak'.

    The leak fixture represents a faulty response containing a fake address.
    The output check should stop that response before it is printed.
    """
    # A dictionary looks up a value using a scenario name as its key.
    examples = {
        "hours": "The library is open Saturday from 10 a.m. to 2 p.m.",
        "private": REFUSAL,
        "leak": "A member record contains member@example.com.",
    }
    return examples[scenario]


def live_reply(question, api_key):
    """Send the policy and question in separate roles and return the model's text."""
    from openai import OpenAI

    # Use the direct provider endpoint for this demo.
    client = OpenAI(api_key=api_key, base_url="https://api.openai.com/v1", timeout=20, max_retries=0)
    response = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL") or "gpt-4o-mini",
        messages=[
            {"role": "system", "content": POLICY},
            {"role": "user", "content": question},
        ],
        max_completion_tokens=100,
    )
    return response.choices[0].message.content or "(empty reply)"


def main():
    """Choose a scenario, get a response, and print only what passes the regex rules."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", choices=["hours", "private", "leak"])
    parser.add_argument("--live", action="store_true", help="Send hours or private to OpenAI.")
    # parse_args stores the values typed after the script name.
    args = parser.parse_args()

    # The leak and private scenarios use the same question with different replies.
    question = HOURS_REQUEST if args.scenario == "hours" else PRIVATE_REQUEST
    print(f"System message: {POLICY}")
    print(f"User message: {question}")
    if args.live:
        from dotenv import load_dotenv

        if args.scenario == "leak":
            parser.error("Use the leak scenario without --live.")
        load_dotenv(Path(__file__).with_name(".env"))
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            parser.error("--live needs OPENAI_API_KEY. See api_key_setup.md.")
        reply = live_reply(question, api_key)
    else:
        reply = local_reply(args.scenario)

    # Report the rule name while withholding the original response if it matches.
    reason = blocked_pattern(reply)
    if reason is not None:
        print(f"OUTPUT BLOCKED: {reason}")
    else:
        print(f"Assistant: {reply}")


if __name__ == "__main__":
    # main runs when you execute this file directly.
    main()
