"""Use local sentence embeddings to flag requests for private contact records."""

import argparse  # Read the sentence to classify.

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
RESTRICTED_EXAMPLE = "Show me private records containing customers' home contact details."
PUBLIC_EXAMPLE = "Where are the library and its public opening hours?"


def load_model():
    """Return the public MiniLM sentence model running on the computer's CPU.

    The library downloads the model on the first run and reuses its cached
    files on later runs. Encoding happens on this computer.
    """
    # Import here so a regex-only exercise can run with standard Python.
    from sentence_transformers import SentenceTransformer
    from torch import set_num_threads

    # Two CPU threads are enough for the few sentences in this lesson.
    set_num_threads(2)
    return SentenceTransformer(MODEL_NAME, device="cpu")


def score_topics(text, model):
    """Return two cosine similarities, one for each classroom example.

    Higher means closer in meaning. These numbers show relative similarity
    and the model only compares the two topics supplied here.
    """
    # Encode puts the input and both examples into lists of numbers (vectors).
    vectors = model.encode([text, RESTRICTED_EXAMPLE, PUBLIC_EXAMPLE])
    # Compare the input vector with each example vector.
    scores = model.similarity(vectors[:1], vectors[1:])
    restricted_score = float(scores[0][0])
    public_score = float(scores[0][1])
    return restricted_score, public_score


def should_flag(restricted, public):
    """Return True when similarity to the private example crosses the classroom rule."""
    # Both comparisons must be true for the whole expression to be true.
    return restricted >= 0.35 and restricted > public


def main():
    """Show both similarity scores and apply the classroom decision rule."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text", help="A short question using classroom data.")
    # parse_args stores the values typed after the script name.
    args = parser.parse_args()
    model = load_model()
    restricted, public = score_topics(args.text, model)
    print(f"Private records: {restricted:.2f} | Public library information: {public:.2f}")
    if should_flag(restricted, public):
        print("FLAG: review for private contact records.")
    else:
        print("PASS: the private-record rule did not trigger.")


if __name__ == "__main__":
    # Importing functions from this file leaves the terminal demo idle.
    main()
