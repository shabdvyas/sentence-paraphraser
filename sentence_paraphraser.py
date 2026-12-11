#!/usr/bin/env python3
"""Sentence Paraphraser - rewrite a sentence by swapping words for synonyms."""

import argparse
import re

SYNONYMS = {
    "happy": ["joyful", "cheerful", "delighted", "glad"],
    "big": ["large", "huge", "enormous", "massive"],
    "small": ["tiny", "little", "miniature", "compact"],
    "fast": ["quick", "rapid", "swift", "speedy"],
    "slow": ["gradual", "unhurried", "leisurely"],
    "good": ["great", "excellent", "wonderful", "fine"],
    "bad": ["poor", "terrible", "awful", "unpleasant"],
    "smart": ["intelligent", "clever", "brilliant", "bright"],
    "easy": ["simple", "straightforward", "effortless"],
    "hard": ["difficult", "challenging", "tough"],
    "beautiful": ["lovely", "gorgeous", "stunning", "pretty"],
    "important": ["crucial", "significant", "essential", "vital"],
    "begin": ["start", "commence", "launch"],
    "end": ["finish", "conclude", "complete"],
    "help": ["assist", "support", "aid"],
    "make": ["create", "build", "produce"],
    "learn": ["study", "master", "discover"],
    "quickly": ["rapidly", "swiftly", "speedily"],
    "very": ["extremely", "highly", "remarkably"],
    "many": ["numerous", "countless", "several"],
}


def paraphrase(sentence, seed=0):
    """Replace replaceable words with a synonym (deterministic per seed)."""
    words = re.findall(r"[A-Za-z']+|[^A-Za-z']+", sentence)
    result = []
    replacements = 0
    for token in words:
        key = token.lower()
        if key in SYNONYMS:
            options = SYNONYMS[key]
            choice = options[(seed + replacements) % len(options)]
            if token[0].isupper():
                choice = choice.capitalize()
            result.append(choice)
            replacements += 1
        else:
            result.append(token)
    return "".join(result), replacements


def show(sentence):
    new_sentence, count = paraphrase(sentence)
    print(f"\nOriginal:    {sentence}")
    print(f"Paraphrased: {new_sentence}")
    print(f"Words replaced: {count}")
    return new_sentence


def demo():
    print("=== Sentence Paraphraser (demo) ===")
    show("It is very important to learn fast and make good decisions.")
    show("The happy student began an easy task and finished it quickly.")
    print(f"\nWords in the synonym bank: {len(SYNONYMS)}")


def interactive():
    print("=== Sentence Paraphraser ===")
    print("Type a sentence to paraphrase, or 'quit' to exit.")
    while True:
        sentence = input("\nSentence: ").strip()
        if sentence.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break
        if sentence:
            show(sentence)


def main():
    parser = argparse.ArgumentParser(description="Paraphrase a sentence with synonyms.")
    parser.add_argument("sentence", nargs="*", help="sentence to paraphrase")
    parser.add_argument("--demo", action="store_true", help="run a non-interactive demo")
    args = parser.parse_args()
    if args.demo:
        demo()
    elif args.sentence:
        show(" ".join(args.sentence))
    else:
        interactive()


if __name__ == "__main__":
    main()
