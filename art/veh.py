from cars import *
from reg import *
MH=[([(.52,.20),(.9,.36),(.965,.80),(.86,.66),(.52,.38)],'#dfe6ea',.0)]
SH=[([(.45,.14),(.9,.30),(.97,.95),(.90,.62),(.45,.24)],'#e4ebef',.0)]
OH=[([(.60,.10),(.95,.18),(.97,.42),(.92,.30),(.60,.22)],'#d8dcd8',0)]
MT=[([(.55,-.13),(.93,-.19),(.97,-.56),(.84,-.38),(.55,-.28)],'#a00a0c',.12)]
ST=[([(-.1,-.10),(.9,-.17),(.965,-.42),(.86,-.25),(-.1,-.17)],'#b00a0e',.35)]
OT=[([(.55,-.10),(.95,-.14),(.95,-.30),(.55,-.24)],'#8a0a0a',.05)]
V={}
def v(id,title,sub,**k): V[id]=(title,sub,k)
# ---- pickups
v('v01','80s creaky pickup','Your first car',L=5.05,W=1.95,H=1.72,color='#5e3517',cowl=1.5,wt=1.93,rt=2.72,rb=2.92,prof=[(0,.75),(.12,.95),(.5,1.02),(1.5,1.1),(2.9,1.08),(5.05,1.08)],bow=(.06,.03),cr=(.14,.10),gb=.84,gr=.71,shoulder=.10,crown=.03,
  doors=(1.6,2.75),hoodcut=(.2,1.42,.84),lights=OH,tails=[([(.86,-.06),(.99,-.06),(.99,-.22),(.9,-.22)],'#8a0a0a',.05)],bump=('chrome','chrome'),bumpd=(.16,.17),creases=[(.45,.3,.45,1.3,.05,.02)],bed=(3.02,4.82,.80,.45),wheels=(.88,3.85),rows=1,seat='#6a5138',mirrors='chrome',rust=.55,dirt=.4,extra='paintbed',antenna='whip',wscurve=.07,rcurve=.03,stripes=('#b99b6b',.80,.90),rough=.4)
v('v02','2000s dually pickup','',L=6.5,W=2.42,H=1.95,color='#dcdcd9',cowl=1.55,wt=2.15,rt=3.75,rb=4.02,wpts=[(0,.80),(1,.835),(3.9,.835),(4.45,.84),(4.7,.99),(5.75,.99),(6.0,.85),(6.5,.83)],prof=[(0,.8),(.12,1.02),(.5,1.12),(1.55,1.24),(4,1.2),(6.5,1.2)],bow=(.16,.04),cr=(.25,.10),gb=.85,gr=.70,crown=.04,
  doors=(1.7,2.75,3.8),hoodcut=(.22,1.45,.84),lights=[([(.55,.2),(.80,.28),(.82,.52),(.55,.42)],'#dfe6ea',0)],tails=[([(.74,-.05),(.84,-.05),(.84,-.28),(.77,-.28)],'#9a0a0c',.1)],bump=('chrome','chrome'),bumpd=(.2,.2),creases=[(.38,.4,.42,1.4,.07,.035)],bed=(4.15,6.25,.70,.5),wheels=(1.0,5.2),mirrors='black',rows=2,antenna='whip')
v('v03','20s off-road compact pickup','',L=5.25,W=2.0,H=1.88,color='#5c6148',cowl=1.35,wt=1.95,rt=3.3,rb=3.52,wpts=[(0,.86),(.5,.98),(1.4,.98),(1.8,.90),(3.6,.90),(3.9,.98),(4.8,.98),(5.25,.90)],prof=[(0,.8),(.12,1.0),(.5,1.1),(1.35,1.18),(3.5,1.16),(5.25,1.14)],bow=(.2,.03),cr=(.3,.10),gb=.83,gr=.68,
  doors=(1.55,2.5,3.35),lights=SH,tails=[([(.80,-.04),(.92,-.04),(.92,-.26),(.84,-.26)],'#a00a0c',.2)],bump=('black','black'),bumpd=(.22,.16),creases=[(.5,.4,.55,1.25,.06,.04)],vents=[([(-.1,.75),(.26,.75),(.26,1.1),(-.1,1.1)],'black')],bed=(3.66,5.05,.72,.48),wheels=(.95,4.35),mirrors='black',rails='black',rough=.55,antenna='fin')
v('v04','10s midsize pickup','Business',L=5.4,W=1.9,H=1.8,color='#9aa0a6',metal=.6,cowl=1.4,wt=2.05,rt=3.45,rb=3.68,prof=[(0,.75),(.12,.95),(.5,1.05),(1.4,1.13),(3.6,1.1),(5.4,1.1)],bow=(.2,.04),cr=(.3,.12),doors=(1.6,2.6,3.45),lights=MH,tails=[([(.84,-.05),(.99,-.05),(.99,-.3),(.88,-.3)],'#a00a0c',.1)],bump=('body','chrome'),bumpd=(.16,.16),creases=[(.42,.35,.5,1.3,.06,.025)],bed=(3.82,5.2,.76,.46),wheels=(.95,4.2),mirrors=True,antenna='fin')
# ---- super / GT
v('v05','20s hypercar','',L=4.6,W=2.04,H=1.16,color='#0e2f6e',metal=.5,cowl=1.15,wt=2.2,rt=2.75,rb=4.0,prof=[(0,.42),(.15,.5),(.6,.66),(1.15,.76),(3.2,.86),(4.2,.86),(4.6,.8)],wpts=[(0,.80),(.8,.97),(1.6,.90),(2.4,.88),(3.6,1.0),(4.3,.96),(4.6,.88)],bow=(.5,.16),cr=(.4,.25),gb=.74,gr=.46,shoulder=.2,crown=.05,wscurve=.42,rcurve=.55,doors=(1.75,2.75),hoodcut=None,
  lights=[([(.60,.42),(.86,.72),(.90,1.0),(.80,.86),(.60,.56)],'#eef3f6',.3)],tails=[([(-.1,-.07),(.9,-.13),(.95,-.24),(-.1,-.12)],'#d00a10',1.2)],bump=('body','carbon'),bumpd=(.1,.16),vents=[([(.18,.62),(.52,.78),(.45,1.0),(.18,.92)],'black'),([(.60,2.75),(.84,3.0),(.84,3.4),(.72,3.3)],'black'),([(-.1,3.1),(.26,3.1),(.2,3.85),(-.1,3.9)],'louver'),([(.35,4.05),(.8,4.0),(.8,4.2),(.35,4.25)],'black')],creases=[(.62,1.0,.78,2.6,.04,.03)],rows=1,seat='#a4552a',mirrors='black',spoiler=(4.42,.98,.86,.26,'carbon'),wheels=(.95,3.6),stripes=('#0f1012',0,.02))
v('v06','10s supercar','',L=4.55,W=1.95,H=1.18,color='#d85a0a',cowl=1.1,wt=2.1,rt=2.75,rb=3.9,prof=[(0,.45),(.15,.52),(.6,.68),(1.1,.76),(3.2,.88),(4.2,.9),(4.55,.84)],wpts=[(0,.82),(.8,.97),(1.6,.92),(2.4,.91),(3.5,1.0),(4.55,.93)],bow=(.38,.1),cr=(.35,.2),gb=.76,gr=.52,shoulder=.17,wscurve=.32,rcurve=.12,doors=(1.65,2.8),hoodcut=(.36,1.02,.55),
  lights=[([(.55,.42),(.86,.62),(.92,1.05),(.72,.75)],'#e8eef2',.1)],tails=[([(.45,-.08),(.92,-.1),(.95,-.26),(.45,-.16)],'#c00a10',.5)],bump=('body','black'),bumpd=(.1,.14),vents=[([(.66,2.8),(.90,3.05),(.86,3.35),(.72,3.1)],'black'),([(-.1,4.0),(.6,4.0),(.6,4.22),(-.1,4.22)],'louver')],creases=[(.3,.5,.6,1.05,.05,.02)],rows=1,seat='#1f1f20',mirrors='black',wheels=(.92,3.55))
v('v07','90s GT car','',L=4.75,W=1.87,H=1.3,color='#12452e',metal=.4,cowl=1.75,wt=2.45,rt=3.15,rb=4.05,prof=[(0,.52),(.15,.62),(.6,.76),(1.75,.90),(4.0,.92),(4.75,.78)],wpts=[(0,.80),(.7,.95),(1.7,.93),(3.6,.99),(4.75,.84)],bow=(.38,.24),cr=(.45,.45),gb=.80,gr=.60,shoulder=.24,wscurve=.24,rcurve=.22,doors=(1.95,3.2),hoodcut=(.45,1.62,.72),
  lights=[([(.60,.44),(.80,.54),(.86,.82),(.70,.82),(.60,.66)],'#dfe6ea',0)],tails=[([(.55,-.22),(.82,-.32),(.86,-.52),(.6,-.38)],'#a00a0c',.1)],creases=[(.35,.7,.4,1.7,.07,.035)],vents=[([(.18,1.15),(.34,1.15),(.34,1.4),(.18,1.4)],'louver')],rows=2,seat='#b08d62',wheels=(.95,3.6),trunkcut=(4.1,4.62,.62))
v('v08','90s supercar','Super rare',L=4.45,W=2.04,H=1.13,color='#e0b400',cowl=1.0,wt=2.1,rt=2.6,rb=3.7,prof=[(0,.45),(.15,.52),(.6,.66),(1.0,.72),(3.0,.86),(4.45,.9)],wpts=[(0,.80),(.8,.93),(1.8,.90),(3.3,1.0),(4.45,.96)],bow=(.3,.05),cr=(.4,.18),gb=.74,gr=.50,shoulder=.17,wscurve=.3,rcurve=.05,doors=(1.6,2.7),hoodcut=(.34,.95,.6),
  lights=[([(.52,.40),(.80,.46),(.80,.72),(.52,.68)],'#caa200',0)],tails=[([(.45,-.05),(.9,-.05),(.9,-.13),(.45,-.13)],'#a00a0c',.1)],bump=('body','black'),bumpd=(.1,.1),vents=[([(.66,2.62),(.92,2.8),(.9,3.35),(.74,3.2)],'black'),([(-.1,2.95),(.42,2.95),(.36,4.1),(-.1,4.1)],'louver'),([(.52,.40),(.80,.46),(.80,.72),(.52,.68)],'seam')],rows=1,seat='#1d1d1f',mirrors=True,wheels=(.92,3.5),spoiler=(4.28,1.06,.88,.3,'body'))
v('v09','80s supercar','Super rare',L=4.4,W=1.98,H=1.1,color='#b00d12',cowl=.95,wt=2.05,rt=2.55,rb=3.2,prof=[(0,.42),(.12,.5),(.6,.63),(.95,.7),(3.0,.88),(4.4,.88)],wpts=[(0,.84),(.8,.90),(1.8,.89),(3.2,1.0),(4.4,.98)],bow=(.14,.03),cr=(.16,.08),gb=.76,gr=.54,shoulder=.08,crown=.03,wscurve=.14,rcurve=.03,doors=(1.5,2.6),hoodcut=(.28,.9,.66),
  lights=[([(.50,.32),(.82,.34),(.82,.60),(.50,.58)],'#a00c10',0)],tails=[([(-.1,-.03),(.92,-.03),(.92,-.1),(-.1,-.1)],'#5a0608',.05)],bump=('body','black'),bumpd=(.1,.1),vents=[([(.76,1.9),(.97,2.6),(.97,3.2),(.80,3.0)],'louver'),([(-.1,3.3),(.70,3.3),(.70,4.2),(-.1,4.2)],'louver'),([(.50,.32),(.82,.34),(.82,.60),(.50,.58)],'seam')],rows=1,seat='#c8b08a',mirrors=True,wheels=(.9,3.4))
v('v10','70s supercar','Super rare',L=4.2,W=1.92,H=1.06,color='#d8dcd6',cowl=.95,wt=1.95,rt=2.35,rb=3.3,prof=[(0,.4),(.12,.47),(.6,.62),(.95,.7),(3.0,.84),(4.2,.82)],wpts=[(0,.80),(.8,.93),(1.8,.90),(3.1,1.0),(4.2,.92)],bow=(.18,.05),cr=(.2,.14),gb=.76,gr=.52,shoulder=.12,crown=.04,wscurve=.12,rcurve=.02,doors=(1.4,2.5),hoodcut=(.3,.88,.66),stripes=('#1c3f86',.10,.24),
  lights=[([(.54,.34),(.82,.37),(.80,.62),(.54,.60)],'#c8ccc6',0)],tails=[([(.5,-.04),(.9,-.05),(.9,-.13),(.5,-.12)],'#8a0a0a',.05)],bump=('body','black'),bumpd=(.09,.1),vents=[([(-.1,2.62),(.44,2.62),(.36,3.6),(-.1,3.6)],'louver'),([(.66,2.45),(.88,2.7),(.86,3.05),(.72,2.95)],'black'),([(.54,.34),(.82,.37),(.80,.62),(.54,.60)],'seam')],rows=1,seat='#2a2220',mirrors='chrome',wheels=(.88,3.2))
# ---- muscle
v('v11','90s muscle car','',L=4.85,W=1.88,H=1.3,color='#101113',cowl=1.7,wt=2.5,rt=3.05,rb=4.0,prof=[(0,.5),(.15,.62),(.6,.76),(1.7,.92),(4.0,.95),(4.85,.85)],bow=(.36,.16),cr=(.4,.3),wpts=[(0,.82),(.9,.97),(2.2,.94),(3.8,1.0),(4.85,.88)],gb=.82,gr=.60,shoulder=.2,wscurve=.26,rcurve=.24,doors=(1.9,3.25),lights=[([(.55,.38),(.84,.50),(.86,.72),(.55,.58)],'#d5dade',0)],tails=[([(.42,-.12),(.9,-.18),(.92,-.38),(.42,-.24)],'#8a0a0c',.08)],vents=[([(.14,.8),(.34,.86),(.34,1.12),(.14,1.0)],'scoop')],spoiler=(4.62,1.02,.82,.24,'body'),wheels=(.95,3.6),rows=2,sunroof=(2.58,3.0,.5))
v('v12','70s muscle car','',L=4.95,W=1.95,H=1.32,color='#7d2a86',cowl=1.85,wt=2.45,rt=3.05,rb=3.95,prof=[(0,.72),(.12,.82),(.6,.86),(1.85,.94),(3.9,.99),(4.95,.94)],bow=(.08,.05),cr=(.16,.14),wpts=[(0,.96),(1,.97),(2.4,.93),(3.7,1.0),(4.95,.94)],gb=.80,gr=.61,shoulder=.13,wscurve=.16,rcurve=.10,doors=(2.0,3.25),lights=[([(.45,.05),(.9,.07),(.9,.14),(.45,.12)],'#111113',0)],tails=[([(.2,-.05),(.88,-.07),(.88,-.13),(.2,-.12)],'#8a0a0c',.05)],bump=('chrome','chrome'),bumpd=(.12,.12),stripes=('#0e0e10',.24,.42),vents=[([(-.1,.8),(.24,.8),(.24,1.35),(-.1,1.35)],'scoop')],trunkcut=(4.02,4.75,.76),wheels=(.95,3.75),rows=2,seat='#dcd6ca',mirrors='chrome')
v('v13','2010s muscle car','',L=4.9,W=1.94,H=1.36,color='#c21414',cowl=1.75,wt=2.45,rt=3.1,rb=4.05,prof=[(0,.7),(.12,.84),(.6,.95),(1.75,1.03),(4.0,1.08),(4.9,1.02)],bow=(.18,.1),cr=(.24,.22),wpts=[(0,.92),(.9,.98),(2.3,.94),(3.7,1.0),(4.9,.92)],gb=.79,gr=.60,shoulder=.16,wscurve=.2,rcurve=.14,doors=(1.95,3.2),lights=[([(.52,.18),(.90,.30),(.93,.52),(.52,.32)],'#dfe6ea',.1)],tails=[([(.3,-.09),(.86,-.13),(.86,-.24),(.3,-.18)],'#c00a10',.3)],stripes=('#e8e8e8',.06,.30),creases=[(.42,.45,.5,1.65,.05,.045)],vents=[([(.44,1.1),(.56,1.12),(.56,1.4),(.46,1.38)],'black')],trunkcut=(4.12,4.7,.72),wheels=(.95,3.75),rows=2,spoiler=(4.76,1.1,.78,.16,'body'),mirrors=True,antenna='fin')
v('v14','60s pony car','',L=4.6,W=1.75,H=1.3,color='#3f7f98',cowl=1.7,wt=2.2,rt=2.9,rb=3.45,prof=[(0,.72),(.12,.82),(.6,.86),(1.7,.93),(3.45,.94),(4.6,.90)],bow=(.10,.05),cr=(.12,.10),gb=.82,gr=.64,shoulder=.10,wscurve=.15,rcurve=.08,doors=(1.85,3.0),lights=OH,tails=[([(.6,-.05),(.86,-.06),(.86,-.12),(.6,-.11)],'#8a0a0c',.05)],bump=('chrome','chrome'),bumpd=(.12,.12),creases=[(-.02,.2,-.02,1.6,.05,.02),(.9,.3,.92,4.3,.03,.02)],trunkcut=(3.55,4.42,.76),wheels=(.85,3.55),rows=2,seat='#e8e4da',mirrors='chrome',stripes=('#eceae4',.0,.07))
# ---- sedans
S90=dict(L=5.38,W=1.98,H=1.44,color='#d9d4c4',cowl=1.65,wt=2.4,rt=3.5,rb=4.15,prof=[(0,.62),(.14,.74),(.6,.86),(1.65,.98),(4.1,1.0),(5.38,.92)],bow=(.18,.12),cr=(.3,.26),gb=.83,gr=.66,doors=(1.85,2.85,3.75),lights=[([(.55,.2),(.9,.32),(.95,.56),(.55,.36)],'#dfe4e6',0)],tails=MT,trunkcut=(4.25,5.18,.80),wheels=(1.0,3.95),edgetrim=1,bump=('body','body'))
v('v15','90s sedan','Business',**S90)
S00=dict(L=4.75,W=1.8,H=1.45,color='#33506e',metal=.5,cowl=1.4,wt=2.15,rt=3.15,rb=3.85,prof=[(0,.6),(.14,.72),(.6,.85),(1.4,.97),(3.85,1.02),(4.75,.95)],bow=(.26,.16),cr=(.36,.3),gb=.85,gr=.67,doors=(1.6,2.6,3.45),lights=MH,tails=MT,trunkcut=(3.95,4.58,.78),wheels=(.92,3.6),creases=[(.45,.4,.55,1.3,.06,.02)])
v('v16','2000s sedan','Business',**S00)
S10=dict(L=4.85,W=1.85,H=1.46,color='#dddfe1',cowl=1.35,wt=2.2,rt=3.2,rb=4.1,prof=[(0,.62),(.14,.76),(.6,.9),(1.35,1.0),(4.1,1.07),(4.85,1.02)],bow=(.3,.18),cr=(.36,.3),wpts=[(0,.86),(.8,.98),(2.4,.97),(3.8,1.0),(4.85,.88)],gb=.86,gr=.65,wscurve=.22,rcurve=.2,doors=(1.6,2.65,3.6),lights=SH,tails=MT,trunkcut=(4.2,4.72,.76),wheels=(.93,3.75),creases=[(.4,.45,.58,1.25,.05,.03)],antenna='fin',sunroof=(2.3,2.75,.42))
v('v17','2010s sedan','Business',**S10)
v('v18','50s sedan','',L=5.2,W=1.95,H=1.58,color='#8fc3b4',roofcol='#efece2',cowl=1.75,wt=2.2,rt=3.25,rb=3.75,prof=[(0,.8),(.14,.92),(.6,1.0),(1.75,1.06),(3.7,1.06),(5.2,.96)],bow=(.1,.1),cr=(.22,.18),gb=.80,gr=.66,shoulder=.16,crown=.0,wscurve=.26,rcurve=.24,doors=(1.9,2.8,3.6),lights=[([(.72,.12),(.92,.12),(.92,.3),(.72,.3)],'#d9d9d9',0)],tails=[([(.84,-.08),(.97,-.08),(.97,-.45),(.88,-.5)],'#a00a0c',.1)],bump=('chrome','chrome'),bumpd=(.2,.2),creases=[(.88,.3,.90,5.0,.05,.07),(-.02,.3,-.02,1.6,.04,.05)],trunkcut=(3.9,4.95,.72),wheels=(.95,3.95),edgetrim=1,mirrors='chrome',seat='#d9cfb8')
v('v19','70s sedan','',L=5.6,W=2.02,H=1.4,color='#7a6a2c',roofcol='vinyl',cowl=1.95,wt=2.5,rt=3.65,rb=4.15,prof=[(0,.8),(.14,.9),(.6,.95),(1.95,1.0),(4.1,1.0),(5.6,.93)],bow=(.06,.05),cr=(.1,.09),gb=.82,gr=.68,shoulder=.09,crown=.03,wscurve=.12,rcurve=.06,doors=(2.1,3.05,3.95),lights=OH,tails=OT,bump=('chrome','chrome'),bumpd=(.2,.2),creases=[(.90,.3,.92,5.3,.03,.03),(.22,.4,.26,1.85,.04,.025)],trunkcut=(4.3,5.35,.78),wheels=(1.05,4.15),edgetrim=1,mirrors='chrome',seat='#5a3d28')
v('v20','80s compact sedan','',L=4.25,W=1.65,H=1.38,color='#9c2f2a',cowl=1.3,wt=1.85,rt=2.85,rb=3.3,prof=[(0,.68),(.12,.8),(.6,.88),(1.3,.95),(3.3,.96),(4.25,.93)],bow=(.06,.04),cr=(.12,.10),gb=.86,gr=.72,shoulder=.08,crown=.03,wscurve=.1,rcurve=.06,doors=(1.4,2.3,3.0),lights=OH,tails=OT,bump=('black','black'),bumpd=(.15,.15),trunkcut=(3.4,4.08,.80),wheels=(.8,3.2),mirrors='black',dirt=.25,seat='#75685a')
S20L=dict(L=5.2,W=1.92,H=1.48,color='#15171c',metal=.4,cowl=1.6,wt=2.4,rt=3.4,rb=4.35,prof=[(0,.68),(.14,.82),(.6,.96),(1.6,1.05),(4.3,1.08),(5.2,1.0)],bow=(.24,.18),cr=(.34,.32),gb=.85,gr=.64,wscurve=.22,rcurve=.2,doors=(1.8,2.9,3.9),lights=SH,tails=ST,trunkcut=(4.45,5.05,.74),wheels=(.98,4.1),edgetrim=1,seat='#8a5a36',sunroof=(2.5,3.3,.50),creases=[(.36,.45,.48,1.5,.05,.03)],antenna='fin')
v('v21','20s luxury sedan','',**S20L)
S20S=dict(L=4.75,W=1.9,H=1.42,color='#1f5fae',metal=.4,cowl=1.4,wt=2.2,rt=3.0,rb=4.05,prof=[(0,.62),(.14,.76),(.6,.92),(1.4,1.0),(4.0,1.07),(4.75,1.02)],bow=(.28,.16),cr=(.34,.28),wpts=[(0,.86),(.85,.99),(2.3,.95),(3.7,1.0),(4.75,.90)],gb=.84,gr=.62,wscurve=.24,rcurve=.2,doors=(1.65,2.65,3.6),lights=SH,tails=ST,wheels=(.92,3.75),creases=[(.3,.5,.45,1.3,.05,.04),(.62,.6,.7,1.3,.04,.025)],vents=[([(.34,.95),(.48,.98),(.48,1.16),(.36,1.12)],'black')],roofcol='#0d0e10',mirrors='black',spoiler=(4.62,1.09,.8,.16,'carbon'),antenna='fin',seat='#1c1c1e',trunkcut=(4.12,4.62,.72))
v('v22','2020s sporty sedan','',**S20S)
def coupe(b,**k):
    d=dict(b); d.update(k); return d
v('v23','2000s coupe','From the 2000s sedan',**coupe(S00,L=4.6,H=1.38,color='#a11f24',doors=(1.6,3.0),wt=2.2,rt=2.85,rb=3.8,trunkcut=(3.88,4.44,.76),wheels=(.92,3.5)))
v('v24','2010s coupe','From the 2010s sedan',**coupe(S10,L=4.7,H=1.38,color='#4a4d52',metal=.6,doors=(1.6,3.1),wt=2.25,rt=2.9,rb=4.0,trunkcut=(4.08,4.58,.74),wheels=(.93,3.65)))
d=dict(V['v20'][2]); d.update(L=4.15,H=1.32,color='#c9b36a',doors=(1.4,2.7),rt=2.5,rb=3.25,trunkcut=(3.32,4.0,.78),wheels=(.8,3.1)); v('v25','80s compact coupe','From the 80s compact',**d)
v('v26','20s luxury coupe','From the 20s luxury sedan',**coupe(S20L,L=5.0,H=1.39,color='#5b1420',doors=(1.8,3.25),wt=2.45,rt=3.05,rb=4.2,trunkcut=(4.28,4.86,.72),wheels=(.98,3.9),sunroof=None))
v('v27','2020s sporty coupe','From the 2020s sporty sedan',**coupe(S20S,L=4.6,H=1.34,color='#e6c229',metal=0,doors=(1.65,3.05),wt=2.25,rt=2.8,rb=3.9,trunkcut=(3.96,4.48,.70),wheels=(.92,3.6)))
# ---- SUVs
SU0=dict(L=5.2,W=2.02,H=1.92,color='#2d3238',metal=.4,cowl=1.35,wt=2.0,rt=4.75,rb=5.05,prof=[(0,.78),(.14,.96),(.6,1.1),(1.35,1.2),(5.0,1.2),(5.2,1.1)],bow=(.18,.08),cr=(.28,.18),gb=.90,gr=.73,wscurve=.16,rcurve=.08,doors=(1.55,2.6,3.6),lights=MH,tails=[([(.84,-.05),(.99,-.07),(.99,-.3),(.88,-.22)],'#a00a0c',.1)],wheels=(1.0,4.0),rows=3,rails=True,bump=('body','body'),bumpd=(.16,.12),creases=[(.42,.4,.5,1.25,.06,.03)],bp=(2.65,3.65))
v('v28','2000s big 3-row SUV','Business',**SU0)
SU1=dict(L=4.6,W=1.86,H=1.68,color='#8e2323',metal=.3,cowl=1.2,wt=1.95,rt=4.0,rb=4.42,prof=[(0,.74),(.14,.9),(.6,1.05),(1.2,1.13),(4.4,1.16),(4.6,1.08)],bow=(.26,.12),cr=(.34,.24),gb=.89,gr=.69,wscurve=.2,rcurve=.12,doors=(1.4,2.45,3.4),lights=MH,tails=MT,wheels=(.9,3.55),rows=2,rails='black',creases=[(.45,.4,.56,1.1,.05,.025)],bp=(2.5,3.45),antenna='fin')
v('v29','10s compact SUV','Business',**SU1)
v('v30','20s luxury SUV','',L=5.0,W=2.0,H=1.75,color='#ece9e2',cowl=1.3,wt=2.05,rt=4.35,rb=4.82,prof=[(0,.78),(.14,.95),(.6,1.1),(1.3,1.2),(4.8,1.22),(5.0,1.12)],bow=(.22,.1),cr=(.3,.2),gb=.88,gr=.70,roofcol='#0d0e10',wscurve=.18,rcurve=.1,doors=(1.55,2.65,3.7),lights=SH,tails=ST,wheels=(1.0,3.95),rows=2,sunroof=(2.2,4.0,.52),creases=[(.38,.4,.5,1.2,.05,.03)],antenna='fin',seat='#9a6a42',bp=(2.7,3.75),edgetrim=1)
v('v31','90s big 3-row SUV','',L=5.55,W=2.0,H=1.88,color='#1e4a3c',cowl=1.5,wt=2.0,rt=5.2,rb=5.42,prof=[(0,.82),(.14,1.0),(.6,1.08),(1.5,1.15),(5.4,1.15),(5.55,1.1)],bow=(.08,.03),cr=(.16,.10),gb=.88,gr=.76,shoulder=.11,wscurve=.1,rcurve=.03,doors=(1.65,2.75,3.8),lights=OH,tails=[([(.88,-.04),(.99,-.04),(.99,-.2),(.9,-.2)],'#8a0a0c',.05)],bump=('chrome','chrome'),bumpd=(.18,.17),wheels=(1.0,4.3),rows=3,rails=True,creases=[(.4,.3,.42,1.4,.06,.02)],stripes=('#b8a67a',.86,.94),bp=(2.8,3.85),mirrors='black')
v('v32','70s luxury SUV','',L=4.7,W=1.88,H=1.8,color='#c9bd9c',cowl=1.4,wt=1.75,rt=4.35,rb=4.55,prof=[(0,.85),(.12,1.02),(.6,1.08),(1.4,1.12),(4.5,1.1),(4.7,1.05)],bow=(.03,.02),cr=(.09,.08),gb=.87,gr=.76,shoulder=.07,crown=.02,wscurve=.06,rcurve=.03,doors=(1.5,2.55,3.4),lights=OH,tails=OT,bump=('chrome','chrome'),bumpd=(.15,.15),wheels=(.85,3.55),rows=2,creases=[(.84,.2,.84,1.4,.03,.03)],bp=(2.6,3.45),mirrors='chrome',seat='#6b4a2f',roofcol='#ece6d6',rack=1)
# ---- vans
VN=dict(gb=.96,gr=.84,shoulder=.10,crown=.03,wscurve=.14,rcurve=.02,trunkcut=None,rearglass=True,mirrors='black',rows=1)
v('v33','90s van','Business',**{**VN,**dict(L=5.6,W=2.0,H=2.05,color='#e6e4de',cowl=.95,wt=1.55,rt=5.45,rb=5.55,prof=[(0,.8),(.14,1.0),(.95,1.18),(5.6,1.2)],bow=(.10,.03),cr=(.18,.10),doors=(1.1,2.2),hoodcut=(.2,.86,.8),lights=OH,tails=OT,bump=('black','black'),bumpd=(.15,.13),wheels=(1.0,4.4),sideglass=False,roofribs=.0,rust=.25,dirt=.35)})
v('v34','90s passenger van','Business',**{**VN,**dict(L=5.6,W=2.0,H=2.05,color='#5b7fa3',cowl=.95,wt=1.55,rt=5.45,rb=5.55,prof=[(0,.8),(.14,1.0),(.95,1.18),(5.6,1.2)],bow=(.10,.03),cr=(.18,.10),doors=(1.1,2.2,3.4),hoodcut=(.2,.86,.8),lights=OH,tails=OT,bump=('chrome','chrome'),bumpd=(.15,.13),wheels=(1.0,4.4),bp=(2.25,3.35,4.45),stripes=('#dfe3e6',.80,.835),rows=4)})
V20=dict(VN,L=5.95,W=2.06,H=2.7,color='#e2e2e0',cowl=.75,wt=1.75,rt=5.75,rb=5.9,prof=[(0,.8),(.14,1.0),(.75,1.22),(5.95,1.3)],bow=(.24,.03),cr=(.3,.12),gr=.80,doors=(1.0,2.1),hoodcut=(.28,.68,.74),lights=MH,tails=[([(.9,-.03),(.99,-.03),(.99,-.12),(.92,-.12)],'#a00a0c',.1)],bump=('black','black'),bumpd=(.18,.12),wheels=(1.05,4.7),sideglass=False,wscurve=.2)
v('v35','20s van','Business',**V20)
v('v36','20s passenger van','Business',**{**V20,**dict(color='#3b3f45',metal=.5,sideglass=True,bp=(2.15,3.3,4.5),rows=4,doors=(1.0,2.1,3.3))})
def ribs(L,oy,W,z,n,m,w=.03): 
    for i in range(n): box(0,oy+L/2-(i+.5)*L/n,z,W,w,.015,m,.005)
def roofkit(id):
    if id in('v33',): ribs(3.4,-.95,1.55,2.035,7,paint('#e6e4de'))
    if id=='v34': ribs(3.4,-.95,1.55,2.035,7,paint('#5b7fa3')); box(0,-.2,2.05,.62,.62,.14,mat('#e8e8e6',.5),.05)
    if id in('v35','v36'): ribs(3.7,-.95,1.45,2.685,6,paint('#e2e2e0' if id=='v35' else '#3b3f45'))
    if id=='v36': box(0,-1.6,2.7,1.2,.95,.16,mat('#e2e2e0',.5),.06); cyl(-.3,-1.6,2.86,.2,.02,black()); cyl(.3,-1.6,2.86,.2,.02,black())
    if id=='v03':
        bk=black(); [tube([[sx*.72,-.95,1.1],[sx*.62,-1.1,1.85],[sx*.62,-1.2,1.85]],.03,bk) for sx in(-1,1)]; tube([[-.62,-1.12,1.86],[.62,-1.12,1.86]],.03,bk); box(0,.63,1.9,1.1,.09,.08,bk,.02)
        for i in range(8): box(-.47+i*.134,.68,1.915,.1,.04,.05,lamp('#fff6e0',.3),.01)
        o=[tube(np.stack([.2*np.cos(a)*1.45,-1.75+.2*np.sin(a)*1.45,0*a+1.0],-1),.11,rubber(),16,True) for a in[np.linspace(0,2*np.pi,40)[:-1]]]; cyl(0,-1.75,.95,.2,.06,steel()); tube([[1.0,.95,1.1],[.93,.85,1.6],[.80,.65,1.95]],.045,bk)
    if id=='v01':
        box(.35,-1.75,.72,.5,.38,.3,tex('rough_wood',.7),.01,rot=14); o=ring(-.32,-1.95,.80,.24,.1,rubber()); cyl(-.32,-1.95,.74,.15,.05,mat('#6b5a4c',.8,.4)); tube([[-.6,-1.2,.78],[.1,-1.3,.8],[.6,-1.15,.8]],.03,mat('#a08a60',.9))
    if id=='v02': box(0,-.98,1.12,1.62,.46,.22,tex('metal_plate',.5,metal=.9,rough=.35),.03)
    if id=='v04': box(0,-1.72,1.09,1.42,1.36,.03,mat('#19191a',.7,bump=.15,bscale=150),.02); [box(0,-1.72+k*.42,1.12,1.42,.02,.01,black(),.0) for k in(-1,0,1)]
    if id=='v32':
        for i in range(6): tube([[-.5+i*.2,-1.7,1.86],[-.5+i*.2,.2,1.86]],.012,chrome())
        for y in(-1.7,-.75,.2): tube([[-.62,y,1.85],[.62,y,1.85]],.014,chrome())
def simple(id):
    t,s,k=V[id]; k=dict(k); L=k['L'];W=k['W']
    if k.pop('rack',None): pass
    gnd={'v01':'dirt','v03':'gravel','v32':'gravel','v31':'pave','v30':'pave','v21':'pave','v26':'pave','v05':'newroad','v06':'newroad','v08':'newroad','v18':'concrete','v14':'concrete','v12':'concrete','v09':'concrete','v10':'concrete','v07':'pave'}.get(id,'asphalt')
    @reg(id,t,'cars',max(W+1.7,(L+.9)*.62),L+.9,gnd,sub=s,cx=.15,cy=-.12)
    def f():
        car(**k); roofkit(id)
for i in V: simple(i)
# ---- police
def lightbar(y,z,w=1.15):
    box(0,y,z,w,.28,.07,mat('#141416',.4),.03)
    for i in range(6):
        x=-w/2+w/12+i*w/6; c='#c00008' if i<3 else '#0828d8'; box(x,y,z+.05,w/6-.025,.24,.06,mat(c,.12,0,1,.18),.02)
def police(id,t,base,k2,zr,yb,white='doors',ink='#e8e8ea'):
    k=dict(base); k.update(dict(color='#0d0e10',metal=0,sunroof=None,rails=False,edgetrim=None,mirrors='black',stripes=None,roofcol=None)); k.update(k2)
    def cut(B):
        d=k['doors']; T,A=B.T,B.A; hw=B.W/2; notg=(1-B.F['glass'])*(B.F['col'].sum(-1)<.08)*(B.F['coat']>.9)
        m=aa(np.minimum(T-d[0],d[-1]-T)); B.put(m*notg,'#eceded',.28,0,1)
        for y in d: B.line(np.where((A>k['gb']*hw-.01),np.abs(T-y),9))
    k['cut']=cut; L=k['L'];W=k['W']
    @reg(id,t,'cars',max(W+1.7,(L+.9)*.62),L+.9,'asphalt',sub='Police version',cx=.15,cy=-.12)
    def f():
        B,Y,b=car(**k); lightbar(Y(yb),zr-.02); text('POLICE',.27,0,Y(yb+.32),zr+.005,mat('#101114',.4),.002)
        text('27',.32,0,Y(yb+.60),zr+.0,mat('#101114',.4),.004); 
        for sx in(-1,1): tube([[sx*.55,Y(.0)-.05,.45],[sx*.55,Y(0)+.02,.8]],.03,black())
        tube([[-.62,Y(0)+.02,.62],[.62,Y(0)+.02,.62]],.03,black()); cyl(.35,Y(yb+.6),zr-.03,.02,.35,black())
police('v37','90s police sedan',S90,{},1.44,2.62)
police('v38','2000s police sedan',S00,{},1.45,2.38)
police('v39','2010s police sedan',S10,{},1.46,2.45)
police('v40','2000s police SUV',SU0,{},1.92,2.35)
police('v41','10s police compact SUV',SU1,{},1.68,2.3)
if __name__=='__main__': main()
