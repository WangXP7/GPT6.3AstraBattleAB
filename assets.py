from pathlib import Path
def ship(name,n,colors,wing,body):
 defs=''
 for i,c in enumerate(colors):
  defs+=f'<linearGradient id="g{i}" x2=".25" y2="1">'+''.join(f'<stop offset="{j/(len(c)-1)}" stop-color="#{v}"/>' for j,v in enumerate(c.split()))+'</linearGradient>' if False else ''
  z=c.split()
  defs+=f'<linearGradient id="g{i}" x2=".24" y2="1">'+''.join(f'<stop offset="{j/(len(z)-1)}" stop-color="#{v}"/>' for j,v in enumerate(z))+'</linearGradient>'
 def paths(a):
  return ''.join(f'<path fill="url(#g{k})" d="{d}"/>' for k,d in a)
 Path(name+'.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}"><defs>{defs}<filter id="lit" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="5"/></filter><g id="wing">{paths(wing)}</g></defs><use href="#wing"/><use href="#wing" transform="translate(0 {n}) scale(1 -1)"/>{body}</svg>')
ship('pilot',200,['ffffff b9dbef 527aa9','465883 101831 030621','72faff 0574ec 1831ab','ffffff 43ffff 00aaff'],[
(1,'M18 100L41 67 18 9 110 67 188 98 190 101Z'),(0,'M22 12L111 68 61 75Z'),(2,'M29 21L78 63 58 56Z'),(0,'M12 50L79 58 94 64 32 64Z'),(1,'M29 65L88 63 137 81 39 84Z'),(2,'M32 66L84 66 118 76 41 78Z'),(3,'M32 69L78 70 31 74Z'),(0,'M47 78L116 73 197 100 47 101Z'),(1,'M14 83L82 80 123 100 22 100Z'),(2,'M21 83L64 85 99 98 28 94Z'),(3,'M24 87L27 98 1 97Z')],'''<path fill="url(#g0)" d="M48 100L105 80 198 100 105 120Z"/><path fill="url(#g1)" d="M79 100Q108 72 155 100Q108 128 79 100"/><path fill="url(#g3)" d="M92 98Q111 83 145 99L110 104Z"/><path fill="url(#g2)" d="M29 100L76 91 95 100 76 109Z"/>''')
ship('boss',400,['afb3cd 555476 242339 100d23','464260 171226 060515','ffca72 ff492d 7c102c','ffffff fff38f ff6e21'],[
(1,'M48 144L118 55 260 9 365 85 303 126 395 195 305 181 275 205 105 205Z'),(0,'M95 157L139 51 259 8 331 52 218 51Z'),(2,'M115 133L161 55 244 26 176 64Z'),(0,'M176 103L244 62 363 85 292 140Z'),(1,'M210 96L260 74 351 87 272 99Z'),(2,'M225 93L265 82 323 87Z'),(0,'M237 137L302 131 392 193 282 161Z'),(2,'M286 144L320 152 370 183Z'),(1,'M5 181L55 100 180 72 143 145 74 146Z'),(0,'M5 181L54 94 179 68 100 118 61 126Z'),(2,'M19 169L69 124 119 116 84 138Z'),(3,'M37 153L69 129 89 128Z'),(0,'M105 163L147 99 227 85 278 119 285 197 251 180 184 122Z'),(2,'M109 169L140 133 191 115 152 143Z')],''.join(f'<circle cx="200" cy="200" r="{r}" fill="{c}" {x}/>' for r,c,x in [(82,'url(#g1)',''),(75,'none','stroke="#9d859d" stroke-dasharray="28 6" stroke-width="5"'),(65,'none','stroke="#ff522c" stroke-dasharray="6 5" stroke-width="7"'),(52,'url(#g0)',''),(43,'#1b0719',''),(38,'#ff3400','filter="url(#lit)"'),(32,'url(#g2)',''),(22,'url(#g3)','')])+ '<path d="M140 200L200 193 260 200 200 207Z" fill="white"/>')
