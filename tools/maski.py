# Maski: rzeźba (SDF) i malowanie. python maski.py [nazwy...] maluje atlas assets/t/maski
from ppl import *
W_='#e9e4d8';BK='#07070a';GO='#d8a850'
ZR=lambda a:rot((0,0,1),a)
# ================= rzeźba =================
def larwa(s,c,lip,y=0.):
    """twarz: łuki brwiowe, nos ze skrzydełkami, kości policzkowe, usta, broda"""
    s.cap((.010,.021+y,.0475),(.058,.0165+y,.026),.0075,.0045,c,.012).cap((0,.012+y,.046),(0,-.040+y,.0665),.0058,.0108,c,.012).ell((.0105,-.0435+y,.0575),(.0070,.0062,.0085),c,.005).ell((.046,-.034+y,.029),(.024,.014,.018),c,.02)
    if lip: s.ell((.0075,-.0735+y,.0545),(.0115,.0050,.0085),lip,.004).ell((0,-.0845+y,.0525),(.0150,.0064,.0085),lip,.004).ell((0,-.0790+y,.0665),(.0205,.0013,.0075),'#1a0a08',.002,op=-1)
    return s.ell((0,-.112+y,.040),(.0165,.0130,.0135),c,.012)
def eyes(s,w=.0205,h=.0095,x=.0335,y=-.0005,a=-.12,k=.003,z=.062,d=.030): return s.ell((x,y,z),(w,h,d),BK,k,R=ZR(a),op=-1)
def m_volto(k='a'):
    if k=='b':   # bauta: bez ust, wysunięta szczęka
        s=S().ell((0,-.018,-.020),(.080,.104,.078),W_).cap((.012,.0235,.0500),(.062,.0165,.026),.0105,.0050,W_,.010).cap((0,.014,.048),(0,-.046,.0760),.0062,.0118,W_,.009).ell((.0115,-.0485,.063),(.0075,.0062,.0095),W_,.004).ell((.052,-.028,.026),(.024,.012,.018),W_,.016)
        # dolna część wystaje jak dziób łodzi: szeroka, z ostrą krawędzią u góry i u dołu
        s.box((0,-.103,.030),(.050,.043,.046),.016,W_,.016,R=rot((1,0,0),-.30)).cap((0,-.066,.082),(0,-.142,.112),.0045,.0065,W_,.022).cap((.004,-.066,.080),(.052,-.060,.040),.0042,.0035,W_,.010).ell((.066,-.110,.060),(.022,.040,.045),W_,.020,op=-1);eyes(s,.0225,.0088,a=-.10);s.ell((0,-.212,.05),(.13,.060,.14),W_,.003,op=-1)
        return MM('volto_b',s,(-.1,-.170,-.05),(.1,.1,.125),.0027,1900,'F',-.05,1.9)
    s=larwa(S().ell((0,-.030,-.020),(.078,.112,.076),W_),W_,'#8d2a22' if k=='a' else '#7a5a50');eyes(s,a=-.12 if k=='a' else .16)
    return MM('volto_'+k,s,(-.1,-.16,-.05),(.1,.1,.1),.0026,1700,'F',-.05,1.9)
def m_domino(k='b'):
    c={'b':'#1a1216','c':'#e9dfc8','t':'#0f6a62','s':'#c9d2e2'}[k];s=S().ell((0,-.020,-.017),(.0835,.106,.079),c).cap((.010,.021,.0495),(.060,.0175,.028),.0075,.0050,c,.012).cap((0,.010,.052),(0,-.036,.0685),.0068,.0125,c,.012).ell((.0335,.000,.046),(.0275,.0165,.0235),c,.004)
    s.ell((0,.262,0),(.34,.205,.34),c,.003,op=-1).ell((.047,.122,.02),(.040,.084,.22),c,.004,op=-1).ell((0,-.108,.05),(.066,.074,.11),c,.003,op=-1).ell((.092,-.090,.0),(.052,.070,.12),c,.003,op=-1);eyes(s,.0205,.0102,a=-.16)
    return MM('domino_'+k,s,(-.12,-.06,-.045),(.12,.075,.1),.0026,1300,'P')
def m_stork():
    s=S().ell((0,-.012,-.050),(.098,.130,.112),'#141216').ell((0,-.13,-.04),(.085,.05,.085),'#141216',.04).cap((0,-.020,.030),(0,-.028,.075),.046,.036,'#2a1512',.012).ell((.040,.006,.046),(.030,.030,.022),'#b98a3a',.003).ell((.040,.006,.066),(.0225,.0225,.012),'#1c0b06',.001,op=0).ell((.040,.006,.074),(.0215,.0215,.010),'#1c0b06',.002,op=-1)
    b=S().cur([(0,-.022,.045),(0,-.032,.14),(0,-.052,.26),(0,-.082,.43)],[.036,.026,.017,.005],'#a82a16',.015).ell((0,-.045,.20),(.05,.0016,.26),'#1a0806',.002,op=-1,R=rot((1,0,0),.13)).cap((0,-.024,.052),(0,-.026,.070),.0385,.0345,'#b98a3a',.002)
    return [MM('stork',s,(-.13,-.2,-.18),(.13,.14,.10),.0042,1700,'F',-.05),MM('dziob_b',b,(-.05,-.10,.045),(.05,.03,.45),.0032,900,'S')]
def horn(s,a,c='#4a3b2c',r=.024,turn=1.35,R=.085,n=11,back=-.6):
    P=[];q=A(*a);d=nz(A(.35,.9,-.25));ax=nz(A(-.75,.1,-.65))
    for i in range(n): P.append(tuple(q));q=q+d*R*turn*.30;d=rot(ax,-turn*2.1/n*2.2)@d;d=nz(d+A(.10,0,0))
    return s.cur(P,[r*(1-.82*i/(n-1))+(.0022 if i%2 else 0) for i in range(n)],c,.004)
def m_goat():
    s=S().ell((0,.0,-.045),(.083,.118,.108),'#6b5a48').cap((0,-.012,.03),(0,-.090,.135),.056,.036,'#6b5a48',.03).ell((0,-.095,.160),(.028,.020,.022),'#8a7763',.015).ell((.010,-.088,.181),(.006,.005,.006),'#1a0e0a',.003,op=-1).ell((0,-.114,.155),(.034,.0030,.050),'#1a0e0a',.002,op=-1).cap((0,-.125,.125),(0,-.25,.110),.026,.003,'#8d7c66',.015).cap((.078,.018,-.035),(.168,-.012,-.030),.021,.007,'#5d4d3d',.012).ell((.052,.026,.036),(.026,.010,.020),'#5a4a3a',.012).ell((.050,.012,.045),(.022,.0145,.015),'#d8a21c',.003).ell((.053,.012,.058),(.0125,.0036,.010),BK,.001,op=0).ell((0,.075,.035),(.03,.04,.03),'#8d7c66',.02);horn(s,(.036,.088,-.012));return MM('goat',s,(-.30,-.27,-.2),(.30,.36,.22),.0056,3000,'F',-.045)
def m_bear():
    s=S().ell((0,.008,-.045),(.128,.138,.128),'#4a301d').ell((0,-.045,.085),(.055,.047,.062),'#7a5636',.03).ell((0,-.018,.140),(.020,.014,.013),'#0c0908',.004).ell((.009,-.021,.151),(.0045,.004,.006),'#020202',.002,op=-1).ell((.092,.118,-.035),(.040,.040,.020),'#4a301d',.015).ell((.092,.116,-.020),(.024,.024,.012),'#8a5a40',.004,op=0).ell((0,-.112,.072),(.044,.024,.060),'#7a5636',.02).ell((0,-.089,.112),(.039,.0135,.050),'#5a1210',.004,op=-1).ell((.048,.044,.076),(.026,.010,.018),'#3a2414',.012).ell((.046,.028,.078),(.0125,.0115,.011),'#b01a0c',.003).ell((.046,.028,.088),(.005,.005,.006),BK,.001,op=0).ell((.075,-.05,.02),(.05,.05,.05),'#4a301d',.03)
    for x in(.012,.026): s.cap((x,-.076,.139-x*.55),(x,-.095,.141-x*.55),.0050 if x<.02 else .0072,.001,'#e6dcc0',.001).cap((x+.004,-.103,.126-x*.6),(x+.004,-.086,.129-x*.6),.0046,.001,'#e6dcc0',.001)
    return MM('bear',s,(-.16,-.17,-.2),(.16,.19,.18),.0044,2500,'F',-.045)
def m_crow():
    s=S().ell((0,.0,-.048),(.082,.114,.104),'#101218').cap((0,-.004,.030),(0,-.008,.055),.040,.034,'#23242a',.014).ell((.044,.026,.030),(.028,.009,.020),'#14161e',.010).ell((.042,.010,.042),(.0175,.0175,.0125),'#c9ccd2',.003).ell((.043,.010,.054),(.0105,.0105,.008),BK,.001,op=0)
    for i in range(5): s.cap((.018*i,.095-.012*i,-.05-.012*i),(.03*i+.012,.185-.03*i,-.12-.02*i),.014,.002,'#171a24',.008)
    b=S().cur([(0,-.004,.040),(0,-.012,.105),(0,-.030,.165),(0,-.062,.205)],[.036,.027,.015,.004],'#23242a',.014).ell((0,-.034,.13),(.040,.0018,.12),'#050506',.002,op=-1,R=rot((1,0,0),.22))
    return [MM('crow',s,(-.2,-.14,-.26),(.2,.22,.24),.0046,1700,'F',-.048),MM('dziob_k',b,(-.05,-.08,.045),(.05,.04,.22),.0030,700,'S')]
def m_moon():
    c='#d9dde2';s=S().ell((0,.005,.018),(.165,.165,.034),c).cap((.012,.040,.046),(.066,.034,.040),.010,.006,c,.014).cap((0,.020,.048),(0,-.050,.070),.0085,.0165,c,.014).ell((.0135,-.052,.060),(.009,.007,.009),c,.006).ell((.046,.012,.050),(.031,.0125,.0125),'#b6bcc6',.008).ell((.046,.0065,.066),(.026,.0030,.014),'#0c0e14',.002,op=-1).ell((.011,-.084,.051),(.017,.0062,.0100),'#8f6a70',.005).ell((0,-.0945,.050),(.020,.0070,.0100),'#8f6a70',.005).ell((0,-.0892,.064),(.027,.0014,.010),'#1a1014',.002,op=-1).ell((.064,-.050,.040),(.032,.027,.016),c,.02).ell((0,-.122,.044),(.022,.014,.014),c,.012)
    for x,y,r in((.098,.088,.018),(-.105,.056,.024),(-.060,-.118,.014),(.118,-.030,.012),(.030,.128,.013),(-.040,.105,.009),(.088,-.100,.010),(-.130,-.030,.012)): s.ell((x,y,.052+.0*r),(r*1.35,r*1.35,.008),c,.006,sym=False).ell((x,y,.060),(r,r,.012),'#a9b0ba',.004,op=-1,sym=False)
    s.cur([(.164*math.sin(a),.005+.164*math.cos(a),.020) for a in np.linspace(0,PI,17)],[.0072]*17,'#d8b060',.002);return MM('moon',s,(-.19,-.18,-.04),(.19,.19,.1),.0036,2600,'P')
def m_cat():
    s=S().ell((0,.0,-.045),(.090,.112,.106),'#121216').ell((.024,-.052,.052),(.032,.026,.028),'#d9d4c8',.012).ell((0,-.082,.040),(.030,.024,.026),'#d9d4c8',.015).cap((0,.010,.048),(0,-.028,.070),.012,.009,'#121216',.012).ell((0,-.032,.080),(.009,.0065,.007),'#c97a78',.003).ell((0,-.052,.085),(.0012,.014,.012),'#1a1012',.001,op=-1).ell((.017,-.066,.080),(.018,.0014,.012),'#1a1012',.001,op=-1,R=ZR(.35)).cap((.052,.080,-.025),(.080,.172,-.035),.036,.003,'#121216',.012,fl=((0,0,1),2.2)).cap((.055,.085,-.012),(.077,.150,-.020),.020,.002,'#8d4a4c',.002,fl=((0,0,1),2.6)).cap((.018,.026,.052),(.062,.036,.030),.007,.005,'#121216',.008).ell((.040,.012,.046),(.0235,.0155,.0135),'#a9c22c',.003).ell((.041,.012,.060),(.0036,.0130,.010),BK,.001,op=0);return MM('cat',s,(-.13,-.13,-.17),(.13,.19,.11),.0038,2200,'F',-.045)
def m_fox():
    s=S().ell((0,.0,-.045),(.090,.112,.106),'#b0521a').cap((0,-.022,.035),(0,-.058,.150),.046,.015,'#b0521a',.025).ell((.030,-.075,.060),(.040,.030,.060),'#e8dcc6',.012,op=0).ell((0,-.052,.166),(.012,.010,.010),'#0c0a0a',.004).ell((0,-.072,.125),(.032,.0016,.060),'#1a0a08',.002,op=-1,R=rot((1,0,0),-.30)).cap((.054,.080,-.025),(.088,.190,-.040),.038,.003,'#b0521a',.012,fl=((0,0,1),2.2)).ell((.090,.185,-.04),(.02,.035,.03),'#1a0f0a',.008,op=0).cap((.058,.090,-.010),(.083,.158,-.022),.020,.002,'#e8dcc6',.002,fl=((0,0,1),2.6)).cap((.020,.026,.050),(.064,.034,.026),.007,.005,'#a04816',.008).ell((.042,.010,.045),(.0205,.0120,.0125),'#d08a1c',.003).ell((.044,.010,.058),(.0050,.0100,.010),BK,.001,op=0);p=[MM('fox',s,(-.14,-.13,-.17),(.14,.21,.19),.0042,2300,'F',-.045)]
    p.append(tube([(.042+.029*math.cos(a),.010+.029*math.sin(a),.063) for a in np.linspace(0,2*PI,25)],.0026,6,C=Cc('#e0b050',.18)));return p
def m_owl():
    s=S().ell((0,.0,-.045),(.118,.130,.116),'#7a5a36').ell((.047,.006,.048),(.058,.064,.022),'#d8c49c',.008).ell((.047,.010,.064),(.034,.034,.013),'#5a3a1c',.004).ell((.047,.010,.071),(.0275,.0275,.012),'#e08a14',.002).ell((.047,.010,.083),(.0150,.0150,.006),BK,.001,op=0).cap((0,.010,.066),(0,-.045,.090),.014,.003,'#2a2018',.006).cap((.010,.052,.060),(.075,.082,.036),.012,.006,'#5a3f24',.010).cap((.055,.095,.010),(.120,.195,-.030),.026,.003,'#5a3f24',.015)
    return MM('owl',s,(-.17,-.15,-.18),(.17,.22,.11),.0044,2300,'F',-.045)
def m_swan():
    s=S().ell((0,.0,-.045),(.084,.114,.106),'#f1eee6').cur([(0,-.012,.040),(0,-.028,.085),(0,-.052,.145)],[.034,.024,.011],'#d97a1c',.012).ell((0,.012,.066),(.014,.014,.016),'#0a0a0c',.008).ell((.034,.006,.045),(.032,.0155,.03),'#0a0a0c',.004,op=0).ell((.040,.008,.052),(.0115,.0090,.012),'#0a0a0c',.002,op=-1).ell((0,-.045,.11),(.030,.0014,.07),'#2a0f06',.002,op=-1,R=rot((1,0,0),.38));return MM('swan',s,(-.11,-.13,-.17),(.11,.13,.17),.0038,1800,'F',-.045)
def m_butterfly():
    s=S().ell((.098,.062,.028),(.086,.066,.0075),'#2a5fc0',.004,R=ZR(.45)@rot((0,1,0),.35)).ell((.070,-.040,.030),(.050,.050,.0075),'#d8641c',.006,R=rot((0,1,0),.4)).cap((0,.052,.046),(0,-.045,.056),.0085,.0115,'#120c0a',.004).ell((.034,.004,.040),(.026,.016,.014),'#2a5fc0',.006).ell((.034,.003,.052),(.0195,.0105,.026),BK,.002,op=-1);p=[MM('butterfly',s,(-.2,-.11,-.05),(.2,.15,.08),.0036,2200,'P')]
    for g in(1,-1): p.append(tube([(g*.006,.05,.055),(g*.02,.10,.07),(g*.05,.145,.07),(g*.065,.150,.066),(g*.066,.140,.066)],.0022,5,C=Cc('#120c0a',.5)))
    return p
def m_death():
    s=S().ell((0,.040,-.045),(.088,.098,.108),'#d6ccb0').ell((.050,-.026,.028),(.026,.017,.032),'#d6ccb0',.02).cap((.016,.024,.052),(.056,.020,.034),.009,.006,'#d6ccb0',.010).cap((0,-.05,.035),(0,-.085,.040),.034,.030,'#d6ccb0',.02).ell((0,-.112,.012),(.050,.024,.045),'#cabf9f',.012).ell((.035,.000,.058),(.0235,.0225,.040),'#0a0706',.006,op=-1).ell((0,-.036,.072),(.0105,.016,.032),'#0a0706',.004,op=-1).ell((.056,-.062,.020),(.020,.018,.030),'#8a7a5a',.012,op=-1).ell((0,-.088,.068),(.040,.0020,.045),'#1a120c',.002,op=-1)
    for i in range(6): s.ell((.0072*i+.0036,-.088,.076),(.0009,.0125,.022),'#3a2c1e',.0015,op=-1)
    return MM('death',s,(-.11,-.15,-.17),(.11,.15,.1),.0034,2300,'F',-.045)
def m_sun():
    g='#e2a83a';s=S().ell((0,-.004,.020),(.124,.130,.038),g).cap((.010,.032,.054),(.066,.026,.042),.0095,.0055,g,.012).cap((0,.020,.054),(0,-.046,.080),.0080,.0160,g,.012).ell((.0145,-.049,.068),(.0095,.0075,.0100),g,.006).ell((.060,-.042,.044),(.031,.026,.018),g,.018).ell((.0115,-.0775,.0590),(.0175,.0062,.0105),g,.005).ell((0,-.0890,.0575),(.0205,.0076,.0105),g,.005).ell((0,-.0832,.0735),(.0285,.0015,.0110),'#2a1404',.002,op=-1).ell((0,-.112,.050),(.021,.017,.016),g,.012).ell((.040,.004,.0745),(.0225,.0090,.034),'#080402',.003,op=-1,R=ZR(-.08))
    for i in range(24):
        a=i*2*PI/24+PI/2;c,q=math.cos(a),math.sin(a);lg=i%2==0;l=.232 if i%4==0 else .206 if lg else .182;w=0 if lg else .013;s.cur([(c*.104,q*.110-.004,.018),(c*.140+q*w,q*.146-c*w-.004,.0185),(c*(.140+l)*.5-q*w,q*(.146+l)*.5+c*w-.004,.0165),(c*l,q*l-.004,.012)],[.0185 if lg else .0135,.0145 if lg else .0115,.0095 if lg else .0080,.0012],g,.004,sym=False)
    return MM('sun',s,(-.25,-.26,-.03),(.25,.25,.12),.0036,5600,'P')
def m_hare():
    s=S().ell((0,-.012,.034),(.076,.090,.020),'#e8e3d6').cap((.028,.062,.032),(.048,.225,.020),.024,.015,'#e8e3d6',.012,fl=((0,0,1),2.6)).cap((.030,.080,.041),(.046,.205,.030),.012,.007,'#d98f8f',.002,fl=((0,0,1),3.)).ell((.022,-.040,.044),(.022,.017,.012),'#e8e3d6',.010).ell((0,-.030,.058),(.0105,.0075,.0065),'#d06a72',.003).ell((.030,.004,.056),(.0165,.0120,.022),BK,.003,op=-1).ell((0,-.048,.062),(.0012,.012,.012),'#5a4038',.001,op=-1).ell((.012,-.0585,.058),(.013,.0011,.012),'#5a4038',.001,op=-1,R=ZR(.30))
    return MM('hare',s,(-.10,-.12,0),(.10,.26,.075),.0032,2000,'P')
def m_star():
    c='#f0e6c4';s=S().ell((0,-.020,-.006),(.074,.100,.060),c)
    s.cap((.010,.016,.041),(.050,.0125,.024),.0055,.0035,c,.010).cap((0,.008,.040),(0,-.038,.0585),.0052,.0098,c,.010).ell((.009,-.0405,.051),(.0060,.0052,.0072),c,.005).ell((.040,-.036,.030),(.022,.016,.016),c,.016).ell((.0062,-.0675,.0475),(.0095,.0040,.0072),'#b0645c',.004).ell((0,-.0768,.0460),(.0125,.0052,.0072),'#b0645c',.004).ell((0,-.0720,.0580),(.0165,.0011,.0065),'#2a1210',.0015,op=-1).ell((0,-.100,.034),(.0150,.0110,.0115),c,.010).ell((.032,.000,.052),(.0185,.0062,.0240),BK,.002,op=-1)
    for i in range(8): a=i*PI/4+PI/2;l=.235 if i%2==0 else .165;q=(math.cos(a),math.sin(a));s.cur([(q[0]*.06,q[1]*.07-.01,.012),(q[0]*l*.72,q[1]*l*.72-.01,.012),(q[0]*l,q[1]*l-.01,.010)],[.036,.016,.002],'#e2b85a',.005,sym=False)
    return MM('star',s,(-.25,-.27,-.05),(.25,.25,.09),.0038,2600,'P')
OCZY=(.079,.034,.066)   # żar w oczodole (układ łba)
def m_turon():
    """łeb jak czaszka wołu, wycięty z drewna i pobielony: głębokie oczodoły, szpara nosowa, długie krzywe zęby; żuchwa osobno"""
    W='#b3a68c';GU='#4a2a20';TT='#cdbb8e';BK_='#100a07';q=np.random.default_rng(11)
    # puszka mózgowa, długi wąski pysk, kości nosowe, łuki brwiowe zbiegające się ku środkowi
    s=S().ell((0,.034,-.075),(.120,.112,.150),W).cap((0,.012,.0),(0,-.052,.395),.094,.044,W,.055).cap((.017,.076,.07),(.012,.004,.385),.027,.015,W,.022).ell((0,.112,.020),(.082,.040,.080),W,.040)
    s.cur([(.016,.074,.176),(.040,.090,.138),(.084,.106,.082),(.122,.098,.024),(.134,.060,-.004),(.133,.018,.018),(.121,-.016,.060),(.092,-.036,.130),(.056,-.052,.220)],[.012,.021,.0225,.0190,.0155,.0140,.0165,.0145,.0085],W,.024).cap((.052,-.066,.080),(.030,-.076,.400),.024,.017,GU,.016)
    # zapadnięte skronie i policzki, oczodoły, wąski grzbiet między nimi
    s.ell((.128,-.070,.095),(.044,.044,.095),W,.022,op=-1).ell((.142,.052,-.090),(.034,.048,.062),W,.026,op=-1).ell((.092,.034,.092),(.0400,.0370,.060),BK_,.010,op=-1).ell((.076,.030,.052),(.031,.029,.042),BK_,.010,op=-1).ell((.038,.050,.170),(.017,.012,.070),W,.016,op=-1)
    # otwór nosowy: dwie szpary rozdzielone cienką przegrodą, na końcu dwa kościane wąsy
    s.ell((.0165,-.016,.372),(.0125,.0240,.066),BK_,.006,op=-1).cap((.020,-.060,.350),(.0115,-.078,.468),.0165,.0085,W,.010).ell((0,-.128,.225),(.037,.044,.210),BK_,.010,op=-1)
    # jedno długie pęknięcie przez czoło, ubytki, gwoździe
    s.cur([(.030,.150,-.110),(.016,.150,-.040),(.024,.140,.030),(.008,.118,.092),(.013,.092,.150),(.002,.066,.215)],[.0010,.0042,.0050,.0038,.0030,.0010],BK_,.002,op=-1,sym=False).cur([(.024,.140,.030),(.048,.132,.056),(.062,.110,.098)],[.0034,.0024,.0008],BK_,.002,op=-1,sym=False)
    s.ell((-.050,.128,-.055),(.021,.024,.026),BK_,.006,op=-1,sym=False).ell((-.031,-.004,.372),(.012,.013,.022),BK_,.005,op=-1,sym=False)
    for x,y,z in((.056,.118,.070),(.020,.062,.230),(.024,.034,.300)): s.ell((x,y,z),(.0072,.0072,.0072),'#3a322a',.001)
    # zęby: nierówne, długie, kły z przodu; jednego brakuje
    for g in(1,-1):
        s.cap((g*.0135,-.080,.446),(g*(.011+.004*(g>0)),-.128,.468),.0085,.0016,TT,.0015,sym=False).cap((g*.0265,-.074,.412),(g*.031,-.150,.430),.0118,.0014,TT,.0015,sym=False)
        for i in range(8):
            z=.376-.0365*i;
            if (g>0 and i==3) or (g<0 and i==5): continue
            l=(.047,.034,.055,.039,.048,.035,.030,.024)[i]*(.86+.3*q.random());x=.0345+.0033*i;s.cap((g*x,-.078,z),(g*(x+.006*(q.random()-.2)),-.080-l,z+.018*(q.random()-.35)),.0122-.0002*i,.0018+.0014*(i>4),TT,.0012,sym=False)
    # żuchwa: dwie gałęzie zbiegające się w dziób, między nimi pusto
    j=S().cur([(.092,.052,-.030),(.088,-.018,.004),(.073,-.050,.080),(.050,-.054,.220),(.028,-.050,.350),(.0125,-.040,.432)],[.018,.025,.024,.0195,.0165,.0125],W,.016).cap((0,-.046,.395),(0,-.034,.442),.017,.012,W,.012).cap((.066,-.030,.090),(.026,-.030,.370),.0125,.0110,GU,.010)
    j.ell((.080,-.012,.030),(.012,.030,.030),W,.014,op=-1)
    # ozór: wystrzępiony pas zaschniętej skóry
    j.cur([(0,-.030,.090),(.004,-.014,.210),(.010,-.012,.330),(.016,-.030,.425),(.020,-.078,.468),(.022,-.142,.474)],[.012,.013,.013,.012,.010,.0045],'#4e1410',.006,sym=False)
    for g in(1,-1):
        j.cap((g*.0125,-.036,.436),(g*.017,.014,.452),.0088,.0015,TT,.0015,sym=False).cap((g*.0275,-.034,.396),(g*.036,.036,.414),.0112,.0014,TT,.0015,sym=False)
        for i in range(7):
            z=.352-.0365*i
            if g>0 and i==5: continue
            l=(.042,.050,.034,.046,.036,.030,.024)[i]*(.86+.3*q.random());x=.0325+.0045*i;j.cap((g*x,-.032,z),(g*(x+.006*(q.random()-.2)),-.030+l,z+.016*(q.random()-.4)),.0118,.0018+.0014*(i>3),TT,.0012,sym=False)
    h=MM('turon',s,(-.17,-.175,-.25),(.17,.18,.50),.0056,4400,'F',.12,yc=-.02);k=MM('jaw',j,(-.13,-.165,-.07),(.13,.10,.50),.0050,2300,'F',.17,yc=-.035);return h,k
Cc=lambda h,r=.6:(*hexc(h),r)
def mask(B,p,t=(0,0,0),s=1.,tilt=0): L=p if isinstance(p,list) else [p];return [rigid(B,xf(q,rot((1,0,0),tilt),B.E+A(*t)*B.sc,B.sc*s),'Head') for q in L if q is not None]
MC.update(dziob_b=(1536,2560,512,256),dziob_k=(1536,2816,512,256));MC.pop('palec',None)
# ================= malowanie =================
_L={}
def vn(P,f,s=0,n=48):
    """szum przestrzenny 3D w punktach P (0..1)"""
    from scipy.ndimage import map_coordinates as mc
    if s not in _L: _L[s]=np.random.default_rng(1000+s).random((n,n,n)).astype('f4')
    q=np.asarray(P)*f;i=np.floor(q);u=q-i;u=u*u*(3-2*u);return mc(_L[s],[(i+u)[...,k].ravel()+17.3*k for k in range(3)],order=1,mode='grid-wrap').reshape(q.shape[:-1])
def fbm(P,f,s=0,o=4,g=.5):
    t=0;w=0;a=1.
    for k in range(o): t=t+a*vn(P,f*2**k,s+k);w+=a;a*=g
    return t/w
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mx=lambda a,b,k:a+(b-a)*np.asarray(k)[...,None]
H3=lambda h:np.array(hexc(h))
class Hit:
    """trafienia promieni w rzeźbę dla każdego piksela pola"""
    def __init__(o,nm):
        o.nm=nm;s,q=MREG[nm];x,y,w,h=MC[nm];o.s=s;o.q=q;o.w=w;o.h=h
        def rays(w,h):
            e=3.*w/MC[nm][2];u,v=np.meshgrid(np.arange(w)+.5,np.arange(h)+.5);U=np.clip((u-e)/(w-2*e),0,1);V=np.clip((v-e)/(h-2*e),0,1);yy=q['y1']-V*(q['y1']-q['y0'])
            if q['m']=='P': O=np.stack([q['x0']+U*(q['x1']-q['x0']),yy,np.full_like(U,q['z1'])],-1);D=np.zeros_like(O);D[...,2]=-1;return O,D,q['z1']-q['z0']
            if q['m']=='S': O=np.stack([np.full_like(U,q['xa']),yy,q['x0']+U*(q['x1']-q['x0'])],-1);D=np.zeros_like(O);D[...,0]=-1;return O,D,q['xa']*2
            X_=(U-.5)*2;Y_=(.5-V)*2;r=np.hypot(X_,Y_);a=np.minimum(r,1.)**(1/FG)*q['th'];k=np.sin(a)/np.maximum(r,1e-6);d=np.stack([X_*k,Y_*k,np.cos(a)],-1);R=.62;c=np.array([0,q['yc'],q['zc']]);return c+d*R,-d,R
        s2=2;O,D,T=rays(w//s2,h//s2);sh=O.shape[:2];O=O.reshape(-1,3);D=D.reshape(-1,3);t=np.zeros(len(O));al=np.arange(len(O))
        for i in range(140):
            e=s.ev(O[al]+D[al]*t[al,None]);t[al]+=np.clip(e*.72,-.004,.05);k=(np.abs(e)>2e-4)&(t[al]<T);al=al[k]
            if not len(al): break
        ok=(t<T-1e-4);im=t.reshape(sh);okm=ok.reshape(sh)
        from scipy.ndimage import distance_transform_edt as edt
        i=edt(~okm,return_distances=False,return_indices=True);im=im[tuple(i)];im=np.repeat(np.repeat(im,s2,0),s2,1);O,D,T=rays(w,h);O=O.reshape(-1,3);D=D.reshape(-1,3);t=im.ravel()-.004
        for _ in range(14): t+=np.clip(s.ev(O+D*t[:,None])*.8,-.006,.006)
        P=O+D*t[:,None];e,C=s.ev(P,True);o.ok=(np.abs(e)<.0012).reshape(h,w);o.ok&=np.repeat(np.repeat(okm,s2,0),s2,1);o.P=P.reshape(h,w,3);o.C=C.reshape(h,w,3);ep=.0009
        N=np.stack([s.ev(P+np.eye(3)[k]*ep)-s.ev(P-np.eye(3)[k]*ep) for k in range(3)],1);N=nz(N);o.N=N.reshape(h,w,3);oc=0
        for r,g in((.003,.5),(.007,.35),(.015,.25),(.03,.2)): oc=oc+g*np.clip(1-s.ev(P+N*r)/r,0,1)
        o.ao=np.clip(1-oc,0,1).reshape(h,w);o.ed=np.clip((s.ev(P-N*.0035)/.0035+1)*2.2,0,1).reshape(h,w);o.x=o.P[...,0];o.ax=np.abs(o.x);o.y=o.P[...,1];o.z=o.P[...,2]
        # współrzędne wokół czubka nosa: kierunek włosa
        c=np.array([0,q.get('yc',0.),q.get('zc',-.05)]);d=nz(o.P-c);o.phi=np.arccos(np.clip(d[...,2],-1,1));o.az=np.arctan2(d[...,0],d[...,1])
        if nm not in('turon','jaw'): b_=o.phi>1.5;o.ax=np.where(b_,9.,o.ax);o.x=np.where(b_,9.,o.x)   # wzory tylko z przodu
        o.a=o.C.copy();o.r=np.full((h,w),.6);o.hh=np.zeros((h,w))
    def near(o,c,w=.12): return ss(w,w*.4,np.linalg.norm(o.C-H3(c),axis=-1))
    def put(o,k,c,r=None,h=0.):
        o.a=mx(o.a,H3(c) if isinstance(c,str) else c,k)
        if r is not None: o.r=o.r*(1-k)+r*k
        o.hh=o.hh+h*k
    def gold(o,k,h=1.2,c='#e0a848'): o.a=mx(o.a,H3(c)*(.86+.28*vn(o.P,420,40)[...,None]),k);o.r=np.where(k>.5,.10,o.r);o.hh=o.hh+h*k
    def dirt(o,c='#3a2a1a',k=.75,p=1.3,w=0): o.a=mx(o.a,o.a*0+H3(c)*.6,np.clip((1-o.ao)**p*k*(.55+.9*fbm(o.P,55,44)),0,1)*np.where(o.r<.2,.8,1.));o.r=np.where((o.r<.2)&(o.ao<.52),.45,o.r)
    def craq(o,s,w,c,k=.6,h=-.7,sd=0,msk=1.):
        """siatka drobnych pęknięć: krawędzie komórek Woronoja na powierzchni"""
        q=np.random.default_rng(70+sd);Q=o.P[o.ok];S_=Q[q.integers(len(Q),size=6000)];o_=[];
        g={};
        for p in S_:
            key=tuple((p/s).astype(int))
            if key not in g: g[key]=1;o_.append(p)
        t=cKDTree(np.array(o_));W=(np.stack([vn(o.P,160,61+i) for i in range(3)],-1)-.5)*s*.5;d,_=t.query((o.P+W).reshape(-1,3),k=2);d=(d[:,1]-d[:,0]).reshape(o.x.shape);L=ss(w*.75,w*.2,d)*ss(.40,.62,fbm(o.P,26,66+sd))*msk;o.put(L*k*.72,c,None,h*.8);return L
    def rysa(o,pts,w,c='#1c120c',h=-3.,j=.0022,sd=0,br=3):
        """jedno duże pęknięcie z odnogami, w rzucie z przodu"""
        q=np.random.default_rng(300+sd);K=[]
        def ln(P,w0,w1,n=46):
            P=np.array(P,float);t=np.linspace(0,1,len(P));u=np.linspace(0,1,n);X_=np.stack([np.interp(u,t,P[:,0]),np.interp(u,t,P[:,1])],1);f=np.cumsum(q.normal(size=(n,2)),0);f-=np.outer(u,f[-1]);X_+=f*j*.55+q.normal(size=(n,2))*j*.22
            K.append([(a,b,w0+(w1-w0)*v) for (a,b),v in zip(X_,u)]);return X_
        L=ln(pts,w,w*.35)
        for i in range(br): k=int(q.integers(8,38));a=q.random()*6.28;l=.010+.018*q.random();ln([L[k],L[k]+np.array([math.cos(a),math.sin(a)])*l],w*.6,w*.1,16)
        m=o.pat(K,sgn=1);o.put(m,c,.9,h)
        e=ss(0,1,np.clip(1-np.abs(o.pd-.0007)/.0011,0,1))*(1-m);o.put(e*.5,'#f7f1e2',None,.4);return m
    def pat(o,K,sgn=0,soft=.00035):
        """maska wzoru z próbek (x,y,promień); sgn=0: symetrycznie"""
        L=K if hasattr(K[0][0],'__len__') else [K];Z=[]
        for K in L:   # zagęść każdą krzywą
            K=np.array(K,float);d=np.hypot(*np.diff(K[:,:2],axis=0).T) if len(K)>1 else []
            for i in range(len(K)-1): n=max(1,min(80,int(d[i]/.0006)));t=np.arange(n)/n;Z.append(K[i]+(K[i+1]-K[i])*t[:,None])
            Z.append(K[-1:])
        K=np.concatenate(Z)
        t=cKDTree(K[:,:2]);X_,Y_,M_=getattr(o,'pj',None) or (o.x if sgn else o.ax,o.y,o.N[...,2]>-.1);Q=np.stack([X_,Y_],-1).reshape(-1,2);d,i=t.query(Q,k=4 if len(K)>4 else 1);d=d-K[i,2];d=d.min(1) if d.ndim>1 else d;o.pd=d.reshape(o.x.shape);return ss(soft,-soft,o.pd)*M_
def spir(x,y,a,L,k0,k1,w0=.0011,w1=.0005,n=70,dot=.0017):
    """zawijas: krzywizna rośnie od k0 do k1 (radiany na całą długość)"""
    o=[]
    for i in range(n): t=i/(n-1);o.append((x,y,w0+(w1-w0)*t));a+=(k0+(k1*2.15-k0)*t**1.6)/n;x+=math.cos(a)*L/n;y+=math.sin(a)*L/n
    if dot: o.append((x,y,dot))
    return o
def leaf(x,y,a,l,w,n=16): return [(x+math.cos(a+.5*(t-.5))*l*t,y+math.sin(a+.5*(t-.5))*l*t,w*math.sin(PI*min(1,t*.93+.06))**.8) for t in np.linspace(0,1,n)]
def ring(cx,cy,rx,ry,r,n=70,a0=0,a1=2*PI,tilt=0): return [(cx+rx*math.cos(a)*math.cos(tilt)-ry*math.sin(a)*math.sin(tilt),cy+rx*math.cos(a)*math.sin(tilt)+ry*math.sin(a)*math.cos(tilt),r) for a in np.linspace(a0,a1,n)]
def many(o,Ks,**k):
    m=0;d=9
    for K in Ks: m=np.maximum(m,o.pat(K,**k));d=np.minimum(d,o.pd)
    o.pd=d;return m
def lacq(o,base='#efe8d8',old='#cdbd9c',k=.5): o.a=mx(o.a*0+H3(base),H3(old),ss(.35,.8,fbm(o.P,22,1))*k);o.a=o.a*(1+.05*(fbm(o.P,260,5)-.5)[...,None]);o.r[:]=.42+.10*fbm(o.P,90,7)
def oko(o,x=.0335,y=-.0005,w=.0205,h=.0095,t=-.12,k0=1.0,k1=1.42,c='#0c0809'):
    X_=o.ax-x;Y_=o.y-y;c_,s_=math.cos(t),math.sin(t);a=X_*c_+Y_*s_;b=-X_*s_+Y_*c_;e=np.sqrt((a/w)**2+(b/h)**2);o.eye=e;o.put(ss(k1,k0+.06,e)*(o.N[...,2]>0),c,.7);return e
def galka(o,x=.0335,y=-.0005,s=1.,c='#3a2412',dim=.60):
    """żywe oko w głębi otworu maski"""
    X_=o.ax-x;Y_=o.y-y;f=o.N[...,2]>0;e=np.hypot(X_/(.0158*s),Y_/(.0074*s));k=ss(1.04,.90,e)*f;d=np.hypot(X_+.0004,Y_)/(.0060*s);W=mx(H3('#b7ab9a')*np.ones_like(o.a),H3('#7a4a40'),ss(.55,1.,np.abs(X_)/(.0158*s)))*dim;I=mx(H3(c)*1.5,H3(c)*.35,ss(.55,1.,d));W=mx(W,I,ss(1.04,.94,d));W=mx(W,H3('#020202'),ss(.46,.40,d));W=W*(1-.75*ss(-.1,.95,Y_/(.0074*s)))[...,None];o.put(k,W,.06);o.put(o.pat([(x-.0016,y+.0020*s,.0009)],soft=.0002)*k,'#d8d8d8',.06)
def zloto_oko(o,a,b,r=.0006): K=1-np.abs((o.eye-(a+b)/2)/((b-a)/2));return ss(0,.5,K)*(o.N[...,2]>0)
def usta(o,c,y=0.,w=.0205):
    u=np.abs(o.y-(-.0735+y)+.004*(o.ax/.02)**2+.0011*np.exp(-(o.ax/.004)**2))-.0046*np.clip(1-(o.ax/w)**2,0,1)**.6;d=np.abs(o.y-(-.0850+y)-.0035*(o.ax/.018)**2)-.0052*np.clip(1-(o.ax/(w*.86))**2,0,1)**.6;f=(o.ax<w)*(o.N[...,2]>.1);m=ss(.0006,-.0004,np.minimum(u,d))*f;o.put(m,c,.35,.25);o.put(ss(.0010,.0003,np.abs(o.y-(-.0790+y)))*(o.ax<w*1.05)*f,'#140606',.8,-.4);return m
def futro(o,ks=60.,kl=16.,c=None,amp=.42,tip=None,sd=0,wv=.5):
    """włos układa się od nosa do tyłu głowy"""
    w=(fbm(o.P,26,80+sd,3)-.5)*wv;az=o.az+w;Q=np.stack([np.cos(az)*ks/9,np.sin(az)*ks/9,(o.phi+.10*w)*kl/9],-1);f=.5*vn(Q,9.,20+sd)+.32*vn(Q*[2.1,2.1,1.7],9.,22+sd)+.18*vn(Q*[4.3,4.3,2.6],9.,24+sd);f=(f-.5)*2.4;o.f=f;o.a=np.clip(o.a*(1+amp*f[...,None]),0,1);
    if tip: o.a=mx(o.a,H3(tip),ss(.35,.95,f)*.45)
    o.hh=o.hh+f*1.5;o.r[:]=.88
def piora(o,na=16,nl=6.5,amp=.5,edge='#c9b48a',ek=.35,sd=0,shaft=1):
    """dachówkowe pióra od środka twarzy do tyłu głowy"""
    v=np.full_like(o.x,.35);hh=np.full_like(o.x,-9.);cl=np.zeros_like(o.x);az=o.az+(fbm(o.P,22,90+sd,2)-.5)*.35;L=o.phi*nl;r=np.floor(L);t=L-r
    for dr in(0,1,2):   # rząd przykrywa następny
        R_=r-dr;T=t+dr;n=np.maximum(5,np.round(na*np.sin(np.clip(R_/nl+.12,.16,1.57))));A_=(az/(2*PI)+.5)*n+.5*(R_%2);c=np.floor(A_);u=(A_-c-.5)*2;rn=np.modf(np.abs(np.sin(R_*12.9898+c*78.233+sd))*43758.5453)[0];ln=2.05+.35*(rn-.5);q=np.clip(T/ln,0,1);w=np.sqrt(np.clip(1-q**3.2,0,1))*1.30;M=(np.abs(u)<w)&(T<ln)&(R_>=0);z=-dr*2.+(1-u*u)*.6+q*.5
        br=.5+.5*np.sin(np.abs(u)*15+T*7);val=.30+.60*q+.16*br+(rn-.5)*.34-(.40*np.exp(-(u*8)**2)*(1-q) if shaft else 0);e=np.exp(-((w-np.abs(u))/.20)**2)*ss(.25,.8,q);up=M&(z>hh);v=np.where(up,val,v);cl=np.where(up,e,cl);hh=np.where(up,z,hh)
    o.f=v;o.a=np.clip(o.a*(1-amp+2*amp*v)[...,None],0,1);o.a=mx(o.a,H3(edge),cl*ek);o.hh=o.hh+np.clip(hh,-5,2)*1.5;o.r[:]=.66
def szw(o,K,c='#e8dcc0',g=.0042,l=.0024,w=.0005,sgn=0):
    """ścieg wzdłuż krzywej"""
    K=np.array(K);s=np.r_[0,np.cumsum(np.hypot(*np.diff(K[:,:2],axis=0).T))];o_=[]
    for q in np.arange(0,s[-1]-l,g): t=np.linspace(q,q+l,7);o_+= [np.stack([np.interp(t,s,K[:,0]),np.interp(t,s,K[:,1]),np.full(7,w)],1)]
    P=np.concatenate(o_);t=cKDTree(P[:,:2]);d,_=t.query(np.stack([o.x if sgn else o.ax,o.y],-1).reshape(-1,2));m=ss(w*1.5,w*.6,d.reshape(o.x.shape))*(o.N[...,2]>0);o.put(m,c,.8,1.6)
# ---------- poszczególne maski ----------
PT={}
def pt(f): PT[f.__name__[2:]]=f;return f
@pt
def p_volto_a(o):
    lacq(o);o.put(np.exp(-(((o.ax-.047)/.019)**2+((o.y+.040)/.015)**2))*.42,'#d2756a');o.craq(.0066,.00055,'#6a5238',.60)
    oko(o,k1=1.36);galka(o);m=zloto_oko(o,1.36,1.62);K=[spir(.002,.040,1.35,.060,-.2,-7.5),spir(.002,.036,.75,.052,1.0,7.),spir(.030,.055,.35,.050,-.8,-7.),spir(.046,.034,.9,.040,.6,7.5),spir(.058,.004,-1.0,.045,-.5,-7.5),spir(.062,-.012,-1.9,.040,.7,7.)]+[leaf(.014+.011*i,.047+.004*math.sin(i*1.7),1.2-.35*i,.011,.0020) for i in range(4)]+[leaf(.0585,-.004-.008*i,-.3-.3*i,.010,.0018) for i in range(4)]
    m=np.maximum(m,many(o,K));m=np.maximum(m,o.pat([(0,.030+.0052*i,.0021-.00010*i) for i in range(12)][::1],soft=.0004)*0+many(o,[[(0,.030+.0056*i,.0019)] for i in range(10)]));o.gold(m,2.2);d=many(o,[[(0,.0235,.0040)]]);o.put(d,'#8a0f18',.18,2.);usta(o,'#8a1f1e');o.gold(o.pat([(0,-.0905,.0007),(0,-.0815,.0010)])*.9,.5);o.dirt('#4a3520',.8);o.put(o.ed*.25*ss(.4,.7,fbm(o.P,60,9)),'#fbf6ea')
@pt
def p_volto_b(o):
    lacq(o,'#efeadd','#cfc4aa',.60);o.craq(.0125,.0006,'#5a4632',.5);oko(o,w=.0215,h=.0085,t=-.02,k1=1.18,c='#17100c');galka(o,s=.95,c='#4a5a62',dim=.38);o.put(ss(.50,.80,fbm(o.P,14,31))*.22,'#a89a7c');st=ss(.62,.72,fbm(o.P,34,33))*ss(.5,.2,o.ao)
    o.rysa([(.030,.092),(.020,.050),(.038,.012),(.050,-.030),(.040,-.075)],.0010,sd=3);o.rysa([(-.052,.060),(-.060,.020),(-.044,-.050)],.0006,sd=9,br=2);ch=ss(.66,.70,fbm(o.P,42,36))*ss(.2,.7,o.ed+.35*(np.abs(o.phi)>1.0));o.put(ch,'#6a4a30',.95,-2.4);o.dirt('#3a2a1c',.62,1.25)
    sm=ss(.045,.005,np.abs(o.ax-.030-.10*np.maximum(0,-o.y)))*ss(-.004,-.05,o.y)*ss(.40,.62,vn(o.P*[1.,.12,1.],260,38));o.put(sm*.10,'#2a2018')
@pt
def p_volto_c(o):
    lacq(o,'#e4d8bc','#b59c6c',.85);o.craq(.0075,.0008,'#4a3520',.75,sd=2);fl=ss(.585,.605,fbm(o.P,24,45,3)+.10*np.abs(o.phi-.9)*ss(.6,1.4,o.phi));o.put(fl,'#8a7048',.95,-3.);tx=ss(.55,.75,vn(o.P*[2.2,1.,2.2],520,46))*ss(.3,.5,np.modf(o.y*230+9)[0])*ss(1.,.8,np.modf(o.y*230+9)[0]);o.put(fl*tx*.8,'#1c140c');e=ss(0,.6,np.clip(1-np.abs(fbm(o.P,24,45,3)+.10*np.abs(o.phi-.9)*ss(.6,1.4,o.phi)-.578)/.014,0,1));o.put(e*.6,'#f6eeda',None,.8)
    oko(o,t=.16,k1=1.45,c='#1a0c0a');usta(o,'#7a4038');T=[];q=np.random.default_rng(4)
    for x0,l,w in((.026,.060,.0019),(.034,.095,.0024),(.043,.045,.0016)): T.append([(x0+.0016*math.sin(i*.55+x0*300),-.008-l*i/30,w*(1-.55*i/30)*(1.+.5*(i==30))) for i in range(31)]+[(x0+.0016*math.sin(30*.55+x0*300),-.008-l-.002,w*.95)])
    o.put(many(o,T)*.92,'#8c1212',.22,1.1);o.dirt('#33220f',.95,1.1)
def _dom(o,base,kind):
    n=vn(o.P,700,50);o.a=o.a*0+H3(base);o.r[:]=.9 if kind=='b' else .55
    if kind=='b': o.a=o.a*(.75+.6*n)[...,None]+.02
    if kind=='c': lacq(o,base,'#cdb890',.5);o.craq(.008,.0006,'#7a6040',.5)
    if kind=='t':
        o.a=mx(o.a,H3('#0a3a66'),ss(.35,.7,fbm(o.P,30,52))*.7)*(.9+.3*n[...,None])
    if kind=='s': o.a=mx(o.a,H3('#8a9cc4'),ss(.02,.06,o.ax))*(.94+.12*n[...,None]);o.r[:]=.34
    e=oko(o,w=.0205,h=.0102,t=-.16,y=.0,k1=1.24);galka(o,y=.0,s=1.08,c={'b':'#3a2412','c':'#3f4f3a','t':'#4a3018','s':'#3a5270'}[kind],dim=.80);m=zloto_oko(o,1.24,1.50)
    # koronka przy brzegu: odległość od krawędzi sylwetki
    from scipy.ndimage import distance_transform_edt as edt
    d=edt(o.ok)*(o.q['x1']-o.q['x0'])/o.w;o.ok[[0,-1]]=False;b=ss(.0002,.0006,d)*ss(.0042,.0034,d);sc=ss(.25,.45,np.abs(np.sin((o.ax*1.0+o.y*.55)*620)));b=np.maximum(b*np.maximum(sc,ss(.0016,.0010,d)),ss(.0058,.0053,d)*ss(.0046,.0050,d))
    K=[spir(.004,.022,1.3,.034,-.3,-7.),spir(.012,.026,.5,.040,.9,7.5),spir(.036,.026,.35,.034,-.8,-7.),spir(.058,.020,.75,.036,.6,7.),spir(.064,.000,-.6,.034,-.5,-7.5),spir(.010,-.006,-1.4,.026,.5,6.5)]+[leaf(.022+.012*i,.024,1.3-.3*i,.009,.0017) for i in range(4)]
    return np.maximum(np.maximum(m,b),many(o,K))
def klejnoty(o,L,c):
    for x,y,r in L: m=o.pat([(x,y,r)]);o.put(m,c,.12,3.);o.put(o.pat([(x-.3*r,y+.3*r,r*.28)],soft=.0002),'#ffffff',.2);k=ss(r*1.55,r*1.4,np.hypot(o.ax-x,o.y-y))*(1-m);o.gold(k*(o.N[...,2]>0),1.4)
@pt
def p_domino_b(o): o.gold(_dom(o,'#161014','b'),2.4,'#d29a40');klejnoty(o,[(0,.0165,.0034),(.0665,.018,.0024)],'#8c0c14')
@pt
def p_domino_c(o): o.gold(_dom(o,'#efe5cf','c'),2.2,'#dca246');klejnoty(o,[(0,.0165,.0032)]+[(.018+.010*i,.0305+.002*math.sin(i),.0015) for i in range(5)],'#f4efe6');o.dirt('#4a3520',.7)
@pt
def p_domino_t(o):
    m=_dom(o,'#0f5f58','t');
    for x,y,r in((.052,.036,.013),(.076,.046,.011),(.068,.020,.009)): d=np.hypot((o.ax-x)/1.,(o.y-y)/1.25)/r;[o.put(ss(a,a-.12,d)*(o.N[...,2]>0),c,.4) for a,c in((1.,'#1c7a4a'),(.80,'#c98a1c'),(.58,'#1a6aa8'),(.36,'#0c1440'))]
    o.gold(m,2.2);klejnoty(o,[(0,.0165,.0034)],'#0e6a4a')
@pt
def p_domino_s(o):
    m=_dom(o,'#dfe5f0','s');q=np.random.default_rng(6);St=[]
    for i in range(38): x,y,r=q.random()*.085,-.02+q.random()*.07,.0009+.0013*q.random()**2;a=np.arctan2(o.y-y,o.ax-x);d=np.hypot(o.ax-x,o.y-y);m=np.maximum(m,ss(1.,.7,d/(r*(1+1.6*np.abs(np.cos(a*2))**9)))*(o.N[...,2]>0))
    o.gold(m,2.,'#e6e2d2');klejnoty(o,[(0,.0165,.0032)],'#2a4a9a')
@pt
def p_moon(o):
    n=fbm(o.P,38,3);o.a=mx(H3('#dfe2e4')*np.ones_like(o.a),H3('#9aa2ac'),ss(.35,.72,n)*.8);o.r[:]=.38+.2*n;o.a=o.a*(.94+.12*vn(o.P,300,4))[...,None];o.craq(.011,.0006,'#4c5260',.55)
    d=np.hypot(o.x+.235,(o.y-.03)*.80)-.168+.010*(fbm(o.P,40,12)-.5);nk=ss(.003,-.003,d);o.put(nk,'#141c44',.55);q=np.random.default_rng(2);m=0
    for i in range(70):
        x,y,r=-.165+q.random()*.12,-.14+q.random()*.29,.0007+.0022*q.random()**3;a=np.arctan2(o.y-y,o.x-x);l=np.hypot(o.x-x,o.y-y);m=np.maximum(m,ss(1.,.7,l/(r*(1+1.9*np.abs(np.cos(a*2))**11))))
    o.gold(np.maximum(m*nk,ss(.0016,.0009,np.abs(d))),1.4,'#ecc870');R=np.hypot(o.x,o.y-.005);o.gold(ss(.1545,.1555,R)*ss(.1700,.169,R),2.);o.gold(ss(.0012,.0007,np.abs(R-.1500)),1.)
    X_=o.ax-.046;e=np.hypot(X_/.030,(o.y-.0075)/.0085);o.put(ss(1.35,1.02,e)*.85,'#343a4c',.6);L=[[(.046+.030*math.cos(a),.0075+.0085*math.sin(a),.0007),(.046+.041*math.cos(a),.0075+.0165*math.sin(a),.0003)] for a in np.linspace(-2.7,-.45,9)];o.put(many(o,L),'#1a1e2c',.7);usta(o,'#6a4a58',-.0095,.028);o.put(np.exp(-(((o.ax-.066)/.024)**2+((o.y+.050)/.020)**2))*.30,'#8f8aa0');o.dirt('#20242e',.95,1.05)
@pt
def p_sun(o):
    n=fbm(o.P,30,3);o.r[:]=.10;o.a=o.a*0+H3('#e8ac40');o.a=mx(o.a,H3('#c07a24'),ss(.35,.75,n)*.75);R=np.hypot(o.x,o.y+.004);a=np.arctan2(o.y+.004,o.x);ra=np.modf((a/(2*PI)*24+24.25))[0]-.5;rr=ss(.122,.135,R);o.hh+=rr*(1-np.abs(ra)*2)*2.2;o.hh-=rr*ss(.10,.02,np.abs(np.abs(ra)-.19))*2.4
    K=[spir(.004,.048,1.2,.060,-.4,-7.5),spir(.006,.044,.5,.056,.8,7.),spir(.040,.050,.25,.046,-.8,-7.),spir(.066,-.004,-.9,.046,-.4,-7.5),spir(.060,-.048,-1.7,.046,-.6,-7.),spir(.022,-.108,-.2,.040,.6,6.5)]+[leaf(.016+.012*i,.060,1.3-.2*i,.014,.0024) for i in range(5)];m=many(o,K);o.hh+=m*3.;o.a=mx(o.a,H3('#f6cc6a'),m*.6);o.hh+=(vn(o.P,240,8)-.5)*.7
    wr_=ss(.60,.70,fbm(o.P,46,9)+.25*(o.ed-.3));o.put(wr_,'#6a1e14',.62,-1.);dk=ss(.62,.72,fbm(o.P,26,14));o.put(dk*.7,'#2a1a0e',.7);oko(o,x=.040,y=.004,w=.0225,h=.0090,t=-.08,k1=1.22,c='#0a0402');galka(o,x=.040,y=.004,s=1.08,c='#8a5a18',dim=.55);o.gold(zloto_oko(o,1.22,1.5),1.6,'#f4cc70');o.rysa([(-.070,.100),(-.048,.050),(-.056,.012),(-.036,-.050),(-.046,-.118)],.0011,'#0c0603',-4.,sd=5);o.a=mx(o.a,H3('#1a0c04'),np.clip((1-o.ao)**1.15*1.15,0,1));o.r=np.where(o.ao<.55,.5,o.r)
@pt
def p_hare(o):
    kar=o.near('#d98f8f',.25);o.a=mx(H3('#ece7da')*np.ones_like(o.a),H3('#d8cfba'),ss(.4,.75,fbm(o.P,30,2))*.6);o.r[:]=.82;st=(vn(np.stack([o.x*1.0+o.y*.35,o.y*.12,o.z*0],-1),900,6)-.5);o.put(kar,'#e09a9a',.85);o.a=np.clip(o.a*(1+.10*st[...,None]),0,1);o.hh+=st*.5
    e=oko(o,x=.030,y=.004,w=.0165,h=.0120,t=0,k1=1.28,c='#120a0a');galka(o,x=.030,y=.0035,s=1.02,c='#4a6a80',dim=.62);o.put(o.pat(ring(.030,.004,.0232,.0178,.0006)),'#5a4038',.8);L=[[(.030+.021*math.cos(a),.004+.016*math.sin(a),.0007),(.030+.029*math.cos(a),.004+.023*math.sin(a),.0003)] for a in(.55,.85,1.15)];W_L=[[(.024,-.040-.0055*i,.0006),(.044,-.038-.010*i,.0005),(.066,-.031-.016*i,.0003)] for i in range(3)];o.put(many(o,L+W_L),'#3a2a26',.8)
    o.put(np.exp(-(((o.ax-.043)/.0135)**2+((o.y+.034)/.0115)**2))*.75*(.7+.6*(st+.5)),'#e8848a');o.put(o.pat([(0,-.0285,.0060),(.004,-.0275,.0055)]),'#c84a58',.3,1.);o.put(o.pat([(0,-.036,.0007),(0,-.052,.0007)]),'#5a3a36');o.put(o.pat([(0,-.052,.0008),(.006,-.0585,.0008),(.015,-.0590,.0007),(.022,-.0545,.0005)]),'#5a3a36');o.put(o.pat([(.0042,-.0640,.0032),(.0042,-.0690,.0030)])*(o.ax>.0012),'#fbf8f0',.4,.6)
    for r in(.0004,): szw(o,ring(0,-.012,.0700,.0835,r,90,-PI/2,PI/2),'#b04a50');sm=ss(.60,.72,fbm(o.P,44,8))*.25;o.put(sm,'#8a7a5e');o.dirt('#6a5238',.5)
@pt
def p_star(o):
    au=o.near('#e2b85a',.30);R=np.hypot(o.x,o.y+.010);a=np.arctan2(o.y+.01,o.x);lacq(o,'#f2ead2','#dbc79a',.4);o.put(np.exp(-(((o.ax-.040)/.016)**2+((o.y+.037)/.014)**2))*.5,'#dd8a7a');o.craq(.0085,.0006,'#7a6040',.55,msk=1-au);X_=o.ax-.032;e=np.hypot(X_/.0185,o.y/.0062);o.put(ss(1.75,1.05,e)*(1-au)*.9,'#4a5a86',.6);o.put(ss(1.25,1.02,e),'#0c0a10',.7);L=[[(.032+.018*math.cos(q),.0062*math.sin(q),.0006),(.032+.027*math.cos(q),.0145*math.sin(q),.00025)] for q in np.linspace(.35,2.6,8)];o.put(many(o,L)*(1-au),'#1a1420',.7);o.put(o.pat([(.0145,.0185,.0010),(.030,.0225,.0011),(.050,.0165,.0005)])*(1-au),'#6a4a34')
    usta(o,'#a8433e',.0063,.0165);o.put(o.pat([(.033,-.0115,.0004),(.0335,-.0190,.0022),(.0335,-.0205,.0024)])*(1-au),'#2a5a9c',.12,1.6);n=fbm(o.P,60,3);rk=np.modf(a/(2*PI)*8+8.25)[0]-.5;G_=mx(H3('#ecbc58')*np.ones_like(o.a),H3('#b87a28'),ss(.35,.75,n));o.a=mx(o.a,G_,au);o.r=np.where(au>.5,.10,o.r);o.hh+=au*(1-np.abs(rk)*2)*2.4;gl=ss(.80,.86,vn(o.P,560,31))*au;o.put(gl,'#fff2c8',.10,1.);wr_=ss(.66,.74,fbm(o.P,48,9))*au;o.put(wr_,'#7a2a18',.6,-.8);o.rysa([(.052,.050),(.038,.022),(.046,-.020),(.030,-.066)],.0008,'#2a1a12',-3.,sd=12);o.dirt('#4a3218',.8)
@pt
def p_butterfly(o):
    up=o.y>.010;q=np.array([.012,.012]);X_=o.ax-q[0];Y_=o.y-q[1];r=np.hypot(X_,Y_);a=np.arctan2(Y_,X_);n=fbm(o.P,60,2);bl=mx(H3('#123a9c')*np.ones_like(o.a),H3('#58b4f0'),ss(.02,.10,r)*ss(.17,.10,r)*(.6+.6*n));from_=np.hypot((o.ax-.070)/.050,(o.y+.040)/.050);og=mx(H3('#e8842a')*np.ones_like(o.a),H3('#a82a14'),ss(.5,1.,from_));lo=ss(.004,-.004,o.y-.10*(.09-o.ax)-.004)*ss(.018,.026,o.ax);o.a=mx(bl,og,lo);o.r[:]=.40
    c,s_=math.cos(.45),math.sin(.45);dx,dy=o.ax-.098,o.y-.062;e1=np.hypot((dx*c+dy*s_)/.086,(-dx*s_+dy*c)/.066);bd=np.where(lo>.5,ss(.82,.92,from_),ss(.80,.88,e1+.05*np.sin(a*40)));o.put(bd,'#0c0a10',.6);V=0
    for k in np.linspace(-.05,1.25,9): V=np.maximum(V,ss(.0011,.0005,np.abs((a-k-.10*np.sin(r*40))*r))*ss(.02,.035,r)*(1-lo))
    for k in np.linspace(-1.35,-.35,6): V=np.maximum(V,ss(.0010,.0004,np.abs((a-k)*r))*lo*ss(.03,.045,r))
    o.put(V,'#0c0a10',.6,.8)
    for i,k in enumerate(np.linspace(0,1.55,12)): d=np.hypot(o.ax-(.098+.076*math.cos(k+.45)*1.-.0),o.y-(.062+.058*math.sin(k+.45)));o.put(ss(.0036,.0030,d),'#f4efe0',.4,.6)
    for x,y,s2 in((.086,-.046,1.),(.062,-.070,.62)): d=np.hypot(o.ax-x,o.y-y)/.0125/s2;[o.put(ss(t,t-.12,d),c_,.35) for t,c_ in((1.,'#0c0a10'),(.80,'#f0d060'),(.60,'#2a6ad0'),(.34,'#050508'))]
    e=ss(1.5,1.05,np.hypot((o.ax-.034)/.0195,(o.y-.003)/.0105));o.put(e,'#0a0608',.7);b=ss(.0095,.0080,o.ax)*(np.abs(o.y)<.06);o.put(b,'#1a1210',.7);o.put(b*ss(.55,.7,np.abs(np.sin(o.y*420))),'#c98a2c',.4,1.);o.a=np.clip(o.a*(.92+.16*vn(o.P,500,7))[...,None],0,1);o.dirt('#140c0a',.6)
@pt
def p_cat(o):
    c0=o.C.copy();oc=o.near('#a9c22c',.30);wh=o.near('#d9d4c8',.35);pk=np.maximum(o.near('#8d4a4c',.14),o.near('#c97a78',.16));o.a=mx(H3('#1c1c22')*np.ones_like(o.a),H3('#dcd6c8'),wh);futro(o,70,15,amp=.55,tip='#4a4a56');o.put(pk,'#a85a5c',.6);o.put(ss(1.55,1.1,np.hypot((o.ax-.040)/.0235,(o.y-.012)/.0155)),'#050507',.5);ir=ss(1.02,.94,np.hypot((o.ax-.0405)/.0215,(o.y-.012)/.0145));rd=np.hypot(o.ax-.041,o.y-.012);o.put(ir,mx(H3('#d8e03a')*np.ones_like(o.a),H3('#4a7a14'),ss(.004,.017,rd)),.08,1.5);o.put(ir*ss(1.,.8,np.hypot((o.ax-.041)/.0036,(o.y-.012)/.0125)),'#040404',.08);o.put(o.pat([(.0365,.0165,.0016)])*ir,'#ffffff',.1);o.put(many(o,[[(.018+.007*i,-.050-.006*j,.0011)] for i in range(3) for j in range(3)]),'#1a1214',.8,-1.);L=[[(.030,-.052-.006*i,.0006),(.055,-.050-.012*i,.0005),(.080,-.040-.020*i,.0003)] for i in range(3)];o.put(many(o,L),'#efeae0',.5,1.2);o.dirt('#050506',.8)
@pt
def p_fox(o):
    wh=o.near('#e8dcc6',.30);dk=np.maximum(o.near('#1a0f0a',.12),o.near('#0c0a0a',.05));o.a=mx(H3('#b4561c')*np.ones_like(o.a),H3('#efe4cf'),wh);o.a=mx(o.a,H3('#7a3410'),ss(.045,.0,o.ax)*ss(.02,.09,o.y)*.6);futro(o,72,15,amp=.50,tip='#e8a050',sd=3);o.put(dk,'#120b08',.8);o.put(ss(1.50,1.12,np.hypot((o.ax-.042)/.0205,(o.y-.010)/.0120)),'#140a06',.6);ir=ss(1.02,.94,np.hypot((o.ax-.0425)/.0190,(o.y-.010)/.0112));rd=np.hypot(o.ax-.044,o.y-.010);o.put(ir,mx(H3('#f0b030')*np.ones_like(o.a),H3('#8a3a08'),ss(.004,.016,rd)),.08,1.5);o.put(ir*ss(1.,.8,np.hypot((o.ax-.044)/.0044,(o.y-.010)/.0100)),'#040302',.08);o.put(o.pat([(.0395,.0140,.0015)])*ir,'#ffffff',.1);o.dirt('#1a0a04',.8)
@pt
def p_owl(o):
    fc=o.near('#d8c49c',.30);o.a=mx(H3('#7a5a34')*np.ones_like(o.a),H3('#3a2816'),ss(.4,.7,fbm(o.P,24,2))*.7);piora(o,17,6.5,.55,'#cdb27c',.55);base=o.a.copy();h0=o.hh.copy();X_=o.ax-.047;Y_=o.y-.008;r=np.hypot(X_,Y_);a=np.arctan2(Y_,X_);n=vn(np.stack([np.cos(a)*3.4,np.sin(a)*3.4,r*22],-1),9.,71);D=mx(H3('#e2cfa6')*np.ones_like(o.a),H3('#8a6638'),ss(.35,.75,n))*(1-.35*ss(.030,.060,r))[...,None];k=ss(1.06,.98,np.hypot(X_/.056,Y_/.062))*(o.N[...,2]>-.2);o.a=mx(base,D,k);o.hh=h0*(1-k)+k*n*3.;o.put(k*ss(.90,.98,np.hypot(X_/.056,Y_/.062)),'#2a1a0c',.7);ri=ss(1.04,.98,np.hypot(X_,o.y-.010)/.0310);o.put(ri,'#1a0f08',.6);R=np.hypot(X_,o.y-.010);o.put(ss(.0272,.0262,R),mx(H3('#f6a81e')*np.ones_like(o.a),H3('#a83c06'),ss(.013,.027,R)+.25*(vn(np.stack([np.cos(np.arctan2(o.y-.01,X_))*5,np.sin(np.arctan2(o.y-.01,X_))*5,R*60],-1),9.,72)-.5)),.07,1.6);o.put(ss(.0152,.0145,R),'#030303',.06);o.put(o.pat([(.0395,.0185,.0034)]),'#ffffff',.1);o.put(o.near('#2a2018',.10),'#20180f',.35);o.dirt('#140c06',.8)
@pt
def p_bear(o):
    mo=o.near('#7a5636',.10);te=o.near('#e6dcc0',.30);rd=o.near('#5a1210',.12);ey=o.near('#b01a0c',.20);ns=o.near('#0c0908',.07);er=o.near('#8a5a40',.10);o.a=mx(H3('#4a2f1c')*np.ones_like(o.a),H3('#8a6440'),mo);futro(o,58,13,amp=.62,tip='#8a6038',sd=5,wv=.8);o.put(er,'#6a4430',.8);o.put(rd,'#4a0c0c',.35);o.put(te,'#e2d6b4',.3,.8);o.put(ns,'#0c0908',.22);o.put(ss(1.55,1.1,np.hypot(o.ax-.046,o.y-.028)/.0118),'#0c0604',.6);o.put(ey,mx(H3('#d8300c')*np.ones_like(o.a),H3('#4a0604'),ss(.004,.011,np.hypot(o.ax-.046,o.y-.028))),.06,1.4);o.put(o.near(BK,.05)*(np.hypot(o.ax-.046,o.y-.028)<.007),'#050202',.06);o.put(o.pat([(.0425,.0315,.0013)]),'#ffffff',.1);o.dirt('#0c0604',.8)
@pt
def p_crow(o):
    ey=np.maximum(o.near('#c9ccd2',.30),o.near(BK,.04)*(np.hypot(o.ax-.043,o.y-.010)<.012));o.a=mx(H3('#161a28')*np.ones_like(o.a),H3('#2a3350'),ss(.35,.7,fbm(o.P,26,2)));piora(o,18,7.,.62,'#5a6a94',.40,sd=4);o.r[:]=.42;R=np.hypot(o.ax-.0425,o.y-.010);o.put(ss(.0225,.0190,R),'#08080a',.5);o.put(ss(.0180,.0172,R),mx(H3('#e4e6ea')*np.ones_like(o.a),H3('#6a7488'),ss(.010,.018,R)),.07,1.4);o.put(ss(.0108,.0102,R),'#030304',.06);o.put(o.pat([(.0385,.0145,.0018)]),'#ffffff',.1);o.dirt('#040408',.8)
@pt
def p_swan(o):
    og=o.near('#d97a1c',.30);bk=np.maximum(o.near('#0a0a0c',.12),o.near(BK,.05));o.a=mx(H3('#f4f1ea')*np.ones_like(o.a),H3('#cfc8b8'),ss(.4,.75,fbm(o.P,26,2))*.7);piora(o,20,7.5,.24,'#ffffff',.5,sd=7);o.put(og,mx(H3('#e08a24')*np.ones_like(o.a),H3('#a8480c'),ss(.07,.12,o.z)),.35);o.hh*=(1-np.maximum(og,bk));o.put(bk,'#0b0b0e',.32);o.put(o.pat([(.0045,-.034,.0014)])*(o.z>.09),'#1a0a04',.8,-1.);o.dirt('#4a4030',.6)
@pt
def p_goat(o):
    hr=ss(.10,.05,np.linalg.norm(o.C-H3('#4a3b2c'),axis=-1))*(np.hypot(o.ax,o.y-.03)>.075);bd=o.near('#8d7c66',.10);mz=o.near('#8a7763',.08);o.a=o.C*(.85+.3*fbm(o.P,30,2))[...,None];futro(o,56,13,amp=.60,tip='#b09a7c',sd=9,wv=.7);z=vn(o.P*[1.,1.,1.],150,12);o.put(hr,mx(H3('#5a4836')*np.ones_like(o.a),H3('#1c140e'),ss(.35,.65,z)),.55);o.put(o.near('#1a0e0a',.08),'#140808',.5);o.put(ss(1.5,1.1,np.hypot((o.ax-.050)/.022,(o.y-.012)/.0145))*(o.ax<.09),'#140c08',.6);ir=ss(1.02,.94,np.hypot((o.ax-.0505)/.0205,(o.y-.012)/.0136));o.put(ir,mx(H3('#ecb42c')*np.ones_like(o.a),H3('#8a4a08'),ss(.004,.018,np.hypot(o.ax-.052,o.y-.012))),.08,1.5);o.put(ir*ss(1.,.85,np.maximum(np.abs(o.ax-.052)/.0118,np.abs(o.y-.012)/.0038)),'#040302',.08);o.put(o.pat([(.0465,.0170,.0015)])*ir,'#ffffff',.1);o.dirt('#0f0906',.85)
@pt
def p_stork(o):
    br=o.near('#b98a3a',.25);gl=np.maximum(o.near('#1c0b06',.06),0)*(np.hypot(o.ax-.040,o.y-.006)<.0235);z=vn(o.P,340,2);o.a=mx(H3('#241c1c')*np.ones_like(o.a),H3('#0e0a0b'),ss(.35,.7,fbm(o.P,40,3)));o.r[:]=.46+.12*z;o.hh+=(z-.5)*1.2;o.craq(.0060,.0011,'#070506',.6,-1.1);o.put(o.pat([(0,.022+.004*i,.0009) for i in range(30)]),'#050304',.8,-1.6)
    for x in(.0062,): szw(o,[(x,.022+.004*i,0) for i in range(30)],'#8a7450',.0062,.0034,.0007)
    o.gold(br,.8,'#c8963e');R=np.hypot(o.ax-.040,o.y-.006);o.gold(ss(.0305,.0298,R)*ss(.0215,.0225,R)*(o.z>.03),.6,'#d0a048')
    for i in range(10): a=i*PI/5;d=np.hypot(o.ax-.040-.0262*math.cos(a),o.y-.006-.0262*math.sin(a));o.put(ss(.0019,.0013,d)*(o.z>.03),'#5a3a14',.4,-1.6)
    o.put(ss(.0218,.0210,R)*(o.z>.03),mx(H3('#5a1006')*np.ones_like(o.a),H3('#0c0302'),ss(.004,.020,R)),.05,1.);o.put(o.pat([(.0335,.0135,.0026)]),'#f0c0a0',.08);o.dirt('#050303',.8)
@pt
def p_dziob_b(o): n=fbm(o.P*[1,1,.25],60,2);o.a=mx(H3('#b0301a')*np.ones_like(o.a),H3('#5a120a'),ss(.35,.72,n));o.r[:]=.30+.2*n;o.a=o.a*(1-.55*ss(.25,.43,o.z))[...,None];o.craq(.010,.0009,'#1a0604',.75);o.gold(ss(.074,.071,o.z),1.);[o.gold(ss(.0016,.0010,np.abs(o.z-z)),1.) for z in(.12,.126,.21,.216,.30)];o.dirt('#120403',.9)
@pt
def p_dziob_k(o): n=fbm(o.P*[1,1,.25],70,2);o.a=mx(H3('#2c2e36')*np.ones_like(o.a),H3('#0c0c10'),ss(.3,.7,n));o.r[:]=.28+.2*n;o.craq(.009,.0007,'#040405',.6);o.dirt('#030304',.9)
@pt
def p_death(o):
    n=fbm(o.P,24,2);o.a=mx(H3('#e0d6b8')*np.ones_like(o.a),H3('#a8946a'),ss(.35,.72,n)*.9);o.r[:]=.62;o.craq(.0135,.0007,'#3a2814',.7);o.a=o.a*(.93+.14*vn(o.P,330,4))[...,None];o.put(o.near('#0a0706',.10),'#060403',.8);t=np.linspace(0,1,60)
    sut=[(.004*math.sin(i*2.3)+.0012*math.sin(i*5.1),.060+.0013*i,.0007) for i in range(60)];o.put(o.pat(sut,sgn=1),'#2a1c0e',.9,-1.5);o.rysa([(-.030,.120),(-.044,.085),(-.030,.050),(-.040,.022)],.0010,sd=21);o.put(ss(.55,.75,vn(o.P*[1,.15,1],300,8))*ss(-.06,-.10,o.y)*.4,'#5a4424');o.dirt('#1c1006',1.15,.9)
def _drewno(o,c='#1d1512',k=.60):
    """stare drewno pod startą farbą: słoje wzdłuż pyska, długie pęknięcia"""
    g=vn(o.P*[1,1,.045],150,2);g2=vn(o.P*[1,1,.07],420,3);n=fbm(o.P,16,4);wd=mx(H3('#8a6238')*np.ones_like(o.a),H3('#3a2414'),ss(.25,.8,g))*(.82+.36*g2)[...,None];o.a=wd;o.r[:]=.70;o.hh=(g-.5)*2.2+(g2-.5)*1.2
    m=ss(.40,.47,fbm(o.P,20,6)+k*.18-.42*np.clip(o.ed-.42,0,1)-.22*np.abs(g-.5));o.fa=m;o.put(m,H3(c)*(.8+.5*fbm(o.P,130,8))[...,None],.42,.9);return m
def _pekn(o,sd,n=7):
    """pęknięcia idące ze słojem: cienkie linie w kierunku z"""
    q=np.random.default_rng(sd);sv=getattr(o,'pj',None)
    for i in range(n):
        side=i%3!=0;o.pj=(o.z,o.y if side else o.x,(np.abs(o.N[...,0])>.35)&((o.x>0)==(i%2==0)) if side else o.N[...,1]>.4);z0=-.12+.30*q.random();y0=(-.06+.13*q.random()) if side else -.05+.10*q.random();y=y0;K=[];l=.10+.20*q.random()
        for t in np.linspace(0,1,34): y+=q.normal()*.0011;K.append((z0+l*t,y,.0016*math.sin(PI*t)**.7+.0002))
        o.put(o.pat(K),'#0a0604',.95,-5.)
    o.pj=sv
def _kosc(o,sd=0):
    """pobielone wapnem drewno: słoje, zacieki, sadza w zagłębieniach, przetarte krawędzie"""
    g=vn(o.P*[1,1,.05],150,2+sd);g2=vn(o.P*[1,1,.08],430,3+sd);n=fbm(o.P,15,4+sd);n2=fbm(o.P*[1,.35,1],34,5+sd)
    a=mx(H3('#b6a98d')*np.ones_like(o.a),H3('#6b593f'),ss(.34,.72,n)*.90);a=mx(a,H3('#3a2a1c'),ss(.56,.80,n2)*.72+.30*ss(.62,.9,g));a*=(.80+.40*g2)[...,None];o.a=a;o.r[:]=.62;o.hh=(g-.5)*2.6+(g2-.5)*1.3
    # odpryski wapna: spod spodu wychodzi czarne drewno
    m=ss(.600,.645,fbm(o.P*[1,1,.32],64,6+sd)+.12*np.abs(g-.5));o.put(m*.82,mx(H3('#3a2a1b')*np.ones_like(o.a),H3('#1c120b'),g),.74,-1.1);o.a=o.a*(.42+.58*ss(-.20,.10,o.z+.05*(n-.5)))[...,None]   # tył łba tonie w kudłach
    o.craq(.017,.0009,'#150c07',.7,-1.1,sd);return m
@pt
def p_turon(o):
    te=np.maximum(o.near('#cdbb8e',.10),0);gu=o.near('#4a2a20',.10);dk=o.near('#100a07',.05);ns=o.near('#3a322a',.05);W0=_kosc(o)
    # resztki dawnych malunków: wytarta rozeta na czole i kropki wzdłuż kości nosowej
    o.pj=(o.ax,o.z,o.N[...,1]>.30);ma=ss(.42,.60,fbm(o.P,48,33));o.put(many(o,[[(.0,.148+.040*i,.0040),(.026-.002*i,.166+.040*i,.0034)] for i in range(5)])*ma,'#5a1712',.6,.4);o.put(many(o,[[(.044+.006*math.sin(i*1.3),.11+.020*i,.0026)] for i in range(13)])*ma,'#1b1a22',.6,.4)
    Sd=np.abs(o.N[...,0])>.30;o.pj=(o.z,o.y,Sd);o.put(many(o,[[(.15+.22*t,-.004-.034*t+.006*math.sin(t*24),.0026) for t in np.linspace(0,1,80)]])*ma,'#5a1712',.6,.4);o.pj=None
    # sadza i zaschnięta czerń wokół oczodołów, nosa i dziąseł
    R=np.sqrt(((o.ax-.090)/1.15)**2+((o.y-.032)/1.)**2+((o.z-.088)/1.35)**2);n=fbm(o.P,40,21);o.put(ss(.074,.040,R+(n-.5)*.040)*.88,'#0c0705',.74);kr=vn(o.P*[1.6,.10,1.6],130,22);o.put(ss(.62,.80,kr)*ss(.100,.05,R)*ss(.045,-.03,o.y)*.75,'#120806',.40)
    Rn=np.sqrt((o.ax-.014)**2+((o.y+.018)/1.3)**2+((o.z-.375)/2.4)**2);o.put(ss(.036,.016,Rn+(n-.5)*.014)*.86,'#0d0705',.66)
    o.put(gu*.80,mx(H3('#4a221b')*np.ones_like(o.a),H3('#1c0c09'),ss(.3,.72,fbm(o.P,60,15))),.40,.5);t_=np.clip((-.080-o.y)/.060,0,1);o.put(te,mx(mx(H3('#4b2c16')*np.ones_like(o.a),H3('#c2ac78'),ss(.05,.42,t_)),H3('#e2d5b0'),ss(.55,1.,t_)*.6)*(.72+.5*fbm(o.P*[1,.2,1],160,12))[...,None],.24);o.hh+=te*(vn(o.P*[1,.12,1],420,14)-.5)*2.2
    o.put(ns,'#2a221b',.50);o.hh*=(1-ns);o.put(dk,'#060302',.85);_pekn(o,31,11);o.dirt('#0c0604',1.15,.80)
@pt
def p_jaw(o):
    te=o.near('#cdbb8e',.10);gu=o.near('#4a2a20',.10);tg=o.near('#4e1410',.08);_kosc(o,20)
    o.put(gu*.80,mx(H3('#4a221b')*np.ones_like(o.a),H3('#1c0c09'),ss(.3,.72,fbm(o.P,60,15))),.40,.5);t_=np.clip((o.y+.030)/.052,0,1);o.put(te,mx(mx(H3('#4b2c16')*np.ones_like(o.a),H3('#c2ac78'),ss(.05,.42,t_)),H3('#e2d5b0'),ss(.55,1.,t_)*.6)*(.72+.5*fbm(o.P*[1,.2,1],160,12))[...,None],.24)
    o.put(tg,mx(H3('#571712')*np.ones_like(o.a),H3('#1d0806'),ss(.30,.70,fbm(o.P,55,13))),.46);o.hh+=tg*(vn(o.P,300,14)-.5)*3.;_pekn(o,47,7);o.dirt('#0c0604',1.15,.80)
@pt
def p_face(o): pass
def paint(nm):
    """pole atlasu: kolor, wysokość, chropowatość"""
    o=Hit(nm);PT[nm](o);from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
    if not o.ok.all(): i=edt(~o.ok,return_distances=False,return_indices=True);o.a=o.a[tuple(i)];o.r=o.r[tuple(i)];o.hh=o.hh[tuple(i)]
    k=.42+.58*np.clip(o.ao*1.15,0,1);o.a=np.clip(o.a*np.where(o.ok,k,1)[...,None],0,1);return nm,o.a.astype('f4'),gf(o.hh,.7).astype('f4'),np.clip(o.r,0,1).astype('f4')
def twarz(w,h):
    """dolna część twarzy pod maską: rzut walcowy na głowę, blada skóra"""
    u,v=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h);th=(u-.5)*2*1.9;y=.12-v*.30;x=np.sin(th)*.082;P=np.stack([x,y,np.cos(th)*.09],-1);a=mx(H3('#cbb09a')*np.ones((h,w,3)),H3('#a9867a'),ss(.35,.75,fbm(P,30,2))*.45);ax=np.abs(x);fr=np.cos(th)>.2
    a=a*(.95+.10*vn(P,420,4))[...,None];a=mx(a,H3('#b8606a')*.9,np.exp(-(((ax-.040)/.017)**2+((y+.050)/.015)**2))*.28*fr);yl=-.0665
    up=np.abs(y-(yl+.0040)+.0032*(ax/.02)**2-.0010*np.exp(-((ax-.006)/.004)**2))-.0038*np.clip(1-(ax/.0235)**2,0,1)**.7;dn=np.abs(y-(yl-.0050)-.0030*(ax/.02)**2)-.0046*np.clip(1-(ax/.0205)**2,0,1)**.7;m=ss(.0007,-.0007,np.minimum(up,dn))*fr*(ax<.0235);a=mx(a,H3('#7c2028'),m*.92);a=mx(a,H3('#1c0808'),ss(.0011,.0004,np.abs(y-yl+.0014*(ax/.02)**2*-1))*fr*(ax<.0225));hh=m*1.2;r=np.where(m>.4,.34,.52)
    vv=fbm(P*[1.,.5,1.],70,9,3);a=mx(a,H3('#6a6a86'),ss(.012,.0,np.abs(vv-.5))*.22);a=mx(a,H3('#3a2a34'),np.exp(-(((ax-.032)/.024)**2+((y-.0)/.017)**2))*.55*fr);return a,hh,r
if __name__=='__main__':
    os.environ['MREG']='1';import multiprocessing as mp,etc
    from PIL import Image
    for f in[m_volto,m_domino]: pass
    for k in 'abc': m_volto(k)
    for k in 'bcts': m_domino(k)
    for f in(m_stork,m_goat,m_bear,m_crow,m_moon,m_cat,m_fox,m_owl,m_swan,m_butterfly,m_death,m_sun,m_hare,m_star,m_turon): f()
    for s,q in MREG.values(): q.setdefault('yc',0.)
    D='/home/user/w/mask/';os.makedirs(D,exist_ok=True);N=sys.argv[1:] or [k for k in MREG if k in PT]
    with mp.get_context('fork').Pool(4) as p:
        for nm,a,h,r in p.imap_unordered(paint,N,1): np.savez(D+nm+'.npz',a=a,h=h,r=r);print(nm,flush=True)
    al=np.ones((MH,MW,3),'f4')*.5;nr=np.zeros((MH,MW,3),'f4');nr[...,:2]=.5;nr[...,2]=.6
    def h2n(h,k): gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;l=1/np.sqrt(1+gx*gx+gy*gy);return np.stack([-gx*l,gy*l],2)
    for nm,(x,y,w,h) in MC.items():
        if nm=='face': a,hh,r=twarz(w,h)
        elif os.path.exists(D+nm+'.npz'): z=np.load(D+nm+'.npz');a,hh,r=z['a'],z['h'],z['r']
        else: print('brak',nm);continue
        r=np.where(np.abs(r-.10)<.012,.10,np.where(r<.25,.27,r));al[y:y+h,x:x+w]=a;nr[y:y+h,x:x+w,:2]=h2n(hh,.30)*.5+.5;nr[y:y+h,x:x+w,2]=r
    O='/home/user/ostatki/assets/t/';im=Image.fromarray((np.clip(al,0,1)*255+.5).astype('u1'));im.save('/home/user/w/tmp/maski.png');b=etc.save(im,O+'maski.json',255);n=Image.fromarray((np.clip(nr,0,1)*255+.5).astype('u1'));n.save('/home/user/w/tmp/maski_n.png');n=n.resize((MW//2,MH//2),Image.BOX);n.save(O+'maski.jpg',quality=86,subsampling=0,optimize=True);print('maski',b//1000,os.path.getsize(O+'maski.jpg')//1000)
