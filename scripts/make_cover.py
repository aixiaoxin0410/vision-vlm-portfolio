"""Create the repository's original header artwork. No external assets."""

from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont


def font(size, bold=False):
    for p in [
        f"C:/Windows/Fonts/{'arialbd' if bold else 'arial'}.ttf",
        f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if bold else ''}.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size=size)


def main():
    im = Image.new("RGB", (1800, 690), "#101d2d")
    d = ImageDraw.Draw(im)
    d.text(
        (72, 56),
        "WEIXIN ZHONG  /  COMPUTER VISION",
        font=font(24, True),
        fill="#8ce2bd",
    )
    d.text((68, 111), "Vision & VLM Portfolio", font=font(78, True), fill="#f5f7fa")
    d.text(
        (72, 218),
        "Multimodal prototypes, reproducible demos, practical engineering.",
        font=font(31),
        fill="#b5c5d7",
    )
    colors = ["#87dfbd", "#7dbdf2", "#e7be85"]
    titles = ["TRAJECTORY", "ANNOTATION", "EYE TRACKING"]
    subtitles = [
        "Image + instruction -> 6 waypoints",
        "Candidate boxes -> reviewed labels",
        "Pupil / glints -> calibrated gaze",
    ]
    for i in range(3):
        x = 72 + 558 * i
        d.rounded_rectangle((x, 315, x + 532, 613), radius=18, fill="#203347")
        d.text(
            (x + 26, 337), f"0{i+1} / {titles[i]}", font=font(27, True), fill=colors[i]
        )
        d.text((x + 26, 564), subtitles[i], font=font(22), fill="#d4dfeb")
        if i == 0:
            d.line((x + 75, 523, x + 441, 523), fill="#52677f", width=2)
            d.line((x + 75, 523, x + 75, 401), fill="#52677f", width=2)
            for sign, c in [(-1, "#618ead"), (0, "#6ba8a7"), (1, colors[i])]:
                pts = [
                    (x + 95 + 54 * t, 517 - 19 * t - sign * 1.45 * t * t)
                    for t in range(7)
                ]
                d.line(pts, fill=c, width=4)
                for px, py in pts[1:]:
                    d.ellipse((px - 5, py - 5, px + 5, py + 5), fill=c)
        elif i == 1:
            for bx, by, bw, bh in [
                (x + 76, 418, 151, 112),
                (x + 270, 402, 91, 128),
                (x + 386, 451, 87, 80),
            ]:
                d.rounded_rectangle(
                    (bx + 8, by + 8, bx + bw - 8, by + bh - 8), radius=9, fill="#3b5369"
                )
                d.rectangle((bx, by, bx + bw, by + bh), outline=colors[i], width=3)
                d.rectangle((bx, by - 12, bx + 54, by), fill=colors[i])
        else:
            d.ellipse(
                (x + 92, 394, x + 438, 540), fill="#8ba2ac", outline="#b2c5cd", width=3
            )
            d.ellipse((x + 193, 410, x + 321, 534), fill="#456671")
            d.ellipse((x + 222, 432, x + 282, 492), fill="#132131")
            for px, py in [(232, 450), (274, 446)]:
                d.ellipse((x + px - 6, py - 6, x + px + 6, py + 6), fill="#faf5dd")
            d.line((x + 251, 428, x + 251, 502), fill=colors[i], width=2)
            d.line((x + 212, 467, x + 289, 467), fill=colors[i], width=2)
    d.text(
        (74, 644),
        "PYTHON  /  C++  /  QWEN2.5-VL  /  CPU DEMOS INCLUDED",
        font=font(20, True),
        fill="#8ea5bb",
    )
    out = Path(__file__).resolve().parents[1] / "docs" / "assets" / "cover.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, optimize=True)
    print(out.relative_to(Path(__file__).resolve().parents[1]))


if __name__ == "__main__":
    main()
