from pathlib import Path
from PIL import Image, ImageDraw
from design_v2 import render, ROOT
from test_v2 import fixture, SLIDES, P
out=ROOT/"output-v2"
thumbs=[]
for cat in SLIDES:
    folder=render(fixture(cat),P,out)
    with Image.open(folder/"slide-01.png") as im:
        thumbs.append(im.resize((324,405)))
sheet=Image.new("RGB",(972,810),P["bg"])
for i,im in enumerate(thumbs):sheet.paste(im,((i%3)*324,(i//3)*405))
sheet.save(out/"contact-sheet.png")
