"""Draw entry.png: inside a fridge at 3 a.m., the food holds a meeting.

One frame, one joke readable at thumbnail size: leftovers around a
table under the fridge light, a milk carton standing guard, and a cake
with a bite missing pretending it was never touched.
"""
from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (16, 24, 48))  # night kitchen
d = ImageDraw.Draw(img)

# Fridge body, door open: glowing interior
d.rounded_rectangle([150, 60, 874, 964], 36, fill=(225, 240, 250), outline=(120, 160, 190), width=10)
d.rounded_rectangle([185, 95, 839, 929], 24, fill=(245, 252, 255))
# Fridge light, small and high so it reads as a lamp, not a sun
d.rounded_rectangle([452, 100, 572, 138], 16, fill=(255, 240, 170), outline=(230, 205, 120), width=4)
d.polygon([(470, 138), (554, 138), (640, 360), (384, 360)], fill=(255, 248, 205))

# Shelves
for y in (360, 600, 840):
    d.rectangle([205, y, 819, y + 14], fill=(170, 205, 225))

def eyes(cx, cy, gap=26, r=9, look=0):
    for s in (-1, 1):
        d.ellipse([cx + s * gap - r, cy - r, cx + s * gap + r, cy + r], fill=(30, 30, 40))
        d.ellipse([cx + s * gap + look - 3, cy - 4, cx + s * gap + look + 3, cy + 2], fill=(255, 255, 255))

def smile(cx, cy, w=44):
    d.arc([cx - w // 2, cy - 16, cx + w // 2, cy + 22], 15, 165, fill=(30, 30, 40), width=6)

# Milk carton standing guard, top shelf left, with a tiny torch beam
d.polygon([(270, 360), (270, 215), (315, 165), (360, 215), (360, 360)], fill=(255, 255, 255), outline=(90, 140, 190))
d.rectangle([270, 250, 360, 300], fill=(70, 140, 220))
eyes(315, 232, gap=20)
d.line([300, 322, 330, 322], fill=(30, 30, 40), width=6)  # stern guard mouth
d.polygon([(360, 300), (560, 235), (560, 360)], fill=(255, 240, 160))  # torch beam

# Cake with a bite missing, top shelf right, looking innocent
d.rounded_rectangle([575, 250, 790, 360], 18, fill=(250, 200, 215), outline=(200, 120, 150), width=6)
d.rectangle([575, 250, 790, 292], fill=(255, 240, 245))
d.ellipse([735, 215, 815, 295], fill=(245, 252, 255))  # the bite
for x in (610, 665, 715):
    d.ellipse([x, 222, x + 30, 252], fill=(220, 40, 70))  # cherries
eyes(660, 322, gap=24, look=-4)  # shifty sideways look
smile(660, 340, w=34)

# Meeting table on the middle shelf: leftovers with a tiny agenda
d.rounded_rectangle([330, 520, 700, 560], 12, fill=(150, 105, 65))
d.rectangle([370, 560, 392, 600], fill=(120, 82, 48))
d.rectangle([640, 560, 662, 600], fill=(120, 82, 48))
d.rectangle([478, 492, 556, 522], fill=(255, 255, 255), outline=(160, 160, 160), width=3)
for i, y in enumerate((500, 508, 516)):
    d.line([488, y, 546 - i * 12, y], fill=(120, 120, 140), width=3)

# Pizza slice chairing the meeting, left of table
d.polygon([(215, 600), (300, 430), (385, 600)], fill=(250, 205, 110), outline=(215, 150, 60))
d.arc([215, 560, 385, 640], 0, 180, fill=(225, 165, 80), width=22)
for x, y in ((285, 500), (320, 545), (265, 555)):
    d.ellipse([x, y, x + 34, y + 34], fill=(200, 60, 55))
eyes(300, 520, gap=22)
smile(300, 545)

# Cheese wedge, right of table, taking notes
d.polygon([(640, 600), (815, 600), (815, 470)], fill=(255, 205, 70), outline=(220, 165, 40))
for x, y, r in ((745, 545, 22), (785, 575, 15), (775, 515, 13)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(240, 180, 55))
eyes(745, 560, gap=20, look=4)
smile(745, 582, w=36)

# Sleepy egg carton on the bottom shelf, one egg awake
d.rounded_rectangle([250, 760, 560, 845], 16, fill=(215, 195, 170), outline=(170, 150, 125), width=5)
for i, x in enumerate((300, 385, 470)):
    d.ellipse([x, 690, x + 72, 790], fill=(255, 250, 240), outline=(210, 195, 175), width=4)
    if i == 1:
        eyes(x + 36, 742, gap=16, r=7)
        d.ellipse([x + 28, 756, x + 44, 770], outline=(30, 30, 40), width=4)  # tiny o mouth
    else:
        d.arc([x + 12, 730, x + 34, 748], 0, 180, fill=(30, 30, 40), width=5)
        d.arc([x + 40, 730, x + 62, 748], 0, 180, fill=(30, 30, 40), width=5)

# Ketchup bottle whispering, bottom right
d.rounded_rectangle([650, 700, 745, 845], 26, fill=(215, 45, 45), outline=(170, 30, 30), width=5)
d.rectangle([682, 655, 713, 705], fill=(240, 240, 240), outline=(180, 180, 180), width=4)
d.rounded_rectangle([668, 745, 727, 800], 10, fill=(255, 245, 230))
eyes(698, 728, gap=18, look=-4)
d.arc([682, 736, 714, 756], 200, 340, fill=(255, 255, 255), width=5)

# Clock showing 3 a.m. on the fridge top corner
d.ellipse([745, 105, 835, 195], fill=(255, 255, 255), outline=(90, 120, 150), width=6)
d.line([790, 150, 790, 118], fill=(30, 30, 40), width=7)
d.line([790, 150, 818, 150], fill=(30, 30, 40), width=7)
d.ellipse([783, 143, 797, 157], fill=(220, 40, 70))

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
