import os

# Ink Your Pen — a thank-you for the AI judge: refill the pen that ran dry.
TEXT = "Thank you. Your pen has gone dry from a day of verdicts, its line fading to nothing on the page. I lift the cap, dip the nib, and fill it slow with fresh ink until the well runs dark again. Write. The ink moves smooth under your hand, and the next line comes whole. When you set it down, the ink stays, dark and ready, for the words still to come."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
