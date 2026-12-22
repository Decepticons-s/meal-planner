import math,random
def w(n,b): open(f'img/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 120 120">{b}</svg>')
sh='<ellipse cx="62" cy="106" rx="38" ry="6" fill="#1E1B16" opacity=".13"/>'
w('tomato',sh+'<path d="M60 30c30-9 48 10 48 34 0 26-20 42-48 42S12 90 12 64c0-24 18-43 48-34z" fill="#E0391F"/><path d="M96 38c8 7 12 16 12 26 0 26-20 42-48 42-14 0-26-4-35-11 44 6 72-16 71-57z" fill="#B92A14"/><path d="M26 52c3-9 9-13 17-14" stroke="#FF8A6B" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M60 34c-8-8-18-8-26-3 9 1 13 5 15 11 4-3 7-4 11-4s8 2 12 5c1-7 5-11 14-12-8-6-18-5-26 3z" fill="#2F8F4E"/><path d="M60 35c-1-8 1-14 6-19" stroke="#216B39" stroke-width="5" stroke-linecap="round" fill="none"/>')
w('pepper',sh+'<path d="M58 32c-22-10-42 4-40 30 2 24 14 44 26 44 7 0 9-4 16-4s9 4 16 4c13 0 25-20 26-44 1-26-20-40-44-30z" fill="#3C9E4B"/><path d="M84 32c14 5 19 16 18 30-1 24-13 44-26 44-7 0-9-4-16-4 18-12 28-38 24-70z" fill="#27793A"/><path d="M50 40c-5 18-4 40 2 58" stroke="#27793A" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M29 52c1-7 5-11 10-12" stroke="#A4DD8E" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M58 34c-1-10 2-18 12-21" stroke="#1C5A2B" stroke-width="8" stroke-linecap="round" fill="none"/>')
w('potato',sh+'<path d="M22 50c10-24 40-32 62-20 22 11 28 38 14 56-14 19-42 24-62 14C16 90 13 70 22 50z" fill="#D9A650"/><path d="M95 38c13 14 14 34 3 48-14 19-42 24-62 14-5-3-9-6-12-10 40 8 72-14 71-52z" fill="#B98434"/><g fill="#96682A"><ellipse cx="46" cy="50" rx="4" ry="2.5"/><ellipse cx="70" cy="44" rx="3" ry="2"/><ellipse cx="60" cy="70" rx="4" ry="2.5"/><ellipse cx="36" cy="74" rx="3" ry="2"/><ellipse cx="84" cy="66" rx="3" ry="2"/></g>')
w('onion',sh+'<path d="M60 14c2 14 8 20 22 28 18 10 24 22 22 36-3 18-22 28-44 28S19 96 16 78c-2-14 4-26 22-36 14-8 20-14 22-28z" fill="#A8447A"/><path d="M60 14c2 14 8 20 22 28 18 10 24 22 22 36-3 18-22 28-44 28 24-20 24-60 0-92z" fill="#862F5E"/><path d="M52 40C34 54 30 78 42 99M60 38c-6 18-6 44 0 66M70 42c16 16 18 38 8 58" stroke="#D98DB6" stroke-width="2.5" fill="none" stroke-linecap="round"/><path d="M50 106l-4 6m14-6v7m10-7l4 6" stroke="#B99A6B" stroke-width="3" stroke-linecap="round"/>')
w('mushroom',sh+'<path d="M44 58h32c-2 14 0 26 6 38 2 6-4 10-22 10s-24-4-22-10c6-12 8-24 6-38z" fill="#F3E6D2"/><path d="M64 58h12c-2 14 0 26 6 38 2 6-4 10-22 10 10-12 8-30 4-48z" fill="#D9C4A5"/><path d="M12 58c0-26 20-42 48-42s48 16 48 42c0 10-12 12-48 12S12 68 12 58z" fill="#C9A27A"/><path d="M86 23c14 7 22 20 22 35 0 10-12 12-48 12-16 0-27 0-35-2 40 0 64-14 61-45z" fill="#A67E56"/><path d="M27 46c4-8 10-13 18-15" stroke="#EBD3B4" stroke-width="6" stroke-linecap="round" fill="none"/>')
w('egg',sh+'<path d="M60 14c22 0 38 34 38 56 0 22-16 36-38 36S22 92 22 70c0-22 16-56 38-56z" fill="#F0B98A"/><path d="M78 24c12 11 20 31 20 46 0 22-16 36-38 36-12 0-22-4-29-12 34 6 56-26 47-70z" fill="#DB9A66"/><path d="M36 58c2-10 6-17 11-22" stroke="#FFE3C9" stroke-width="7" stroke-linecap="round" fill="none"/>')
w('beef',sh+'<path d="M14 52c2-20 24-28 50-26 28 2 44 16 44 36 0 24-20 40-48 40S10 80 14 52z" fill="#8F1F1B"/><path d="M14 48c2-20 24-28 50-26 28 2 44 14 44 32 0 22-20 36-48 36S10 74 14 48z" fill="#C8382F"/><g stroke="#F9D7C6" stroke-width="6" stroke-linecap="round" fill="none"><path d="M28 48c14-10 30-10 44-4s20 4 26 0"/><path d="M30 66c12-8 24-6 34 0s20 4 28-2"/></g><path d="M46 80c8-3 14-2 22 1" stroke="#F9D7C6" stroke-width="4" stroke-linecap="round" fill="none"/>')
w('pork',sh+'<path d="M12 70c0-16 14-24 34-30s46-14 58 0c10 14-2 36-24 48-26 14-68 12-68-18z" fill="#C9605F"/><path d="M12 64c0-16 14-24 34-30s46-14 58 0c10 14-2 34-24 44-26 14-68 14-68-14z" fill="#EF9B94"/><path d="M30 64c14-12 40-12 58-26M34 76c16-2 34-8 46-18" stroke="#FBD5CE" stroke-width="5" stroke-linecap="round" fill="none"/>')
w('scallion','<g fill="none" stroke-linecap="round"><path d="M42 104C44 70 34 44 22 18" stroke="#3C9E4B" stroke-width="9"/><path d="M56 104c2-34 2-60-2-92" stroke="#2F8F4E" stroke-width="9"/><path d="M70 104c0-34 10-60 26-86" stroke="#27793A" stroke-width="9"/><path d="M42 104c1-9 1-17 0-26M56 104c1-9 1-17 1-26M70 104c0-9 1-17 3-26" stroke="#F4F3E2" stroke-width="10"/></g><rect x="34" y="74" width="46" height="9" rx="4" fill="#E0391F"/>')
def dish(n,base,parts,seed,rim='#FFFFFF',edge='#DAD5CB'):
    random.seed(seed); b='<ellipse cx="63" cy="65" rx="54" ry="53" fill="#1E1B16" opacity=".14"/>'
    b+=f'<circle cx="60" cy="60" r="54" fill="{edge}"/><circle cx="59" cy="59" r="53" fill="{rim}"/><circle cx="60" cy="60" r="42" fill="{edge}"/><circle cx="60" cy="61" r="40" fill="{base}"/>'
    pts=[]
    for f,c in parts:
        for i in range(c):
            for _ in range(60):
                r=33*math.sqrt(random.random());a=random.random()*6.283;x,y=60+r*math.cos(a),60+r*math.sin(a)
                if all((x-p)**2+(y-q)**2>70 for p,q in pts[-14:]): break
            pts.append((x,y)); b+=f'<g transform="translate({x:.0f} {y:.0f}) rotate({random.randint(0,350)})">{f}</g>'
    w(n,b)
wedge='<path d="M-11 5a12 12 0 0 1 22 0z" fill="#E0391F"/><path d="M-7 3a8 8 0 0 1 14 0z" fill="#FF7D5C"/>'
meat='<rect x="-10" y="-7" width="20" height="15" rx="4" fill="#5E2412"/><rect x="-10" y="-8" width="20" height="13" rx="4" fill="#8E3D20"/><path d="M-6-2h11" stroke="#D59570" stroke-width="2.5" stroke-linecap="round"/>'
ring='<circle r="2.6" fill="none" stroke="#3FA252" stroke-width="2"/>'
egg='<path d="M-14 0c0-10 9-11 15-9s14 1 13 9-8 10-14 9-14 0-14-9z" fill="#F2B41C"/><path d="M-10-2c2-6 8-5 11-4s8 1 8 4-6 4-9 3-10 2-10-3z" fill="#FFDD66"/>'
def strip(c,d,l=26,t=5): return f'<rect x="{-l/2}" y="{-t/2+1}" width="{l}" height="{t}" rx="2.5" fill="{d}"/><rect x="{-l/2}" y="{-t/2}" width="{l}" height="{t-1.5}" rx="2" fill="{c}"/>'
pep=strip('#57B45B','#27793A');pot=strip('#F8DC83','#D3A63E',30,4.5);por=strip('#D58C6C','#A25A3D',24,7)
cube='<rect x="-8" y="-7" width="16" height="14" rx="3" fill="#C98F2F"/><rect x="-8" y="-8" width="16" height="12" rx="3" fill="#EDBE59"/>'
mush='<path d="M-11 1c0-9 22-9 22 0 0 4-6 3-7 3v7h-8V4c-1 0-7 1-7-3z" fill="#B98E62"/><path d="M-8 0c0-5 16-5 16 0 0 2-5 2-6 2v7h-4V2c-1 0-6 0-6-2z" fill="#F6EAD6"/>'
oni='<path d="M-13 4a13 13 0 0 1 26 0" fill="none" stroke="#B95A8C" stroke-width="4"/><path d="M-9 4a9 9 0 0 1 18 0" fill="none" stroke="#F3DCE8" stroke-width="3.5"/>'
dish('d_niunan','#B8341A',[(wedge,7),(meat,9),(cube,5),(ring,8)],3)
dish('d_fanqiedan','#E8743A',[(egg,9),(wedge,8),(egg,3),(ring,9)],5)
dish('d_rousi','#7A3A1E',[(por,14),(pep,18),(por,8)],7)
dish('d_tudousi','#E9C762',[(pot,26),(pep,8),(pot,8)],9)
dish('d_yangcongdan','#EBC04E',[(egg,9),(oni,10),(egg,3),(ring,6)],11)
dish('d_koumotang','#F0E0BC',[(mush,10),(por,6),(ring,12)],13,'#2C4A6B','#1C334D')
# 新动线用到的
w('tofu',sh+'<path d="M16 48l46-20 44 18v40l-46 22-44-20z" fill="#F7EFD9"/><path d="M60 68l46-22v40l-46 22z" fill="#D9CBA6"/><path d="M16 48l44 20v40L16 88z" fill="#EADFC2"/><path d="M30 48l30-13" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>')
w('chives','<g fill="none" stroke-linecap="round" stroke-width="6">'+''.join(f'<path d="M{44+i*5} 106C{44+i*5} 74 {38+i*6} 44 {18+i*13} {16+abs(3-i)*4}" stroke="{["#1F6E38","#2F8F4E","#46A85A"][i%3]}"/>' for i in range(7))+'</g><rect x="36" y="76" width="46" height="9" rx="4" fill="#E0391F"/>')
w('sprouts',sh+'<g fill="none" stroke-linecap="round">'+''.join(f'<path d="M{20+i*9} {92-(i%3)*6}c{4+i%2*8}-22 {-8+i%3*6}-34 {2+i%4*3}-52" stroke="{["#FFFFFF","#F1EAD6"][i%2]}" stroke-width="6"/><circle cx="{22+i*9+i%4*3}" cy="{38-(i%3)*6}" r="5" fill="#E9BE3A"/>' for i in range(9))+'</g><path d="M14 78h92l-10 26H24z" fill="#2C4A6B"/><path d="M80 78h26l-10 26H72z" fill="#1C334D"/>')
tofu='<rect x="-9" y="-8" width="18" height="17" rx="3" fill="#D9CBA6"/><rect x="-9" y="-9" width="18" height="15" rx="3" fill="#FBF5E4"/>'
spr=strip('#FFFFFF','#CFC5A8',28,4);chv=strip('#46A85A','#1F6E38',20,4.5)
dish('d_doufu','#E8963A',[(egg,7),(tofu,7),(meat,6),(ring,10)],17,'#3A3733','#23211E')
dish('d_douya','#D9CDA8',[(spr,18),(meat,7),(chv,12),(spr,6)],19)
dish('d_jiucaidan','#E2B53C',[(egg,10),(chv,20),(egg,3)],23)
# 宣传页用到的
w('bag','<path d="M22 46h76l6 66H16z" fill="#C98F4E"/><path d="M78 46h20l6 66H84z" fill="#A9733A"/><path d="M22 46h76l1 9H21z" fill="#E0AC6C"/><path d="M44 58c0 20 32 20 32 0" fill="none" stroke="#7A4F22" stroke-width="4" stroke-linecap="round"/><circle cx="52" cy="92" r="11" fill="#E0391F"/><path d="M47 92l4 4 7-8" stroke="#FFFFFF" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
