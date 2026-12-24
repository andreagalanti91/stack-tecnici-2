"""Disegno animato della home di Hospital Consulting: i controlli su un monitor paziente.
Il tracciato lo muove hospital.js; le fasi (0-4) accendono i gruppi con data-f."""


def monitor_piccolo(x, y, segnato):
    c = '#ed1b2f' if segnato else '#8fb3b0'
    corpo = f'<g transform="translate({x} {y})"><rect width="112" height="88" rx="9" fill="#f7faf9" stroke="{c}" stroke-width="{5 if segnato else 2}"/><rect x="12" y="12" width="88" height="54" rx="3" fill="#06302f"/><path d="M18 42h18l5-16 7 28 6-12h38" fill="none" stroke="{"#ff8d97" if segnato else "#58d3a4"}" stroke-width="3"/>'
    return corpo + '<rect x="40" y="73" width="32" height="6" rx="3" fill="#b9cecc"/></g>'


GRIGLIA = ''.join(monitor_piccolo(56 + 140 * c, 64 + 124 * r, (r, c) in ((0, 3), (2, 1), (3, 4))) for r in range(4) for c in range(6))

SVG = f'''<svg id="giro" viewBox="0 0 900 600" data-fase="0" role="img" aria-label="Disegno di un monitor paziente durante i controlli">
<defs><linearGradient id="sc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#dbe6e5"/></linearGradient><clipPath id="sch"><rect x="312" y="122" width="376" height="236" rx="6"/></clipPath></defs>
<rect width="900" height="600" fill="#d3e4e2"/><rect y="478" width="900" height="122" fill="#bcd3d0"/>
<g data-f="0 1 2 3">
<ellipse cx="520" cy="482" rx="230" ry="15" fill="#06302f" opacity=".16"/>
<path d="M470 420h100l22 58H448z" fill="#a9c1be"/><rect x="418" y="466" width="204" height="17" rx="8" fill="#8dabA8"/>
<path d="M440 84c0-22 14-32 34-32h92c20 0 34 10 34 32" fill="none" stroke="#a9c1be" stroke-width="15"/>
<rect x="284" y="78" width="472" height="346" rx="26" fill="url(#sc)" stroke="#a9c1be" stroke-width="2"/>
<rect x="306" y="116" width="388" height="248" rx="10" fill="#042221"/>
<g clip-path="url(#sch)"><path d="M312 170h376M312 230h376M312 290h376M390 122v236M470 122v236M550 122v236" stroke="#fff" opacity=".07"/>
<path id="traccia" d="M320 214H570" fill="none" stroke="#58d3a4" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>
<path id="onda" d="M320 316H570" fill="none" stroke="#f2cf5b" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/></g>
<text x="676" y="162" text-anchor="end" font-size="17" fill="#58d3a4">Battito</text><text id="battito" x="676" y="224" text-anchor="end" font-size="64" fill="#58d3a4">72</text>
<text x="676" y="284" text-anchor="end" font-size="17" fill="#f2cf5b">Ossigeno</text><text id="ossigeno" x="676" y="334" text-anchor="end" font-size="46" fill="#f2cf5b">98</text>
<circle cx="725" cy="150" r="13" fill="#007570"/><circle cx="725" cy="196" r="13" fill="#b9cecc"/><circle cx="725" cy="242" r="13" fill="#b9cecc"/><circle cx="725" cy="322" r="20" fill="#e8f1f0" stroke="#a9c1be" stroke-width="3"/>
<circle cx="336" cy="394" r="11" fill="#06302f"/><circle cx="372" cy="394" r="11" fill="#06302f"/><rect x="610" y="385" width="92" height="17" rx="8" fill="#c8dad8"/>
</g>
<g data-f="0"><g transform="translate(66 172)"><rect x="5" y="7" width="192" height="196" rx="9" fill="#06302f" opacity=".14"/><rect width="192" height="196" rx="9" fill="#fff"/><rect width="192" height="46" rx="9" fill="#007570"/><rect y="30" width="192" height="16" fill="#007570"/><text x="18" y="31" font-size="19" fill="#fff">Collaudo</text>
<g fill="none" stroke="#007570" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 78l8 8 14-17M20 120l8 8 14-17M20 162l8 8 14-17"/></g><g font-size="18" fill="#06302f"><text x="56" y="84">Integro</text><text x="56" y="126">Funziona</text><text x="56" y="168">Registrato</text></g></g><path d="M258 270h26" stroke="#007570" stroke-width="4"/></g>
<g data-f="1"><path d="M372 394v66c0 34-54 34-92 34H168v-52" fill="none" stroke="#007570" stroke-width="8" stroke-linecap="round"/><path class="corre" d="M168 442v52h112c38 0 92 0 92-34v-66" fill="none" stroke="#fff" stroke-width="3"/>
<g transform="translate(58 226)"><rect x="5" y="7" width="190" height="216" rx="14" fill="#06302f" opacity=".14"/><rect width="190" height="216" rx="14" fill="#007570"/><rect x="18" y="20" width="154" height="98" rx="6" fill="#042221"/><text x="32" y="48" font-size="16" fill="#b9e6d5">Simulatore</text><text id="simulato" x="156" y="102" text-anchor="end" font-size="50" fill="#fff">60</text><g fill="#fff" opacity=".85"><circle cx="42" cy="154" r="11"/><circle cx="78" cy="154" r="11"/><circle cx="114" cy="154" r="11"/><circle cx="150" cy="154" r="11"/></g></g></g>
<g data-f="2"><path d="M336 394v72c0 28-40 28-70 28h-98v-46" fill="none" stroke="#06302f" stroke-width="8" stroke-linecap="round"/><path class="corre" d="M336 394v72c0 28-40 28-70 28h-98v-46" fill="none" stroke="#f2cf5b" stroke-width="3.5"/>
<g transform="translate(58 226)"><rect x="5" y="7" width="190" height="222" rx="14" fill="#06302f" opacity=".14"/><rect width="190" height="222" rx="14" fill="#f2cf5b"/><rect x="18" y="20" width="154" height="112" rx="6" fill="#06302f"/><text x="32" y="48" font-size="16" fill="#fff">Dispersione</text><path d="M34 112a62 62 0 0 1 122 0" fill="none" stroke="#58d3a4" stroke-width="7"/><path id="ago" d="M95 118L52 84" stroke="#fff" stroke-width="5" stroke-linecap="round"/><path d="M95 156v18M72 174h46M80 184h30M88 194h14" stroke="#06302f" stroke-width="5" stroke-linecap="round"/></g></g>
<g data-f="3"><g transform="translate(64 214)"><rect x="5" y="7" width="184" height="200" rx="6" fill="#06302f" opacity=".14"/><rect width="184" height="200" rx="6" fill="#0a5f5b"/><g fill="#042221"><rect x="22" y="24" width="56" height="56" rx="4"/><rect x="104" y="26" width="58" height="26" rx="3"/><rect x="104" y="66" width="58" height="16" rx="3"/><rect x="24" y="134" width="82" height="42" rx="3"/></g><g stroke="#e2b85a" stroke-width="3.5" fill="none"><path d="M78 40h26M78 58h12v16h14M50 80v54M133 82v30H92v22"/></g><circle id="pezzo" cx="142" cy="150" r="19" fill="#ed1b2f"/><path d="M168 200v0" /></g><path d="M248 314h36" stroke="#0a5f5b" stroke-width="6"/></g>
<g data-f="4">{GRIGLIA}</g>
</svg>'''

PASSI = [
    ('Collaudo', 'L’apparecchio arriva in ospedale. Prima di entrare in reparto viene provato, verificato e registrato in inventario.'),
    ('Controllo funzionale', 'Un simulatore manda al monitor un battito conosciuto. Il numero sullo schermo deve essere lo stesso, a ogni velocità.'),
    ('Verifica di sicurezza elettrica', 'Lo strumento misura le correnti di dispersione. Devono restare sotto i limiti, perché quel cavo tocca un paziente.'),
    ('Guasto e riparazione', 'Il tracciato si ferma. Il tecnico trova la causa, ripara e ripete i controlli prima di riconsegnarlo al reparto.'),
    ('Avviso di sicurezza', 'Un costruttore segnala un difetto. Dall’inventario si risale agli apparecchi coinvolti, reparto per reparto.'),
]


def giro():
    voci = ''.join(f'<li><button type="button" aria-expanded="{"true" if i == 0 else "false"}" aria-controls="passo{i}">{t}</button><p id="passo{i}"{"" if i == 0 else " hidden"}>{x}</p></li>' for i, (t, x) in enumerate(PASSI))
    return f'<div class="giro"><div class="palco">{SVG}</div><ol class="passi">{voci}</ol></div>'
