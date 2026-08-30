"""Demo: score a few sample reviews."""
from sentiment import label, score

if __name__ == "__main__":
    samples = [
        "I absolutely love this product, it is amazing and perfect!",
        "The service was terrible and the staff were awful.",
        "It is okay, nothing special but not bad either.",
    ]
    for s in samples:
        print(f"{label(s):8} ({score(s):+.2f})  {s}")
