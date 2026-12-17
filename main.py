"""The pillow's alibi, draft.

Courtroom voice: the pillow pleads innocent because it has no arms and
therefore could not have held anyone in bed. Draft, will sharpen the
timing detail.
"""

# "another 47 minutes" + "entirely" sells the courtroom indignation.
LINE = (
    "Your Honor, I have no arms. He hugged me for another 47 minutes "
    "entirely of his own free will."
)


def main() -> None:
    assert len(LINE) <= 160
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
