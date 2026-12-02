"""Flat hand-drawn-style icon set for the dictators video (black outline, flat fills), rendered to transparent PNG."""
import json
K = 'stroke="#222" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'
k = 'stroke="#222" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
G1, G2, GO, GD = '#8BC48A', '#5E9E5C', '#F2C94C', '#D9A81E'
def bill(x, y, w=230, h=110, rot=0):
    return (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{G1}" {K}/>'
            f'<rect x="{x+16}" y="{y+16}" width="{w-32}" height="{h-32}" rx="6" fill="none" stroke="{G2}" stroke-width="4"/>'
            f'<circle cx="{x+w/2}" cy="{y+h/2}" r="{h*0.26}" fill="{G2}"/><text x="{x+w/2}" y="{y+h/2+11}" font-size="34" font-family="Arial Black,Arial" font-weight="900" text-anchor="middle" fill="{G1}">$</text></g>')
I = {}
I['cash'] = '<svg viewBox="0 0 400 300">' + ''.join(bill(60 + i * 6, 170 - i * 22, 270, 110) for i in range(5)) + '</svg>'
I['cashbundle'] = ('<svg viewBox="0 0 400 260">' + bill(60, 70, 280, 130) + f'<rect x="170" y="62" width="60" height="146" fill="#F4EFE1" {K}/></svg>')
I['suitcase'] = ('<svg viewBox="0 0 420 360"><path d="M160 90 v-34 q0-14 14-14 h72 q14 0 14 14 v34" fill="none" {K}/>'.replace('{K}', K) +
                 f'<rect x="40" y="90" width="340" height="230" rx="22" fill="#8B5A2B" {K}/>' + bill(70, 110, 280, 80, -4) + bill(80, 150, 270, 80, 3) +
                 f'<rect x="40" y="200" width="340" height="120" rx="20" fill="#7A4B22" {K}/><rect x="180" y="190" width="60" height="30" rx="6" fill="{GO}" {k}/></svg>')
I['moneybag'] = (f'<svg viewBox="0 0 360 400"><path d="M140 110 q-20-60 40-70 q60 10 40 70" fill="#C9A26B" {K}/>'
                 f'<path d="M140 110 C40 170 40 360 180 360 C320 360 320 170 220 110 Z" fill="#C9A26B" {K}/><path d="M135 115 h90" {K}/>'
                 f'<text x="180" y="290" font-size="130" font-family="Arial Black,Arial" font-weight="900" text-anchor="middle" fill="#6B4E26">$</text></svg>')
def bar(x, y): return f'<path d="M{x} {y} l24 -40 h120 l24 40 z" fill="{GO}" {K}/><path d="M{x+24} {y-40} l14 -8 h120 l-14 8" fill="{GD}" {k}/>'
I['gold'] = '<svg viewBox="0 0 420 300">' + bar(40, 260) + bar(210, 260) + bar(125, 212) + '</svg>'
I['vault'] = (f'<svg viewBox="0 0 400 400"><rect x="30" y="30" width="340" height="340" rx="26" fill="#9AA3AD" {K}/>'
              f'<circle cx="200" cy="200" r="130" fill="#C3CAD1" {K}/><circle cx="200" cy="200" r="38" fill="#9AA3AD" {K}/>' +
              ''.join(f'<path d="M200 200 L{200+95*c} {200+95*s}" {K}/>' for c, s in [(1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, -.7)]) +
              ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#555"/>' for x, y in [(60, 60), (340, 60), (60, 340), (340, 340)]) + '</svg>')
def bank(flag=''):
    cols = ''.join(f'<rect x="{x}" y="150" width="30" height="160" fill="#EDE7DA" {k}/>' for x in (80, 145, 210, 275))
    return (f'<svg viewBox="0 0 400 380"><path d="M30 140 L200 40 L370 140 Z" fill="#EDE7DA" {K}/><rect x="45" y="140" width="310" height="18" fill="#D8D0BF" {K}/>'
            f'{cols}<rect x="40" y="310" width="320" height="22" fill="#D8D0BF" {K}/><rect x="25" y="332" width="350" height="22" fill="#C9C0AC" {K}/>{flag}</svg>')
I['bank'] = bank()
I['swissbank'] = bank(f'<rect x="165" y="78" width="70" height="50" fill="#D52B1E" {k}/><path d="M200 88 v30 M185 103 h30" stroke="#fff" stroke-width="9"/>')
I['gavel'] = (f'<svg viewBox="0 0 420 360"><rect x="60" y="290" width="240" height="40" rx="8" fill="#8B5A2B" {K}/>'
              f'<g transform="rotate(-35 220 160)"><rect x="200" y="140" width="190" height="34" rx="10" fill="#A0522D" {K}/>'
              f'<rect x="120" y="80" width="90" height="150" rx="18" fill="#8B4513" {K}/><rect x="112" y="100" width="106" height="20" fill="#6B3410" {k}/>'
              f'<rect x="112" y="190" width="106" height="20" fill="#6B3410" {k}/></g></svg>')
I['frozen'] = (f'<svg viewBox="0 0 400 400"><rect x="40" y="60" width="320" height="300" rx="30" fill="#BFE6F7" opacity=".95" {K}/>'
               f'<path d="M70 110 l40 -20 M300 330 l30 -30" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
               f'<path d="M150 200 v-40 a50 50 0 0 1 100 0 v40" fill="none" stroke="#666" stroke-width="16"/>'
               f'<rect x="125" y="195" width="150" height="120" rx="14" fill="{GO}" {K}/><circle cx="200" cy="245" r="14" fill="#222"/><rect x="194" y="250" width="12" height="35" fill="#222"/></svg>')
I['hourglass'] = (f'<svg viewBox="0 0 300 400"><rect x="40" y="25" width="220" height="30" rx="8" fill="#8B5A2B" {K}/><rect x="40" y="345" width="220" height="30" rx="8" fill="#8B5A2B" {K}/>'
                  f'<path d="M70 55 C70 150 140 170 150 200 C160 230 230 250 230 345 H70 C70 250 140 230 150 200 C160 170 230 150 230 55 Z" fill="#E8F4FB" {K}/>'
                  f'<path d="M95 330 Q150 260 205 330 Z" fill="{GO}"/><path d="M110 90 h80 Q150 150 150 190 Q150 150 110 90" fill="{GO}"/><path d="M150 200 v120" stroke="{GD}" stroke-width="4" stroke-dasharray="6 8"/></svg>')
I['plane'] = (f'<svg viewBox="0 0 480 260"><path d="M60 130 C60 105 100 95 140 95 H380 C430 95 460 115 460 130 C460 145 430 160 380 160 H140 C100 160 60 150 60 130 Z" fill="#F4F6F8" {K}/>'
              f'<path d="M230 120 L170 30 H210 L300 120 Z" fill="#C7D0D9" {K}/><path d="M230 145 L170 235 H210 L300 145 Z" fill="#C7D0D9" {K}/>'
              f'<path d="M80 115 L50 60 H80 L120 110 Z" fill="#C7D0D9" {K}/>' + ''.join(f'<circle cx="{x}" cy="122" r="8" fill="#5A7FA6"/>' for x in range(170, 400, 34)) +
              f'<path d="M420 112 q25 8 30 18" stroke="#5A7FA6" stroke-width="10" fill="none"/></svg>')
I['apartment'] = (f'<svg viewBox="0 0 340 420"><rect x="50" y="40" width="240" height="360" fill="#EADFCB" {K}/><path d="M40 40 H300 L280 15 H60 Z" fill="#6B7A8F" {K}/>' +
                  ''.join(f'<rect x="{x}" y="{y}" width="44" height="50" fill="#9CC6E0" {k}/>' for y in range(70, 330, 70) for x in (80, 148, 216)) +
                  f'<rect x="140" y="330" width="60" height="70" fill="#7A4B22" {K}/></svg>')
I['villa'] = (f'<svg viewBox="0 0 460 340"><rect x="70" y="150" width="300" height="160" fill="#F7EBD6" {K}/><path d="M50 160 L220 70 L390 160 Z" fill="#C8553D" {K}/>'
              f'<rect x="120" y="190" width="50" height="50" fill="#9CC6E0" {k}/><rect x="270" y="190" width="50" height="50" fill="#9CC6E0" {k}/><rect x="195" y="230" width="50" height="80" fill="#7A4B22" {k}/>'
              f'<path d="M410 310 Q400 200 420 130" fill="none" stroke="#8B5A2B" stroke-width="14"/><path d="M420 130 q-60 -10 -80 20 M420 130 q-40 -40 -80 -30 M420 130 q30 -45 10 -70 M420 130 q50 -20 30 30" fill="none" stroke="#3C8D40" stroke-width="16" stroke-linecap="round"/>'
              f'<path d="M20 312 H440" {K}/></svg>')
I['palace'] = (f'<svg viewBox="0 0 520 360"><rect x="40" y="160" width="440" height="160" fill="#F2E8D5" {K}/><path d="M200 160 Q260 40 320 160 Z" fill="{GO}" {K}/><path d="M260 70 v-30" {K}/>'
               f'<rect x="30" y="150" width="460" height="18" fill="#D8C9A8" {K}/>' + ''.join(f'<rect x="{x}" y="190" width="34" height="56" rx="17" fill="#9CC6E0" {k}/>' for x in (70, 130, 190, 300, 360, 420)) +
               ''.join(f'<rect x="{x}" y="262" width="34" height="40" fill="#9CC6E0" {k}/>' for x in (70, 130, 360, 420)) + f'<rect x="230" y="240" width="60" height="80" rx="30" fill="#7A4B22" {K}/><path d="M20 322 H500" {K}/></svg>')
I['diamond'] = (f'<svg viewBox="0 0 400 340"><path d="M90 60 H310 L380 140 L200 320 L20 140 Z" fill="#CDEFFF" {K}/><path d="M20 140 H380 M90 60 L140 140 L200 60 L260 140 L310 60 M140 140 L200 320 L260 140" fill="none" {k}/>'
                f'<path d="M110 80 l20 30" stroke="#fff" stroke-width="10" stroke-linecap="round"/></svg>')
I['crown'] = (f'<svg viewBox="0 0 420 340"><path d="M50 280 L30 90 L120 170 L210 50 L300 170 L390 90 L370 280 Z" fill="{GO}" {K}/><rect x="45" y="270" width="330" height="40" rx="8" fill="{GD}" {K}/>'
              f'<path d="M180 210 L210 175 L240 210 L210 250 Z" fill="#CDEFFF" {k}/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="#D0362C" {k}/>' for x, y in [(30, 90), (210, 50), (390, 90)]) +
              ''.join(f'<circle cx="{x}" cy="290" r="9" fill="#3C8D40" {k}/>' for x in (100, 160, 260, 320)) + '</svg>')
I['throne'] = (f'<svg viewBox="0 0 340 420"><path d="M70 230 V60 Q170 -10 270 60 V230" fill="{GO}" {K}/><path d="M110 210 V90 Q170 50 230 90 V210" fill="#B22222" {k}/>'
               f'<rect x="50" y="220" width="240" height="60" rx="12" fill="#B22222" {K}/><rect x="40" y="270" width="260" height="34" rx="8" fill="{GD}" {K}/>'
               f'<path d="M70 304 V390 M270 304 V390" stroke="{GD}" stroke-width="22" stroke-linecap="round"/><path d="M70 304 V390 M270 304 V390" fill="none" stroke="#222" stroke-width="4"/>'
               f'<circle cx="170" cy="40" r="16" fill="#CDEFFF" {k}/></svg>')
I['book'] = (f'<svg viewBox="0 0 340 420"><rect x="70" y="40" width="220" height="330" rx="8" fill="#F4EFE1" {K}/><rect x="50" y="30" width="220" height="330" rx="10" fill="#8C2F2F" {K}/>'
             f'<path d="M78 30 V360" stroke="#6E2222" stroke-width="10"/><rect x="100" y="110" width="140" height="18" rx="4" fill="#E8D9B5"/><rect x="100" y="140" width="110" height="12" rx="4" fill="#E8D9B5"/></svg>')
I['tv'] = (f'<svg viewBox="0 0 420 380"><path d="M160 70 L120 20 M260 70 L300 20" {K}/><rect x="30" y="70" width="360" height="260" rx="30" fill="#7A5230" {K}/>'
           f'<rect x="60" y="100" width="240" height="200" rx="24" fill="#3A4652" {K}/><path d="M90 130 q40 -10 60 10" stroke="#8EA2B5" stroke-width="10" fill="none" stroke-linecap="round"/>'
           f'<circle cx="345" cy="150" r="16" fill="#D8C9A8" {k}/><circle cx="345" cy="200" r="16" fill="#D8C9A8" {k}/><path d="M80 330 l-10 30 M340 330 l10 30" {K}/></svg>')
I['vhs'] = (f'<svg viewBox="0 0 440 280"><rect x="30" y="40" width="380" height="200" rx="14" fill="#2E2E2E" {K}/><rect x="80" y="70" width="280" height="80" rx="8" fill="#F4EFE1" {k}/>'
            f'<rect x="120" y="165" width="200" height="55" rx="8" fill="#555" {k}/><circle cx="165" cy="192" r="18" fill="#bbb" {k}/><circle cx="275" cy="192" r="18" fill="#bbb" {k}/>'
            f'<path d="M110 95 h220 M110 120 h150" stroke="#999" stroke-width="8" stroke-linecap="round"/></svg>')
I['truck'] = (f'<svg viewBox="0 0 560 300"><rect x="20" y="60" width="380" height="160" fill="#E8E2D2" {K}/><path d="M400 120 H470 L520 170 V220 H400 Z" fill="#C0392B" {K}/>'
              f'<path d="M420 135 H465 L500 170 H420 Z" fill="#9CC6E0" {k}/>' + ''.join(f'<circle cx="{x}" cy="235" r="30" fill="#333" {K}/><circle cx="{x}" cy="235" r="10" fill="#aaa"/>' for x in (80, 150, 330, 470)) +
              f'<text x="210" y="160" font-size="70" font-family="Arial Black,Arial" font-weight="900" text-anchor="middle" fill="#5E9E5C">$</text></svg>')
I['statue'] = (f'<svg viewBox="0 0 300 460"><rect x="60" y="380" width="180" height="60" fill="#D8D0BF" {K}/><path d="M80 380 L110 160 H190 L220 380 Z" fill="#C9C0AC" {K}/>'
               f'<circle cx="150" cy="70" r="30" fill="{GO}" {K}/><path d="M120 100 H180 L190 160 H110 Z" fill="{GO}" {K}/><path d="M180 108 L240 40" stroke="{GD}" stroke-width="16" stroke-linecap="round"/>'
               f'<path d="M180 108 L240 40" fill="none" stroke="#222" stroke-width="4"/><path d="M110 160 V150 M190 160 V150" {k}/>'
               + ''.join(f'<path d="M150 70 L{150+90*c} {70+90*s}" stroke="{GO}" stroke-width="5"/>' for c, s in [(0.94, -0.34), (0.5, -0.87), (-0.5, -0.87), (-0.94, -0.34)]) + '</svg>')
I['goldbread'] = (f'<svg viewBox="0 0 440 280"><path d="M40 200 C30 90 150 50 220 60 C300 50 420 90 400 200 Z" fill="{GO}" {K}/><rect x="40" y="190" width="360" height="40" rx="12" fill="{GD}" {K}/>'
                  + ''.join(f'<path d="M{x} 90 q20 40 0 80" fill="none" stroke="{GD}" stroke-width="10" stroke-linecap="round"/>' for x in (140, 200, 260, 320)) +
                  f'<path d="M90 120 q20 -30 50 -40" stroke="#FFF3B0" stroke-width="10" fill="none" stroke-linecap="round"/></svg>')
I['yacht'] = (f'<svg viewBox="0 0 520 300"><path d="M30 190 H490 L430 260 H90 Z" fill="#F4F6F8" {K}/><path d="M120 190 V140 H340 L390 190" fill="#F4F6F8" {K}/><path d="M170 140 V105 H290 L320 140" fill="#F4F6F8" {K}/>'
              + ''.join(f'<rect x="{x}" y="152" width="34" height="20" rx="5" fill="#5A7FA6"/>' for x in (140, 190, 240, 290)) +
              f'<path d="M30 270 q30 -15 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0" fill="none" stroke="#3A7BBF" stroke-width="8"/></svg>')
I['galleon'] = (f'<svg viewBox="0 0 460 400"><path d="M40 260 H420 L380 340 H90 Z" fill="#8B5A2B" {K}/><path d="M60 260 L60 220 H140 V260" fill="#A0522D" {k}/>'
                f'<path d="M230 260 V40" {K}/><path d="M150 70 Q230 60 310 70 Q320 140 310 200 Q230 190 150 200 Q140 140 150 70 Z" fill="#F4EFE1" {K}/>'
                + ''.join(f'<circle cx="{x}" cy="295" r="9" fill="#222"/>' for x in (130, 190, 250, 310)) + '</svg>')
I['lion'] = (f'<svg viewBox="0 0 400 380"><circle cx="200" cy="190" r="150" fill="#C8782A" {K}/><circle cx="200" cy="200" r="100" fill="{GO}" {K}/>'
             f'<circle cx="165" cy="180" r="10" fill="#222"/><circle cx="235" cy="180" r="10" fill="#222"/><path d="M185 225 L200 240 L215 225 Z" fill="#5A3A1A" {k}/>'
             f'<path d="M200 240 v15 q-20 20 -40 5 M200 255 q20 20 40 5" fill="none" {k}/><circle cx="120" cy="105" r="26" fill="{GO}" {K}/><circle cx="280" cy="105" r="26" fill="{GO}" {K}/></svg>')
I['chips'] = (f'<svg viewBox="0 0 420 320">' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="70" ry="24" fill="{c}" {K}/>' for x, y, c in
              [(130, 270, '#C0392B'), (130, 245, '#C0392B'), (130, 220, '#2C3E50'), (130, 195, '#C0392B'), (290, 270, '#2C3E50'), (290, 245, '#3C8D40'), (290, 220, '#2C3E50'), (210, 150, '#C0392B')])
              + f'<ellipse cx="210" cy="150" rx="40" ry="12" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="12 10"/></svg>')
I['calendar'] = (f'<svg viewBox="0 0 380 380"><rect x="40" y="60" width="300" height="290" rx="20" fill="#FFF" {K}/><rect x="40" y="60" width="300" height="80" rx="20" fill="#D0362C" {K}/>'
                 f'<path d="M110 40 V90 M270 40 V90" stroke="#555" stroke-width="16" stroke-linecap="round"/>'
                 + ''.join(f'<rect x="{x}" y="{y}" width="40" height="34" rx="4" fill="#E7EEF3"/>' for y in (165, 215, 265) for x in (70, 125, 180, 235, 290)) + '</svg>')
I['document'] = (f'<svg viewBox="0 0 320 400"><path d="M40 30 H220 L280 90 V370 H40 Z" fill="#FFF" {K}/><path d="M220 30 V90 H280" fill="#E7E2D6" {K}/>'
                 + ''.join(f'<path d="M80 {y} H{240 if y < 250 else 180}" stroke="#AAA" stroke-width="10" stroke-linecap="round"/>' for y in (130, 170, 210, 250)) +
                 f'<circle cx="210" cy="310" r="40" fill="#D0362C" {K}/><path d="M195 345 l-15 40 l25 -12 l10 22 l8 -40" fill="#D0362C" {k}/></svg>')
I['fax'] = (f'<svg viewBox="0 0 420 360"><path d="M120 120 V30 H300 V120" fill="#FFF" {K}/><path d="M150 60 H270 M150 90 H240" stroke="#AAA" stroke-width="8"/>'
            f'<rect x="40" y="120" width="340" height="190" rx="20" fill="#D8D8D0" {K}/><rect x="70" y="150" width="140" height="60" rx="8" fill="#9CC6E0" {k}/>'
            + ''.join(f'<rect x="{x}" y="{y}" width="34" height="26" rx="5" fill="#fff" {k}/>' for y in (150, 190, 230) for x in (240, 285, 330)) +
            f'<rect x="70" y="250" width="140" height="20" rx="6" fill="#555"/></svg>')
I['handcuffs'] = (f'<svg viewBox="0 0 440 300"><circle cx="120" cy="170" r="80" fill="none" stroke="#888" stroke-width="30"/><circle cx="120" cy="170" r="80" fill="none" {k}/><circle cx="120" cy="170" r="50" fill="none" {k}/>'
                  f'<circle cx="320" cy="170" r="80" fill="none" stroke="#888" stroke-width="30"/><circle cx="320" cy="170" r="80" fill="none" {k}/><circle cx="320" cy="170" r="50" fill="none" {k}/>'
                  + ''.join(f'<ellipse cx="{x}" cy="90" rx="16" ry="10" fill="none" stroke="#666" stroke-width="7"/>' for x in (195, 220, 245)) + '</svg>')
I['bars'] = (f'<svg viewBox="0 0 360 420"><rect x="20" y="20" width="320" height="380" fill="#E7EEF3" opacity=".0"/><rect x="20" y="20" width="320" height="30" fill="#777" {K}/><rect x="20" y="370" width="320" height="30" fill="#777" {K}/>'
             + ''.join(f'<rect x="{x}" y="50" width="18" height="320" fill="#999" {k}/>' for x in range(45, 330, 52)) + '</svg>')
I['earthquake'] = (f'<svg viewBox="0 0 420 340"><rect x="110" y="80" width="200" height="220" fill="#EADFCB" {K}/><path d="M100 90 H320 L300 60 H120 Z" fill="#6B7A8F" {K}/>'
                   f'<path d="M210 80 L190 150 L230 190 L200 250 L220 300" fill="none" stroke="#222" stroke-width="9"/>'
                   + ''.join(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#9CC6E0" {k}/>' for x, y in [(135, 110), (245, 110), (135, 220), (245, 220)]) +
                   f'<path d="M20 300 l40 -10 l30 15 l40 -20 l30 15 l60 -15 l40 15 l40 -15 l40 15 l40 -10" fill="none" stroke="#7A4B22" stroke-width="10"/>'
                   f'<path d="M60 150 q-20 20 0 40 M40 130 q-35 40 0 80 M360 150 q20 20 0 40 M380 130 q35 40 0 80" fill="none" stroke="#D0362C" stroke-width="8" stroke-linecap="round"/></svg>')
I['oil'] = (f'<svg viewBox="0 0 320 400"><rect x="60" y="60" width="200" height="300" rx="24" fill="#2E2E2E" {K}/><path d="M60 140 H260 M60 280 H260" stroke="#555" stroke-width="12"/>'
            f'<ellipse cx="160" cy="60" rx="100" ry="24" fill="#444" {K}/><path d="M160 180 C140 210 130 225 130 240 a30 30 0 0 0 60 0 C190 225 180 210 160 180 Z" fill="{GO}" {k}/></svg>')
I['skyscraper'] = (f'<svg viewBox="0 0 300 460"><path d="M150 20 L170 90 H130 Z" fill="#C9C0AC" {K}/><rect x="100" y="90" width="100" height="350" fill="#BFD3E2" {K}/><rect x="70" y="200" width="160" height="240" fill="#D7E4EE" {K}/>'
                   + ''.join(f'<rect x="{x}" y="{y}" width="22" height="28" fill="#5A7FA6"/>' for y in range(225, 420, 45) for x in (90, 130, 170, 205) if x < 220) + '</svg>')
I['bigbuilding'] = (f'<svg viewBox="0 0 560 340"><rect x="30" y="200" width="500" height="110" fill="#EDE7DA" {K}/><rect x="110" y="130" width="340" height="70" fill="#EDE7DA" {K}/><rect x="190" y="70" width="180" height="60" fill="#EDE7DA" {K}/><rect x="255" y="30" width="50" height="40" fill="#EDE7DA" {K}/>'
                    + ''.join(f'<rect x="{x}" y="230" width="22" height="50" fill="#9CC6E0" {k}/>' for x in range(55, 510, 40)) + ''.join(f'<rect x="{x}" y="150" width="20" height="34" fill="#9CC6E0" {k}/>' for x in range(130, 440, 36)) + '</svg>')
I['question'] = f'<svg viewBox="0 0 260 380"><text x="130" y="320" font-size="360" font-family="Arial Black,Arial" font-weight="900" text-anchor="middle" fill="#D0362C" stroke="#222" stroke-width="8">?</text></svg>'
I['globe'] = (f'<svg viewBox="0 0 380 380"><circle cx="190" cy="190" r="160" fill="#7FC4E8" {K}/><path d="M110 80 q40 20 30 60 q-30 20 -10 60 q30 10 20 60 q-30 20 -40 -20 q-40 -30 -40 -80 q10 -60 40 -80 Z" fill="#8BC48A" {k}/>'
              f'<path d="M230 60 q50 20 70 70 q-30 10 -40 50 q30 30 20 80 q-40 30 -60 -10 q-20 -40 0 -80 q-30 -50 10 -110 Z" fill="#8BC48A" {k}/></svg>')
I['euro'] = f'<svg viewBox="0 0 300 300"><circle cx="150" cy="150" r="125" fill="{GO}" {K}/><circle cx="150" cy="150" r="98" fill="none" stroke="{GD}" stroke-width="6"/><text x="150" y="198" font-size="140" font-family="Arial Black,Arial" font-weight="900" text-anchor="middle" fill="#7A5A10">€</text></svg>'
I['franc'] = f'<svg viewBox="0 0 300 300"><circle cx="150" cy="150" r="125" fill="#D9D9D9" {K}/><circle cx="150" cy="150" r="98" fill="none" stroke="#AAA" stroke-width="6"/><text x="150" y="190" font-size="100" font-family="Arial Black,Arial" font-weight="900" text-anchor="middle" fill="#555">CHF</text></svg>'
I['camera'] = (f'<svg viewBox="0 0 440 300"><rect x="40" y="90" width="260" height="160" rx="20" fill="#3A3A3A" {K}/><path d="M300 140 L400 90 V250 L300 200 Z" fill="#555" {K}/>'
               f'<circle cx="110" cy="70" r="40" fill="#555" {K}/><circle cx="220" cy="70" r="40" fill="#555" {K}/><circle cx="80" cy="130" r="12" fill="#D0362C"/></svg>')
I['family'] = (f'<svg viewBox="0 0 440 340">' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9AA3AD" {K}/><path d="M{x-r*1.5} {y+r*3.6} q0 -{r*2.4} {r*1.5} -{r*2.4} q{r*1.5} 0 {r*1.5} {r*2.4}" fill="#9AA3AD" {K}/>'
               for x, y, r in [(110, 90, 42), (330, 90, 42), (220, 150, 32)]) + '</svg>')
I['people'] = (f'<svg viewBox="0 0 480 300">' + ''.join(f'<circle cx="{x}" cy="{y}" r="30" fill="{c}" {K}/><path d="M{x-45} {y+130} q0 -85 45 -85 q45 0 45 85" fill="{c}" {K}/>'
               for x, y, c in [(80, 110, '#B0B8C1'), (180, 80, '#9AA3AD'), (290, 80, '#B0B8C1'), (400, 110, '#9AA3AD')]) + '</svg>')
I['soldier'] = (f'<svg viewBox="0 0 300 400"><path d="M70 400 V270 q0 -60 80 -60 q80 0 80 60 V400" fill="#6B7B4F" {K}/><circle cx="150" cy="150" r="55" fill="#E0B48C" {K}/>'
                f'<path d="M85 140 q0 -80 65 -80 q65 0 65 80 Z" fill="#556B2F" {K}/><path d="M220 230 L270 380" stroke="#333" stroke-width="16" stroke-linecap="round"/></svg>')
I['banker'] = (f'<svg viewBox="0 0 300 400"><path d="M60 400 V280 q0 -60 90 -60 q90 0 90 60 V400" fill="#2C3E50" {K}/><path d="M150 220 l-20 40 l20 140 l20 -140 Z" fill="#fff" {k}/><path d="M150 250 l-10 20 l10 70 l10 -70 Z" fill="#D0362C" {k}/>'
               f'<circle cx="150" cy="150" r="55" fill="#F0C9A0" {K}/><path d="M100 130 q10 -50 50 -50 q40 0 50 50 q-20 -20 -50 -20 q-30 0 -50 20 Z" fill="#555" {k}/>'
               f'<circle cx="130" cy="150" r="14" fill="none" {k}/><circle cx="170" cy="150" r="14" fill="none" {k}/><path d="M144 150 h12" {k}/></svg>')
I['judge'] = (f'<svg viewBox="0 0 340 400"><path d="M60 400 V280 q0 -60 110 -60 q110 0 110 60 V400" fill="#222" {K}/><circle cx="170" cy="150" r="55" fill="#F0C9A0" {K}/>'
              f'<path d="M110 160 q-30 -10 -20 -50 q0 -40 80 -45 q80 5 80 45 q10 40 -20 50 q0 -40 -60 -40 q-60 0 -60 40 Z" fill="#F4F4F4" {k}/><rect x="40" y="300" width="260" height="100" fill="#8B5A2B" {K}/></svg>')
I['protest'] = (f'<svg viewBox="0 0 480 360"><rect x="140" y="30" width="200" height="120" rx="8" fill="#FFF" {K}/><path d="M240 150 V250" stroke="#8B5A2B" stroke-width="14"/><path d="M175 75 H305 M190 105 H290" stroke="#D0362C" stroke-width="12" stroke-linecap="round"/>'
                + ''.join(f'<circle cx="{x}" cy="{y}" r="28" fill="{c}" {K}/><path d="M{x-42} {y+110} q0 -75 42 -75 q42 0 42 75" fill="{c}" {K}/>' for x, y, c in [(80, 230, '#B0B8C1'), (240, 220, '#9AA3AD'), (400, 230, '#B0B8C1')]) + '</svg>')
I['percent1'] = f'<svg viewBox="0 0 380 260"><text x="190" y="215" font-size="230" font-family="Arial Black,Arial" font-weight="900" text-anchor="middle" fill="#5E9E5C" stroke="#222" stroke-width="7">1%</text></svg>'
# ---------- flags (simplified, outlined) ----------
def flag(inner, w=300, h=200): return f'<svg viewBox="-8 -8 {w+16} {h+16}"><clipPath id="c"><rect width="{w}" height="{h}" rx="6"/></clipPath><g clip-path="url(#c)">{inner}</g><rect width="{w}" height="{h}" rx="6" fill="none" {K}/></svg>'
def hs(cols): n = len(cols); return ''.join(f'<rect y="{200*i/n}" width="300" height="{200/n+1}" fill="{c}"/>' for i, c in enumerate(cols))
def vs(cols): n = len(cols); return ''.join(f'<rect x="{300*i/n}" width="{300/n+1}" height="200" fill="{c}"/>' for i, c in enumerate(cols))
def star(cx, cy, r, c='#fff'):
    import math
    p = ' '.join(f'{cx+(r if i%2==0 else r*.4)*math.sin(math.pi*i/5):.1f},{cy-(r if i%2==0 else r*.4)*math.cos(math.pi*i/5):.1f}' for i in range(10))
    return f'<polygon points="{p}" fill="{c}"/>'
F = {}
F['bavaria'] = flag('<rect width="300" height="200" fill="#fff"/>' + ''.join(f'<path d="M{x} {y} l25 -15 l25 15 l-25 15 z" fill="#3A8FD6"/>' for y in range(0, 230, 30) for x in range((y // 30 % 2) * 25 - 25, 320, 50)))
F['cuba'] = flag(hs(['#002A8F', '#fff', '#002A8F', '#fff', '#002A8F']) + '<path d="M0 0 L170 100 L0 200 Z" fill="#CF142B"/>' + star(55, 100, 32))
F['car'] = flag(hs(['#003082', '#fff', '#289728', '#FFCE00']) + '<rect x="125" width="50" height="200" fill="#D21034"/>' + star(40, 25, 20, '#FFCE00'))
F['haiti'] = flag(hs(['#00209F', '#D21034']) + '<rect x="110" y="70" width="80" height="60" fill="#fff"/>')
F['philippines'] = flag(hs(['#0038A8', '#CE1126']) + '<path d="M0 0 L173 100 L0 200 Z" fill="#fff"/><circle cx="58" cy="100" r="22" fill="#FCD116"/>' + star(18, 22, 11, '#FCD116') + star(18, 178, 11, '#FCD116') + star(145, 100, 11, '#FCD116'))
F['panama'] = flag('<rect width="150" height="100" fill="#fff"/><rect x="150" width="150" height="100" fill="#DA121A"/><rect y="100" width="150" height="100" fill="#072357"/><rect x="150" y="100" width="150" height="100" fill="#fff"/>' + star(75, 50, 26, '#072357') + star(225, 150, 26, '#DA121A'))
F['romania'] = flag(vs(['#002B7F', '#FCD116', '#CE1126']))
F['chile'] = flag(hs(['#fff', '#D52B1E']) + '<rect width="100" height="100" fill="#0039A6"/>' + star(50, 50, 30))
F['zaire'] = flag('<rect width="300" height="200" fill="#00A651"/><circle cx="150" cy="100" r="60" fill="#FCD116"/><path d="M150 70 q-15 25 0 40 q15 -15 0 -40 Z M140 120 h20 v25 h-20 Z" fill="#D21034"/>')
F['indonesia'] = flag(hs(['#CE1126', '#fff']))
F['nigeria'] = flag(vs(['#008751', '#fff', '#008751']))
F['peru'] = flag(vs(['#D91023', '#fff', '#D91023']))
F['iraq'] = flag(hs(['#CE1126', '#fff', '#000']) + star(90, 100, 18, '#007A3D') + star(150, 100, 18, '#007A3D') + star(210, 100, 18, '#007A3D'))
F['turkmenistan'] = flag('<rect width="300" height="200" fill="#00843D"/><rect x="45" width="55" height="200" fill="#D22630"/>' + ''.join(f'<rect x="55" y="{y}" width="35" height="22" rx="6" fill="#F4C45A"/>' for y in range(12, 190, 36)) + '<circle cx="150" cy="55" r="26" fill="#fff"/><circle cx="160" cy="50" r="24" fill="#00843D"/>')
F['tunisia'] = flag('<rect width="300" height="200" fill="#E70013"/><circle cx="150" cy="100" r="55" fill="#fff"/><circle cx="150" cy="100" r="36" fill="#E70013"/><circle cx="160" cy="100" r="30" fill="#fff"/>' + star(165, 100, 18, '#E70013'))
F['egypt'] = flag(hs(['#CE1126', '#fff', '#000']) + '<path d="M150 80 l-15 10 l5 25 l10 5 l10 -5 l5 -25 Z" fill="#C09300"/>')
F['libya'] = flag('<rect width="300" height="200" fill="#239E46"/>')
F['ukraine'] = flag(hs(['#0057B7', '#FFD700']))
F['sudan'] = flag(hs(['#D21034', '#fff', '#000']) + '<path d="M0 0 L110 100 L0 200 Z" fill="#007229"/>')
F['syria'] = flag(hs(['#CE1126', '#fff', '#000']) + star(110, 100, 18, '#007A3D') + star(190, 100, 18, '#007A3D'))
F['swiss'] = flag('<rect width="300" height="200" fill="#D52B1E"/><path d="M150 50 V150 M100 100 H200" stroke="#fff" stroke-width="32"/>')
F['russia'] = flag(hs(['#fff', '#0039A6', '#D52B1E']))
F['france'] = flag(vs(['#0055A4', '#fff', '#EF4135']))
F['usa'] = flag(hs(['#B22234', '#fff'] * 6 + ['#B22234']) + '<rect width="130" height="108" fill="#3C3B6E"/>' + ''.join(star(14 + 22 * i, 14 + 20 * j, 6) for j in range(5) for i in range(6)))
F['saudi'] = flag('<rect width="300" height="200" fill="#006C35"/><path d="M80 140 H220 l10 -6" stroke="#fff" stroke-width="8" fill="none"/><path d="M90 70 q30 -20 60 0 t60 0" stroke="#fff" stroke-width="8" fill="none"/>')
F['belgium'] = flag(vs(['#000', '#FAE042', '#ED2939']))
F['dominican'] = flag('<rect width="150" height="100" fill="#002D62"/><rect x="150" width="150" height="100" fill="#CE1126"/><rect y="100" width="150" height="100" fill="#CE1126"/><rect x="150" y="100" width="150" height="100" fill="#002D62"/><path d="M150 0 V200 M0 100 H300" stroke="#fff" stroke-width="34"/>')
F['spain'] = flag(hs(['#AA151B', '#F1BF00', '#F1BF00', '#AA151B']))
F['portugal'] = flag('<rect width="300" height="200" fill="#FF0000"/><rect width="120" height="200" fill="#006600"/><circle cx="120" cy="100" r="36" fill="#FFCC00"/>')
F['morocco'] = flag('<rect width="300" height="200" fill="#C1272D"/>' + star(150, 100, 50, '#006233'))
F['japan'] = flag('<rect width="300" height="200" fill="#fff"/><circle cx="150" cy="100" r="58" fill="#BC002D"/>')
F['lebanon'] = flag(hs(['#ED1C24', '#fff', '#fff', '#ED1C24']) + '<path d="M150 55 L190 140 H110 Z" fill="#00A651"/>')
F['uk'] = flag('<rect width="300" height="200" fill="#012169"/><path d="M0 0 L300 200 M300 0 L0 200" stroke="#fff" stroke-width="40"/><path d="M0 0 L300 200 M300 0 L0 200" stroke="#C8102E" stroke-width="14"/><path d="M150 0 V200 M0 100 H300" stroke="#fff" stroke-width="60"/><path d="M150 0 V200 M0 100 H300" stroke="#C8102E" stroke-width="34"/>')
for kk, v in F.items(): I['flag_' + kk] = v
json.dump(I, open('icons/icons.json', 'w'))
print(len(I), 'icons')
