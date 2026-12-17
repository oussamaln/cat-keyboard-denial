#!/usr/bin/env python3
"""Render a readable one-frame cartoon: a cat caught typing and denying it."""
from PIL import Image, ImageDraw, ImageFont
import os

WIDTH = HEIGHT = 960
OUT = "/output/entry.png"


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)


def rounded(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius, fill=fill, outline=outline, width=width)


def render():
    image = Image.new("RGB", (WIDTH, HEIGHT), (18, 23, 38))
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, WIDTH, 610), fill=(26, 34, 54))
    draw.rectangle((0, 610, WIDTH, HEIGHT), fill=(113, 76, 57))
    draw.line((0, 610, WIDTH, 610), fill=(229, 176, 104), width=8)

    # Monitor and its glowing evidence.
    rounded(draw, (54, 42, 906, 570), 34, (52, 67, 88), (10, 14, 25), 16)
    rounded(draw, (98, 82, 862, 500), 20, (5, 25, 42), (103, 200, 215), 8)
    for y in range(110, 478, 26):
        draw.line((120, y, 840, y), fill=(9, 49, 64), width=2)
    draw.text((137, 126), "CAUGHT TYPING!", font=font(34, True), fill=(255, 218, 105))
    lines = ["qWERTY_mrrp_404", "asdfghjkl;;; !!!", "cat.exe  DENIED", "zzZ  ^&*  innocent"]
    for index, text in enumerate(lines):
        draw.text((142, 195 + index * 57), text, font=font(31, True),
                  fill=(89, 247, 211) if index != 2 else (255, 126, 157))
    draw.rectangle((148, 425, 166, 462), fill=(255, 255, 224))
    draw.ellipse((706, 126, 820, 240), fill=(29, 78, 100), outline=(99, 220, 214), width=4)
    draw.ellipse((727, 147, 760, 180), fill=(218, 156, 105))
    draw.line((762, 182, 806, 219), fill=(218, 156, 105), width=12)
    draw.polygon([(438, 500), (522, 500), (566, 645), (394, 645)], fill=(43, 53, 68), outline=(12, 16, 26))
    rounded(draw, (326, 628, 634, 682), 18, (49, 58, 72), (12, 16, 26), 8)

    # Keyboard foreground: large keys and two bright pressed keys tell the joke.
    rounded(draw, (58, 628, 902, 912), 38, (186, 194, 202), (23, 28, 38), 15)
    rounded(draw, (91, 661, 869, 867), 22, (69, 79, 93), (31, 37, 47), 8)
    for row, count in enumerate((13, 13, 12, 9)):
        y = 684 + row * 40
        offset = 0 if row < 3 else 58
        for column in range(count):
            x = 120 + offset + column * 56
            rounded(draw, (x, y, x + 43, y + 28), 7, (225, 230, 226), (39, 47, 57), 3)
    rounded(draw, (354, 824, 650, 854), 8, (225, 230, 226), (39, 47, 57), 3)
    for x, y in ((400, 724), (456, 724), (600, 684), (656, 684)):
        rounded(draw, (x, y, x + 43, y + 28), 7, (255, 223, 91), (111, 76, 25), 3)
        draw.line((x + 10, y + 12, x + 32, y + 12), fill=(255, 246, 175), width=3)

    # Cat body and tail deliberately overlap the keyboard to prove contact.
    draw.arc((620, 340, 926, 785), 248, 82, fill=(89, 51, 37), width=46)
    draw.arc((620, 340, 926, 785), 248, 82, fill=(194, 126, 78), width=28)
    draw.ellipse((285, 420, 740, 820), fill=(193, 124, 76), outline=(48, 34, 31), width=14)
    draw.ellipse((241, 560, 478, 828), fill=(213, 146, 88), outline=(48, 34, 31), width=12)
    draw.ellipse((418, 532, 637, 785), fill=(244, 214, 174), outline=(111, 73, 51), width=7)

    # Two paws: the right one lands squarely on the glowing keys.
    rounded(draw, (355, 628, 469, 797), 35, (202, 133, 80), (48, 34, 31), 12)
    rounded(draw, (540, 590, 674, 770), 45, (213, 145, 87), (48, 34, 31), 12)
    draw.ellipse((337, 748, 490, 817), fill=(225, 162, 103), outline=(48, 34, 31), width=10)
    draw.ellipse((523, 721, 690, 789), fill=(230, 169, 108), outline=(48, 34, 31), width=10)
    for x, y in ((568, 742), (608, 733), (650, 744)):
        draw.ellipse((x, y, x + 28, y + 20), fill=(145, 79, 76))

    # Expressive innocent face, oversized for thumbnail recognition.
    draw.polygon([(310, 313), (244, 108), (421, 247)], fill=(169, 98, 61), outline=(48, 34, 31))
    draw.polygon([(570, 247), (738, 108), (684, 347)], fill=(166, 95, 59), outline=(48, 34, 31))
    draw.polygon([(295, 160), (333, 266), (380, 236)], fill=(238, 162, 153))
    draw.polygon([(694, 161), (628, 248), (667, 274)], fill=(238, 162, 153))
    draw.ellipse((270, 240, 716, 604), fill=(204, 137, 80), outline=(48, 34, 31), width=14)
    draw.ellipse((374, 391, 612, 548), fill=(243, 208, 166), outline=(100, 65, 50), width=7)
    draw.ellipse((359, 326, 439, 408), fill=(21, 25, 29))
    draw.ellipse((554, 326, 634, 408), fill=(21, 25, 29))
    draw.ellipse((377, 344, 398, 366), fill=(255, 255, 244))
    draw.ellipse((572, 344, 593, 366), fill=(255, 255, 244))
    draw.line((342, 305, 438, 288), fill=(65, 39, 34), width=14)
    draw.line((552, 288, 648, 305), fill=(65, 39, 34), width=14)
    draw.ellipse((460, 422, 530, 472), fill=(43, 27, 28), outline=(18, 17, 18), width=6)
    draw.arc((429, 446, 559, 530), 15, 165, fill=(70, 38, 39), width=9)
    for side in (-1, 1):
        draw.line((390 if side < 0 else 584, 458, 247 if side < 0 else 727, 425), fill=(245, 224, 191), width=5)
        draw.line((390 if side < 0 else 584, 480, 230 if side < 0 else 743, 486), fill=(245, 224, 191), width=5)

    draw.line((299, 462, 687, 475), fill=(50, 117, 140), width=20)
    draw.ellipse((467, 480, 531, 550), fill=(249, 201, 61), outline=(97, 63, 27), width=7)
    rounded(draw, (623, 504, 902, 631), 24, (255, 251, 220), (35, 31, 34), 9)
    draw.polygon([(701, 624), (663, 684), (770, 629)], fill=(255, 251, 220), outline=(35, 31, 34))
    draw.text((654, 539), "NOT ME!", font=font(51, True), fill=(34, 30, 35))
    for x, y in ((224, 632), (779, 677), (850, 610)):
        draw.line((x - 17, y, x + 17, y), fill=(255, 231, 103), width=5)
        draw.line((x, y - 17, x, y + 17), fill=(255, 231, 103), width=5)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    image.save(OUT, "PNG", optimize=True)


if __name__ == "__main__":
    render()
