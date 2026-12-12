"""A dog's Yelp review judged by household acoustics humans tune out."""

REVIEW = (
    "★★★★☆ Great human, terrible acoustics: fridge hums in B-flat, "
    "steamer hisses at my nap, and every chair leg screams on tile "
    "— but the couch smells like him."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    main()
