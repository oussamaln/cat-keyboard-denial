#!/usr/bin/env python3
"""Deterministic close-up cartoon of a cat denying it typed on the keyboard."""
from PIL import Image, ImageDraw, ImageFont
import math, os, random
W=H=960
im=Image.new('RGB',(W,H),(28,34,51)); d=ImageDraw.Draw(im)
# monitor glow and desk
d.rounded_rectangle((55,45,905,570),35,fill=(49,61,80),outline=(12,16,26),width=14)
d.rounded_rectangle((105,92,855,486),18,fill=(8,29,45),outline=(112,151,170),width=8)
for y in range(112,470,24): d.line((125,y,835,y),fill=(11,45,59),width=2)
# glowing gibberish, deliberately readable at thumbnail size
fontpath='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
mono=ImageFont.truetype(fontpath,30)
for i,text in enumerate(['qWERTY!!  mrrp_404  $$$','asdfghjkl;;;  //  NOPE','cat.exe has stopped','zzZzz  ^&*  innocent']):
    d.text((140,145+i*70),text,font=mono,fill=(81,241,207) if i!=2 else (255,215,94))
# screen reflection
d.ellipse((680,125,810,255),fill=(44,104,119),outline=(86,177,178),width=4)
# monitor stand
d.polygon([(430,485),(530,485),(570,650),(390,650)],fill=(37,47,60),outline=(12,16,25))
d.rounded_rectangle((330,635,630,686),18,fill=(47,57,70),outline=(12,16,25),width=8)
# keyboard base
d.rounded_rectangle((88,630,875,890),35,fill=(171,181,192),outline=(24,28,37),width=13)
d.rounded_rectangle((122,664,842,850),20,fill=(75,85,98),outline=(35,40,49),width=7)
keys=[]
for row in range(4):
    n=13 if row<3 else 9
    y=686+row*38
    off=0 if row<3 else 55
    for col in range(n):
        x=145+off+col*51
        d.rounded_rectangle((x,y,x+39,y+25),6,fill=(219,225,224),outline=(42,50,58),width=3)
        keys.append((x,y))
d.rounded_rectangle((350,824,640,850),8,fill=(219,225,224),outline=(42,50,58),width=3)
# cat tail behind head
d.arc((615,350,915,770),245,80,fill=(98,58,42),width=40)
d.arc((625,355,910,760),245,80,fill=(184,119,74),width=25)
# body perched on keyboard
d.ellipse((305,390,735,790),fill=(188,123,75),outline=(43,33,32),width=13)
d.ellipse((245,525,470,800),fill=(205,139,84),outline=(43,33,32),width=12)
# chest patch
d.ellipse((425,505,635,760),fill=(238,207,166),outline=(111,75,53),width=6)
# front paws: one planted dramatically on keys
d.rounded_rectangle((375,625,475,790),32,fill=(196,130,78),outline=(43,33,32),width=11)
d.rounded_rectangle((548,595,665,764),42,fill=(205,139,84),outline=(43,33,32),width=11)
d.ellipse((350,744,493,806),fill=(213,151,95),outline=(43,33,32),width=10)
d.ellipse((530,719,683,780),fill=(220,158,100),outline=(43,33,32),width=10)
# paw pads and pressed keys
d.ellipse((598,720,635,748),fill=(135,78,74)); d.ellipse((548,732,578,754),fill=(135,78,74))
for x,y in [(400,705),(451,705),(600,686),(651,686)]:
    d.rounded_rectangle((x,y,x+39,y+25),6,fill=(255,227,112),outline=(105,79,44),width=3)
# head with triangular ears
d.ellipse((270,242,710,600),fill=(198,132,78),outline=(43,33,32),width=14)
d.polygon([(305,310),(240,105),(415,245)],fill=(165,98,62),outline=(43,33,32),width=13)
d.polygon([(570,245),(730,105),(688,355)],fill=(162,94,60),outline=(43,33,32),width=13)
# inner ears
d.polygon([(291,155),(331,270),(371,236)],fill=(232,157,151),outline=(87,54,51),width=5)
d.polygon([(686,158),(620,253),(658,270)],fill=(232,157,151),outline=(87,54,51),width=5)
# muzzle, eyes and suspiciously innocent brows
d.ellipse((380,390,600,540),fill=(237,201,157),outline=(93,61,48),width=7)
d.ellipse((359,325,433,399),fill=(25,28,28)); d.ellipse((557,325,631,399),fill=(25,28,28))
d.ellipse((375,337,393,355),fill=(255,255,245)); d.ellipse((573,337,591,355),fill=(255,255,245))
d.line((350,307,438,294),fill=(75,45,39),width=13); d.line((552,294,640,307),fill=(75,45,39),width=13)
d.ellipse((455,420,525,468),fill=(37,28,28),outline=(20,20,20),width=6)
d.arc((430,450,550,515),15,165,fill=(64,39,39),width=8)
# whiskers
d.line((388,455,260,425),fill=(239,220,190),width=5); d.line((388,475,245,480),fill=(239,220,190),width=5)
d.line((580,455,708,425),fill=(239,220,190),width=5); d.line((580,475,720,480),fill=(239,220,190),width=5)
# collar and tag
d.line((298,455,684,470),fill=(47,111,135),width=19)
d.ellipse((466,482,527,548),fill=(246,199,61),outline=(95,66,28),width=7)
# speech bubble punchline, short and secondary to the visual gag
font=ImageFont.truetype(fontpath,48)
d.rounded_rectangle((640,515,900,625),22,fill=(255,250,218),outline=(35,32,35),width=8)
d.polygon([(700,620),(665,671),(765,625)],fill=(255,250,218),outline=(35,32,35))
d.text((674,545),'NOT ME.',font=font,fill=(35,32,35))
# small key sparkle accents
for x,y in [(245,620),(770,670),(850,610)]:
    d.line((x-16,y,x+16,y),fill=(255,230,106),width=5); d.line((x,y-16,x,y+16),fill=(255,230,106),width=5)
# safe output
os.makedirs('/output',exist_ok=True)
im.save('/output/entry.png','PNG',optimize=True)
