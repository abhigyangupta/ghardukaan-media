# Funny reel 2026-12-24: cat vs fridge, roti chori, monkey and chashma. The scenes s_cat, s_dog,
# s_mon, s_end, SC and CAP of this first one live in draw.py. New reels define their own here.
from engine import *
LABEL='MASTI'
DATE=''
T=30.2
VOICE=[(f'../voice/funny-2026-12-24/{f}.mp3',t) for f,t in (('a1',.05),('a2',5.5),('b1',9.35),('b2',14.0),('c1',17.35),('c2',23.75),('d',27.1))]
SRC=[]
SFX=[(3.95,'slide',350,1150,.55),(4.62,'thud',130),(4.85,'slide',1000,260,.58),(5.45,'thud',80),(6.6,'ding',88),(7.75,'slide',300,150,.5),(10.75,'slide',300,600,.18),(12.35,'ding',84),(12.4,'thud',110),(12.8,'slide',500,1500,.3),(13.7,'ding',96),(19.8,'slide',500,1100,.15),(21.35,'ding',79),(22.85,'slide',400,900,.5),(23.4,'ding',72),(25.25,'win')]
TICKER=TK
NUM=[(0,9.2,3),(9.2,17.2,2),(17.2,27,1)]
