"""Logi83, prototipo di fascia intermedia: genera tutte le pagine HTML statiche del sito.
Testi, numeri, foto e loghi vengono da logi83_1 (sorgenti/sito/mk_site.py).
Uso: python3 sorgenti/build.py  (scrive le pagine nella radice del repository)"""
import os, re, sys, json, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from html import escape as E

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')) + '/'
BASE = 'https://logi83-prototipo2.vercel.app'

TEL, TELH = '+39 0574 19 40340', 'tel:+3905741940340'
MAIL, PEC = 'info@logi83srl.it', 'logi83@legalmail.it'
ADDR, LADDR = 'Viale Montegrappa 306, 59100 Prato', 'Via Migliore di Cino 2, Prato (PO)'
MAPS = 'https://maps.app.goo.gl/iHrbR8Gf39BS3Wt87'
PRIV = 'https://www.iubenda.com/app/privacy-policy/7855354/legal'
MARKP = '<path fill="currentColor" d="M265 153 289 195 173 397H220L196 440H100Z"/><path fill="currentColor" d="M321 245 345 287 229 489H461L486 532H156Z"/>'
MARK = '<svg viewBox="100 153 386 380" aria-hidden="true">' + MARKP + '</svg>'
CHEV = '<svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="m2.5 4.5 3.5 3.5 3.5-3.5"/></svg>'
ARR = '<svg class="arr" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h11M11 5.5 15.5 10 11 14.5"/></svg>'

ICONS = {
    'box': '<path d="M3 7.5 12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5 12 12l9-4.5M12 12v9"/>',
    'warehouse': '<path d="M3 21V8l9-5 9 5v13"/><path d="M7 21v-8h10v8M7 17h10"/>',
    'truck': '<path d="M2 6h11v10H2zM13 9h4l4 4v3h-8"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    'people': '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c.6-3.4 3-5.4 6-5.4s5.4 2 6 5.4"/><circle cx="17" cy="9" r="2.4"/><path d="M16.5 14.3c2.4.2 4 1.8 4.5 4.7"/>',
    'chart': '<path d="M3 3v18h18"/><path d="m7 14 4-4 3 3 6-6"/>',
    'shield': '<path d="M12 3 4 6v6c0 4.5 3.3 7.8 8 9 4.7-1.2 8-4.5 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    'target': '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1"/>',
    'link': '<path d="M9 15 15 9"/><path d="M10.5 6.5 12 5a4.2 4.2 0 0 1 6 6l-1.5 1.5M13.5 17.5 12 19a4.2 4.2 0 0 1-6-6l1.5-1.5"/>',
    'cap': '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c2 1.6 4 2.4 6 2.4s4-.8 6-2.4v-5M22 9v6"/>',
    'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    'phone': '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'tag': '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
    'return': '<path d="M9 14 4 9l5-5"/><path d="M4 9h11a5 5 0 0 1 0 10h-3"/>',
    'layout': '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 21V9"/>',
    'doc': '<path d="M6 3h8l5 5v13H6z"/><path d="M14 3v5h5M9 13h7M9 17h7"/>',
    'ai': '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
    'forklift': '<path d="M3 18V9h6l3 5v4"/><path d="M15 4v14h6"/><circle cx="6" cy="18.5" r="1.8"/><circle cx="11" cy="18.5" r="1.8"/>',
    'list': '<path d="M9 6h11M9 12h11M9 18h11"/><path d="m3.5 6 1.2 1.2L7 5M3.5 12l1.2 1.2L7 11M3.5 18l1.2 1.2L7 17"/>',
    'scale': '<path d="M12 3v18M7 21h10M4 7h16"/><path d="m4 7-3 7a3.5 3.5 0 0 0 6 0zM20 7l-3 7a3.5 3.5 0 0 0 6 0z"/>',
    'loop': '<path d="M20 11a8 8 0 0 0-14.6-4.5L3 9"/><path d="M3 4v5h5M4 13a8 8 0 0 0 14.6 4.5L21 15"/><path d="M21 20v-5h-5"/>',
    'hand': '<path d="M7 11V5.5a1.5 1.5 0 0 1 3 0V10M10 9.5V4a1.5 1.5 0 0 1 3 0v6M13 9.5V5.5a1.5 1.5 0 0 1 3 0V12M16 10a1.5 1.5 0 0 1 3 0v4a7 7 0 0 1-7 7h-.5a6 6 0 0 1-5.2-3L4 14a1.5 1.5 0 0 1 2.6-1.5L8 14"/>',
    'cart': '<circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M2 3h3l2.7 12.2a1 1 0 0 0 1 .8h9.6a1 1 0 0 0 1-.8L21 7H6"/>',
    'check': '<circle cx="12" cy="12" r="9"/><path d="m8 12.5 2.8 2.8L16.5 9.5"/>',
}
def ico(k, cls='ico'):
    return '<svg class="%s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (cls, ICONS[k])

# ------------------------------------------------------------------ foto (testi alternativi dal top)
FOTO = {
    'formazione': ("Un'addetta mostra a due colleghi come leggere con lo scanner il codice a barre di un collo, al banco del magazzino", '50% 35%'),
    'polo': ('Polo logistico con baie di carico, camion in sosta e un carrello elevatore con un pallet, tra le colline toscane', '50% 58%'),
    'imballo': ("Un'addetta al banco imballo legge con lo scanner l'etichetta di un pacco pronto per la spedizione", '50% 40%'),
    'benvenuto': ('Una responsabile di magazzino accoglie un nuovo collega con una stretta di mano', '55% 35%'),
    'tablet': ('Una manager consulta un sito sul tablet; oltre la vetrata, il piazzale con un camion e un carrello elevatore', '45% 40%'),
    'pianificazione': ('Una pianificatrice studia sul monitor grafici e calendario delle attività; oltre la vetrata, il magazzino al lavoro', '50% 40%'),
    'squadra': ('Una capoturno con il tablet e due colleghi in gilet ad alta visibilità camminano sul percorso pedonale del magazzino', '50% 30%'),
    'layout': ('Due consulenti studiano la planimetria di un magazzino, con i flussi delle merci disegnati a colori', '50% 45%'),
    'corsia': ('Corsia tra scaffalature porta pallet piene di colli, con un carrello retrattile in fondo', '50% 55%'),
    'riunione': ('Due manager e un responsabile di magazzino discutono il piano di carico dei camion', '50% 40%'),
    'coordinamento': ("Una coordinatrice mostra sul tablet il piano di lavoro a un operatore, camminando nel magazzino", '45% 35%'),
    'soppalco': ('Tre persone osservano dal soppalco il magazzino: carrelli elevatori al lavoro, pallet e camion alle baie di carico', '50% 50%'),
}
FW = (480, 768, 1024, 1536)
FCOL = {}
def avg_colors():
    from PIL import Image
    for k in FOTO:
        im = Image.open(ROOT + 'img/foto/%s-480.webp' % k).convert('RGB')
        FCOL[k] = '#%02x%02x%02x' % im.resize((1, 1), Image.BOX).getpixel((0, 0))

def pic(k, sizes, alt=None, lazy=True, cls=''):
    a, pos = FOTO[k]
    return ('<img src="/img/foto/%s-1024.webp" srcset="%s" sizes="%s" width="1536" height="1024" alt="%s"%s style="object-position:%s;background-color:%s"%s decoding="async">') % (
        k, ', '.join('/img/foto/%s-%d.webp %dw' % (k, w, w) for w in FW), sizes, E(a if alt is None else alt),
        (' class="%s"' % cls) if cls else '', pos, FCOL[k], ' loading="lazy"' if lazy else ' fetchpriority="high"')

SZ_HALF = '(max-width: 900px) 92vw, 600px'
SZ_CARD = '(max-width: 640px) 92vw, (max-width: 1100px) 46vw, 400px'

LOGOS = {'bv': ('ISO 9001 Bureau Veritas Certification', 240, 110), 'accredia': ('Accredia', 95, 120), 'confindustria': ('Confindustria Firenze', 240, 110),
         'strategia': ('Strategia Futura', 180, 120), 'skills': ('Skills Società Cooperativa', 198, 120), 'spazio': ('Spazio Società Cooperativa', 240, 119)}
def logo(k):
    a, w, h = LOGOS[k]
    return '<img src="/img/loghi/%s.webp" width="%d" height="%d" alt="%s" loading="lazy" decoding="async">' % (k, w, h, E(a))

# ------------------------------------------------------------------ mappa
CITIES = [('Prato', 43.88, 11.10), ('Verona', 45.44, 10.99), ('Mantova', 45.16, 10.79), ('Modena', 44.65, 10.93), ('La Spezia', 44.10, 9.82),
          ('Pistoia', 43.93, 10.92), ('Firenze', 43.77, 11.25), ('Pisa', 43.72, 10.40), ('Livorno', 43.55, 10.31), ('Arezzo', 43.46, 11.88),
          ('Siena', 43.32, 11.33), ('Grosseto', 42.76, 11.11), ('Pesaro', 43.91, 12.91), ('Urbino', 43.73, 12.64), ('Tolentino', 43.21, 13.28)]
LABEL = {'Prato': 'r', 'Verona': 'r', 'Mantova': 'l', 'Modena': 'r', 'La Spezia': 'l', 'Livorno': 'l', 'Arezzo': 'r', 'Grosseto': 'r', 'Pesaro': 'r', 'Tolentino': 'r', 'Firenze': 'b'}
REGIONI = [('Toscana', ['Prato', 'Firenze', 'Arezzo', 'Grosseto', 'Livorno', 'Pisa', 'Pistoia', 'Siena']), ('Marche', ['Pesaro', 'Urbino', 'Tolentino']),
           ('Veneto', ['Verona']), ('Lombardia', ['Mantova']), ('Emilia-Romagna', ['Modena']), ('Liguria', ['La Spezia'])]
# contorno semplificato dell'Italia peninsulare (lon, lat): solo un riferimento visivo, non una carta
ITALY = [(7.53, 43.78), (8.2, 43.9), (8.9, 44.41), (9.5, 44.2), (9.82, 44.06), (10.2, 43.92), (10.28, 43.55), (10.5, 43.0), (10.95, 42.68), (11.2, 42.42),
         (11.8, 42.08), (12.25, 41.73), (12.9, 41.38), (13.57, 41.2), (14.05, 40.82), (14.4, 40.6), (15.0, 40.25), (15.65, 40.0), (15.85, 39.0), (15.65, 38.0),
         (16.1, 38.1), (16.6, 38.8), (17.15, 39.1), (16.6, 39.75), (17.2, 40.47), (18.0, 40.15), (18.36, 39.8), (18.5, 40.15), (17.95, 40.64), (16.87, 41.13),
         (15.9, 41.6), (16.18, 41.9), (15.0, 42.0), (14.2, 42.46), (13.88, 42.95), (13.5, 43.62), (12.9, 43.91), (12.57, 44.06), (12.28, 44.42), (12.5, 44.95),
         (12.33, 45.44), (13.1, 45.75), (13.77, 45.65), (13.6, 46.2), (13.7, 46.5), (12.4, 46.7), (11.0, 46.8), (10.4, 46.6), (9.3, 46.5), (8.4, 46.4),
         (7.0, 45.9), (6.65, 45.1), (7.0, 44.2)]
def mapsvg(mid='mp'):
    lon0, lat0, k = 8.6, 46.1, 118.0
    P = lambda lo, la: ((lo - lon0) * k * .72, (lat0 - la) * k)
    pts = ' '.join('%.1f,%.1f' % P(lo, la) for lo, la in ITALY)
    s = ('<svg class="map" viewBox="0 0 560 470" role="img" aria-labelledby="%s-t"><title id="%s-t">Mappa delle 15 sedi di Logi83 tra Toscana, Liguria, Emilia-Romagna, Lombardia, Veneto e Marche</title>'
         '<defs><clipPath id="%s-c"><rect width="560" height="470"/></clipPath></defs>'
         '<rect class="sea" width="560" height="470"/><g clip-path="url(#%s-c)"><polygon class="land" points="%s"/></g>'
         '<text class="seal" x="40" y="430">Mar Tirreno</text><text class="seal" x="430" y="300">Mar Adriatico</text>') % (mid, mid, mid, mid, pts)
    for n, la, lo in CITIES:
        x, y = P(lo, la)
        main = n == 'Prato'
        s += '<g class="city%s" data-city="%s" transform="translate(%.1f %.1f)">' % (' hq' if main else '', n, x, y)
        if main:
            s += '<circle class="pulse" r="9"/>'
        s += '<circle class="dot" r="%s"/>' % ('7' if main else '5')
        side = LABEL.get(n)
        if side:
            tx, ty, anc = {'r': (11, 5, 'start'), 'l': (-11, 5, 'end'), 'b': (0, 22, 'middle')}[side]
            s += '<text x="%d" y="%d" text-anchor="%s">%s</text>' % (tx, ty, anc, n + (' · sede' if main else ''))
        s += '</g>'
    return s + '</svg>'

# ------------------------------------------------------------------ sito
SVCS = [  # chiave, titolo, url, foto, descrizione breve, icona
    ('deposito', 'Logistica e deposito merci', '/servizi/logistica-e-deposito-merci', 'corsia', 'Ricevimento, stoccaggio e gestione delle scorte nei nostri depositi, con superfici dedicate a Mantova, Verona, Arezzo e Firenze.', 'warehouse'),
    ('consulenza', 'Consulenza logistica', '/servizi/consulenza-logistica', 'layout', 'Analisi dei flussi, layout e organizzazione del magazzino per aumentarne la redditività.', 'chart'),
    ('outsourcing', 'Logistica in outsourcing', '/servizi/logistica-in-outsourcing', 'coordinamento', 'Gestiamo il vostro magazzino con persone nostre, processi condivisi e KPI concordati con voi.', 'forklift'),
    ('software', 'Software AI per la logistica', '/servizi/software-ai-per-la-logistica', 'pianificazione', 'Pianifica persone e attività leggendo i dati di ERP, WMS, gestionale HR ed e-commerce.', 'ai'),
    ('ecommerce', 'Logistica per e-commerce', '/servizi/logistica-per-ecommerce', 'imballo', 'Stoccaggio, picking, imballo e spedizione degli ordini del vostro shop, anche con confezioni personalizzate.', 'cart'),
]
ANALISI = '/servizi/logistica-in-outsourcing#analisi'
NAV = [
    ('azienda', 'Azienda', '/azienda', [('Chi siamo', '/azienda#chi-siamo'), ('Mission e vision', '/azienda#mission'), ('Qualità e partner', '/azienda#qualita')]),
    ('servizi', 'Servizi', '/servizi', [(t, u) for k, t, u, *_ in SVCS]),
    ('lab', 'LogisticLab', '/logistic-lab', None),
    ('contatti', 'Contatti', '/contatti', [('Sedi e contatti', '/contatti'), ('Lavora con noi', '/lavora-con-noi')]),
]
SETTORI = [('box', 'Food & Beverage', 'Lotti, scadenze e picchi stagionali'), ('tag', 'Abbigliamento e fashion', 'Collezioni, resi e capi appesi'),
           ('warehouse', 'Arredamento', 'Colli voluminosi e consegne'), ('list', 'Cosmetica', 'Tante referenze, confezioni curate'),
           ('cart', 'E-commerce', 'Ordini singoli, spedizioni rapide'), ('forklift', 'Logistica di produzione', 'Materie prime e rifornimento delle linee')]
AREE = [('Mantova', 14500, '14.500 m²'), ('Verona', 9000, '6.000 + 3.000 m²'), ('Arezzo', 2000, '2.000 m²'), ('Firenze', 1500, '1.500 m²')]

VER = {}
def ver(path):
    return hashlib.md5(open(ROOT + path, 'rb').read()).hexdigest()[:8]

CONSENT_HEAD = ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
    "(function(){var c=null;try{c=JSON.parse(decodeURIComponent((document.cookie.match(/(?:^|; )l83_consent=([^;]*)/)||[])[1]||'null'))}catch(e){}"
    "if(!c||c.v!==1||Date.now()-c.t>180*864e5)c=null;window.L83_C=c;var g=function(v){return v?'granted':'denied'};"
    "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',functionality_storage:'granted',security_storage:'granted',wait_for_update:500});"
    "if(c)gtag('consent','update',{ad_storage:g(c.m),ad_user_data:g(c.m),ad_personalization:g(c.m),analytics_storage:g(c.s)})})()</script>")
FONTS = 'https://fonts.googleapis.com/css2?family=Outfit:wght@500;600&family=Inter:wght@400;500;600&display=swap'

def head(url, title, desc, ogimg, preload=''):
    full = title if title.startswith('Logi83') else title + ' · Logi83'
    return ('<!DOCTYPE html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n<meta name="robots" content="noindex, nofollow">\n'
            '<link rel="canonical" href="%s">\n'
            '<meta property="og:type" content="website">\n<meta property="og:locale" content="it_IT">\n<meta property="og:site_name" content="Logi83">\n'
            '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n<meta property="og:url" content="%s">\n'
            '<meta property="og:image" content="%s/img/foto/%s-1536.webp">\n<meta property="og:image:width" content="1536">\n<meta property="og:image:height" content="1024">\n'
            '<meta name="twitter:card" content="summary_large_image">\n'
            '<meta name="theme-color" content="#0a3a5c">\n<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">\n%s\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link rel="stylesheet" href="%s" media="print" onload="this.media=\'all\'">\n<noscript><link rel="stylesheet" href="%s"></noscript>\n%s'
            '<link rel="stylesheet" href="/assets/style.css?v=%s">\n<script>(function(d){d.classList.add(\'js\');try{if(sessionStorage.getItem(\'l83pre\'))d.classList.add(\'nopre\');sessionStorage.setItem(\'l83pre\',\'1\')}catch(e){d.classList.add(\'nopre\')}})(document.documentElement)</script>\n</head>\n') % (
        E(full), E(desc), BASE + url, E(full), E(desc), BASE + url, BASE, ogimg, CONSENT_HEAD, FONTS, FONTS, preload, VER['css'])

import re
def words(t, cls='w'):
    """Divide un titolo in parole mascherate (salgono una alla volta). Lascia intatti i tag <em>...</em>."""
    out, i = [], 0
    toks = re.findall(r'<em>.*?</em>|[^\s<]+', t)
    for tok in toks:
        if tok.startswith('<em>'):
            for w in tok[4:-5].split():
                out.append('<span class="%s"><span style="--i:%d"><em>%s</em></span></span>' % (cls, i, w)); i += 1
        else:
            out.append('<span class="%s"><span style="--i:%d">%s</span></span>' % (cls, i, tok)); i += 1
    return ' '.join(out)

def header(cur, sec):
    nv = ''
    for k, name, url, kids in NAV:
        on = ' aria-current="true"' if k == sec else ''
        if k == 'servizi':
            li = ''.join('<li><a href="%s"%s><span class="mi">%s</span><span><b>%s</b><small>%s</small></span></a></li>' % (
                u, ' aria-current="page"' if u == cur else '', ico(ic), E(t), E(SVC_SHORT[kk])) for kk, t, u, im, d, ic in SVCS)
            nv += ('<li class="dd mega"><button type="button" class="ddb" aria-expanded="false" aria-controls="dd-%s"%s>%s%s</button>'
                   '<div class="ddp" id="dd-%s"><div class="mgi"><p class="eyebrow">Servizi</p><p class="mgt">Dal deposito al software: potete affidarci tutto il magazzino o una parte del lavoro.</p>'
                   '<a class="lnk" href="%s"%s>Panoramica dei servizi %s</a></div><ul class="mgl">%s</ul>'
                   '<a class="mgp" href="%s"><span class="mgpi">%s</span><span class="mgpt"><b>Analisi di fattibilità</b><small>Volumi, spazi, costi e tempi del vostro magazzino</small><em>Richiedila %s</em></span></a></div></li>') % (
                k, on, E(name), CHEV, k, url, ' aria-current="page"' if url == cur else '', ARR, li, ANALISI, pic('riunione', '260px', alt=''), ARR)
        elif kids:
            li = ''.join('<li><a href="%s"%s>%s</a></li>' % (u, ' aria-current="page"' if u == cur else '', E(t)) for t, u in kids)
            nv += ('<li class="dd"><button type="button" class="ddb" aria-expanded="false" aria-controls="dd-%s"%s>%s%s</button>'
                   '<div class="ddp" id="dd-%s"><a class="ddo" href="%s"%s>Panoramica %s %s</a><ul>%s</ul></div></li>') % (
                k, on, E(name), CHEV, k, url, ' aria-current="page"' if url == cur else '', E(name), ARR, li)
        else:
            nv += '<li><a class="ddb" href="%s"%s>%s</a></li>' % (url, ' aria-current="page"' if url == cur else on, E(name))
    dr = ''
    for i, (k, name, url, kids) in enumerate(NAV):
        dr += '<li style="--i:%d"><a class="dl1" href="%s"%s><small>0%d</small>%s</a>' % (i, url, ' aria-current="page"' if url == cur else '', i + 1, E(name))
        if kids:
            dr += '<ul>%s</ul>' % ''.join('<li><a href="%s"%s>%s</a></li>' % (u, ' aria-current="page"' if u == cur else '', E(t)) for t, u in kids if u != url)
        dr += '</li>'
    return ('<header class="hd"><div class="wrap hdw"><a class="logo" href="/" aria-label="Logi83, home">%s<b>LOGI83</b></a>'
            '<nav class="nv" aria-label="Menu principale"><ul>%s</ul></nav>'
            '<a class="htel" href="%s">%s<span>%s</span></a>'
            '<a class="btn sm hcta" href="%s">Richiedi un\'analisi</a>'
            '<button type="button" class="burg" aria-expanded="false" aria-controls="drw"><span class="sr">Apri il menu</span><i aria-hidden="true"></i></button></div>'
            '<div class="hprog" aria-hidden="true"><i></i></div></header>'
            '<div class="drw" id="drw" role="dialog" aria-modal="true" aria-label="Menu" hidden><div class="drh wrap"><a class="logo light" href="/" aria-label="Logi83, home">%s<b>LOGI83</b></a>'
            '<button type="button" class="drx"><span class="sr">Chiudi il menu</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>'
            '<nav class="wrap" aria-label="Menu principale, versione mobile"><ul class="drl">%s</ul></nav>'
            '<div class="drb wrap"><a class="btn white" href="%s">Richiedi un\'analisi %s</a><a class="btn line lt" href="%s">%s Chiama %s</a><p>%s · %s</p></div></div>') % (
        MARK, nv, TELH, ico('phone'), TEL, ANALISI, MARK, dr, ANALISI, ARR, TELH, ico('phone'), TEL, MAIL, ADDR)

def footer():
    cols = ''
    for k, name, url, kids in NAV:
        links = [('Panoramica', url)] + [(t, u) for t, u in (kids or []) if u != url] + ([('I corsi', '/logistic-lab#corsi')] if k == 'lab' else [])
        cols += '<div><h2>%s</h2><ul>%s</ul></div>' % (E(name), ''.join('<li><a href="%s">%s</a></li>' % (u, E(t)) for t, u in links))
    big = ''.join('<span style="--i:%d">%s</span>' % (i, c) for i, c in enumerate('LOGI83'))
    return ('<footer class="ft"><div class="wrap"><div class="ftcta"><p class="eyebrow lt">Iniziamo</p><p class="ftq">Progettiamo efficienza, <em>insieme.</em></p>'
            '<div class="ctas"><a class="btn white" href="%s">Richiedi un\'analisi %s</a><a class="btn line lt" href="%s">%s %s</a></div></div>'
            '<div class="ftt"><div class="ftb1"><a class="logo light" href="/" aria-label="Logi83, home">%s<b>LOGI83</b></a>'
            '<ul class="ftc"><li><a href="%s">%s%s</a></li><li><a href="mailto:%s">%s%s</a></li><li><span>%s%s</span></li></ul></div>'
            '<div class="ftcols">%s</div></div></div>'
            '<p class="ftbig rv" aria-hidden="true">%s</p>'
            '<div class="wrap"><div class="ftl"><p>LOGI 83 – Servizi Outsourcing S.r.l. · P.IVA 05800990482 · %s</p>'
            '<p><a href="%s" target="_blank" rel="noopener">Privacy Policy</a> · <button type="button" class="ckl" data-cookie-prefs>Preferenze cookie</button></p></div></div></footer>') % (
        ANALISI, ARR, TELH, ico('phone'), TEL, MARK, TELH, ico('phone'), TEL, MAIL, ico('mail'), MAIL, ico('pin'), ADDR, cols, big, ADDR, PRIV)

def scripts():
    return ('<script src="/assets/consent.js?v=%s" defer></script>\n<script src="/assets/site.js?v=%s" defer></script>\n'
            '<script src="/assets/motion.js?v=%s" defer></script>') % (VER['consent'], VER['js'], VER['motion'])

PAGES = []
def page(url, title, desc, sec, main, ogimg='polo', preload='', pre=False):
    body_cls = ' class="ovh"' if 'class="pb"' in main or 'class="hero"' in main else ''
    curtain = ''
    if pre:
        curtain = ('<div class="ov" aria-hidden="true"><svg viewBox="100 153 386 380">%s</svg><b>%s</b></div>' % (
            MARKP.replace('fill="currentColor"', 'pathLength="1"'), ''.join('<span style="--i:%d">%s</span>' % (i, c) for i, c in enumerate('LOGI83'))))
    html = (head(url, title, desc, ogimg, preload) + '<body%s>\n%s<a class="skip" href="#main">Vai al contenuto</a>\n' % (body_cls, curtain) + header(url, sec) +
            '\n<main id="main">\n' + main + '\n</main>\n' + footer() + '\n' + scripts() + '\n</body>\n</html>\n')
    p = 'index.html' if url == '/' else url.strip('/') + '.html'
    if url == '/404': p = '404.html'
    os.makedirs(os.path.dirname(ROOT + p) or ROOT, exist_ok=True)
    open(ROOT + p, 'w', encoding='utf-8').write(html)
    PAGES.append((url, p))

# ------------------------------------------------------------------ componenti
def crumbs(items):
    li = '<li><a href="/">Home</a></li>' + ''.join(
        ('<li><a href="%s">%s</a></li>' % (u, E(t))) if u else ('<li><span aria-current="page">%s</span></li>' % E(t)) for t, u in items)
    return '<nav class="bc" aria-label="Percorso"><ol>%s</ol></nav>' % li

def banner(cr, eyebrow, h1, lead, photo, ctas=''):
    """Testata delle pagine interne: foto a tutta altezza, titolo che sale parola per parola."""
    return ('<section class="pb"><div class="pbi" data-par>%s</div><div class="wrap pbw">%s<p class="eyebrow lt">%s</p><h1 class="sw">%s</h1><p class="lead">%s</p>%s</div>'
            '<span class="pbn" aria-hidden="true">%s</span></section>') % (
        pic(photo, '100vw', alt='', lazy=False), crumbs(cr), E(eyebrow), words(h1), lead, ('<div class="ctas">%s</div>' % ctas) if ctas else '', E(eyebrow))

def sh(eyebrow, h2, intro='', hid='', center=False):
    return '<div class="sh%s">%s<h2 class="sw"%s>%s</h2>%s</div>' % (
        ' c' if center else '', ('<p class="eyebrow rv">%s</p>' % E(eyebrow)) if eyebrow else '', (' id="%s"' % hid) if hid else '', words(h2),
        ('<p class="intro rv" style="--d:2">%s</p>' % intro) if intro else '')

def cta(h2, p, primary, secondary=None, photo='riunione'):
    b = '<a class="btn white" href="%s">%s %s</a>' % (primary[0], primary[1], ARR)
    if secondary: b += '<a class="btn line lt" href="%s">%s</a>' % secondary
    return ('<section class="ctaf"><div class="ctai" data-par>%s</div><div class="wrap ctaw"><h2 class="sw">%s</h2><p class="rv">%s</p><div class="ctas rv" style="--d:1">%s</div></div></section>') % (
        pic(photo, '100vw', alt=''), words(h2), p, b)

SVC_SHORT = {'deposito': 'Spazi, stoccaggio e gestione delle scorte', 'consulenza': 'Flussi, layout e KPI del magazzino', 'outsourcing': 'Il vostro magazzino gestito da noi',
             'software': 'Pianificazione di persone e attività', 'ecommerce': 'Ordini preparati, personalizzati, spediti'}
MARQ = ['Ricevimento', 'Stoccaggio', 'Picking', 'Spedizione', 'Facchinaggio', 'Trasporti', 'Consulenza logistica', 'E-commerce', 'KPI di magazzino']

def p_home():
    hero = ('<section class="hero"><div class="hbg" data-par><picture>'
            '<source media="(max-width: 700px)" srcset="/img/foto/polo-v-480.webp 480w, /img/foto/polo-v-720.webp 720w" sizes="100vw">'
            '<img src="/img/foto/polo-1536.webp" srcset="%s" sizes="100vw" width="1536" height="1024" alt="%s" fetchpriority="high" decoding="async" style="background-color:%s"></picture></div>'
            '<div class="wrap hw"><p class="eyebrow lt hfade">Logistica in outsourcing dal 2007</p>'
            '<h1 class="sw">%s</h1>'
            '<div class="hbot hfade"><p class="lead">Logistica in outsourcing, facchinaggio e trasporti. Un servizio misurato su oltre 30 KPI e certificato ISO 9001.</p>'
            '<div class="ctas"><a class="btn" href="%s">Richiedi un\'analisi di fattibilità %s</a><a class="btn line lt" href="/servizi">Scopri i servizi</a></div></div></div>'
            '<div class="hmeta hfade" aria-hidden="true"><span>Prato · 15 sedi</span><span class="hline"><i></i></span><span>Scorrete</span></div></section>') % (
        ', '.join('/img/foto/polo-%d.webp %dw' % (w, w) for w in FW), E(FOTO['polo'][0]), FCOL['polo'],
        words('Esternalizzate il magazzino a chi ne gestisce <em>più di 50</em> in Italia'), ANALISI, ARR)
    kpi = ('<div class="wrap kpiw"><dl class="kpi">%s</dl></div>') % ''.join(
        '<div class="rv" style="--d:%d"><dt>%s</dt><dd><b data-n="%s">%s</b>%s</dd></div>' % (i, E(l), n, n, ('<span>%s</span>' % u) if u else '') for i, (n, u, l) in enumerate(NUM4))
    m = hero + kpi
    lit = 'Gestiamo magazzini per conto dei nostri clienti, oggi più di 50: nei vostri spazi o nei nostri depositi, con persone formate, processi condivisi e indicatori concordati commessa per commessa.'
    m += ('<section class="sec stmt"><div class="wrap"><p class="eyebrow rv">Logi83, dal 2007</p><p class="lit" data-lit>%s</p>'
          '<a class="lnk rv" href="/azienda">Chi siamo e come lavoriamo %s</a></div></section>') % (
        ' '.join('<span>%s</span>' % w for w in lit.split()), ARR)
    imgs = ''.join('<div class="sti%s" data-i="%d">%s</div>' % (' on' if i == 0 else '', i, pic(im, '100vw', alt='')) for i, (k, t, d, im, ic) in enumerate(FASI))
    cards = ''.join(('<article class="stc%s" data-i="%d"><p class="stk"><span>%02d / 04</span>%s %s</p><h3>%s</h3><p>%s</p></article>') % (
        ' on' if i == 0 else '', i, i + 1, ico(ic), E(k), E(t), E(d)) for i, (k, t, d, im, ic) in enumerate(FASI))
    rail = ''.join('<li%s data-i="%d"><span>%s</span></li>' % (' class="on"' if i == 0 else '', i, E(k)) for i, (k, t, d, im, ic) in enumerate(FASI))
    m += ('<section class="story" id="fasi" style="--n:4" aria-labelledby="fasi-t"><div class="stage"><div class="stimgs">%s</div>'
          '<div class="stw wrap"><div class="sthd"><p class="eyebrow lt">Come lavoriamo</p><h2 id="fasi-t">Il viaggio del vostro pallet, in quattro fasi</h2></div>'
          '<div class="stcards">%s</div></div><ol class="rail" aria-hidden="true">%s</ol><div class="stbar" aria-hidden="true"><i></i></div></div></section>') % (imgs, cards, rail)
    mq = ''.join('<span>%s</span><i aria-hidden="true">✦</i>' % E(w) for w in MARQ)
    m += '<div class="mq" aria-hidden="true"><div class="mqt"><div>%s</div><div>%s</div></div></div>' % (mq, mq)
    hc = ''.join(('<li class="hc"><a href="%s"><figure>%s</figure><div class="hcx"><span class="hcn">%02d</span><h3>%s</h3><p>%s</p><span class="go">Scopri il servizio %s</span></div></a></li>') % (
        u, pic(im, '(max-width: 900px) 84vw, 440px', alt=''), i + 1, E(t), E(d), ARR) for i, (k, t, u, im, d, ic) in enumerate(SVCS))
    hc += '<li class="hc end"><a href="/servizi"><div class="hcx"><span class="hcn">→</span><h3>Non sapete da dove partire?</h3><p>Con l\'analisi di fattibilità guardiamo volumi, spazi e processi e vi diciamo quale servizio conviene.</p><span class="go">Tutti i servizi %s</span></div></a></li>' % ARR
    m += ('<section class="hsec" id="servizi"><div class="hpin"><div class="wrap hsh">%s<div class="hsp" aria-hidden="true"><i></i></div></div>'
          '<div class="hs" tabindex="0" aria-label="Servizi, scorrete in orizzontale"><ul class="hst">%s</ul></div></div></section>') % (
        sh('Servizi', 'Un solo partner, dal ricevimento alla <em>consegna</em>', 'Potete affidarci tutto il magazzino o una parte del lavoro. In entrambi i casi misuriamo il servizio con gli stessi indicatori.'), hc)
    rows = ''.join(('<li class="rv"><span class="srn">%02d</span><span class="sri">%s</span><h3>%s</h3><p>%s</p></li>') % (
        i + 1, ico(ic), E(t), E(d)) for i, (ic, t, d) in enumerate(SETTORI))
    m += '<section class="sec dk settw"><div class="wrap">%s<ol class="srows2">%s</ol></div></section>' % (
        sh('Settori', 'Ogni filiera ha i suoi <em>ritmi</em>', 'Lotti e scadenze, collezioni stagionali, colli fuori misura, migliaia di referenze. Organizziamo il magazzino intorno a come lavora il vostro settore.'), rows)
    m += ('<section class="sec"><div class="wrap mapw"><div>%s<div class="rv">%s<h3 class="h4">Superfici dedicate</h3>%s<a class="lnk" href="/contatti#sedi">Tutte le sedi e i contatti %s</a></div></div>'
          '<figure class="mapf rv clip" style="--d:1">%s</figure></div></section>') % (
        sh('Sedi', '15 sedi tra <em>Tirreno</em> e <em>Adriatico</em>', 'La sede è a Prato. Magazzini e commesse in Toscana, Liguria, Emilia-Romagna, Lombardia, Veneto e Marche.'),
        regioni(), areas(), ARR, mapsvg('mh'))
    m += ('<section class="sec pan"><div class="wrap">%s<div class="proof">%s<div class="cert rv" style="--d:1"><h3>UNI EN ISO 9001:2015</h3>'
          '<p>Sistema di gestione per la qualità certificato da Bureau Veritas, con accreditamento Accredia. Siamo associati a Confindustria Firenze e lavoriamo con cooperative partner.</p>'
          '<a class="lnk" href="/azienda#qualita">Qualità e partner %s</a></div></div></div>'
          '<div class="lmq" aria-label="Certificazioni, associazioni e partner"><div class="lmqt">%s%s</div></div></section>') % (
        sh('Risultati e garanzie', 'Misuriamo <em>quello che facciamo</em>', 'Ogni commessa ha i suoi indicatori e i suoi report. Il sistema di gestione per la qualità è certificato.'),
        case33(), ARR, logostrip(), logostrip().replace('<ul class="logos">', '<ul class="logos" aria-hidden="true">'))
    m += cta('Parliamo del vostro <em>magazzino</em>', 'Un\'analisi di fattibilità per capire se e quanto conviene esternalizzare: volumi, spazi, costi e tempi.', (ANALISI, 'Richiedi un\'analisi'), ('/contatti', 'Contattaci'))
    pre = '<link rel="preload" as="image" href="/img/foto/polo-v-480.webp" imagesrcset="/img/foto/polo-v-480.webp 480w, /img/foto/polo-v-720.webp 720w" imagesizes="100vw" media="(max-width: 700px)" fetchpriority="high">\n'
    page('/', 'Logi83 · Logistica in outsourcing dal 2007', 'Logi83 gestisce più di 50 magazzini in Italia: logistica in outsourcing, deposito merci, consulenza logistica, software AI e logistica per e-commerce.', None, m, preload=pre, pre=True)

def feats(items, cols=3):
    return '<ul class="feats c%d">%s</ul>' % (cols, ''.join(
        '<li class="rv" style="--d:%d"><span class="fi">%s</span><h3>%s</h3><p>%s</p></li>' % (i % cols, ico(ic), E(t), d) for i, (ic, t, d) in enumerate(items)))

def steps(items):
    return '<ol class="steps" style="--n:%d">%s</ol>' % (len(items), ''.join(
        '<li class="rv" style="--d:%d"><span class="sn">%02d</span><h3>%s</h3><p>%s</p></li>' % (i, i + 1, E(t), E(d)) for i, (t, d) in enumerate(items)))

def faq(items):
    return '<section class="sec"><div class="wrap narrow">%s<div class="faq rv">%s</div></div></section>' % (
        sh('Domande frequenti', 'Le risposte alle domande più comuni'), ''.join('<details><summary>%s</summary><p>%s</p></details>' % (E(q), a) for q, a in items))

def scard(s, i=0):
    k, t, u, im, d, ic = s
    return '<li class="rv" style="--d:%d"><a class="sc" href="%s"><figure>%s</figure><div><span class="fi sm">%s</span><h3>%s</h3><p>%s</p><span class="go">Scopri il servizio %s</span></div></a></li>' % (
        i % 3, u, pic(im, SZ_CARD, alt=''), ico(ic), E(t), E(d), ARR)

def nums(items, dark=True):
    return '<dl class="nums%s">%s</dl>' % ('' if dark else ' lt', ''.join(
        '<div class="rv" style="--d:%d"><dt>%s</dt><dd><b data-n="%s">%s</b>%s</dd></div>' % (i, E(l), n, n, ('<span>%s</span>' % u) if u else '') for i, (n, u, l) in enumerate(items)))
NUM4 = [('600', '', 'persone al lavoro'), ('450', '', 'mezzi'), ('50', '+', 'magazzini gestiti'), ('30', '+', 'KPI di magazzino')]

def areas():
    mx = max(v for _, v, _ in AREE)
    return '<ul class="areas">%s</ul>' % ''.join(
        '<li><span>%s</span><b>%s</b><i style="--v:%.3f" aria-hidden="true"></i></li>' % (c, l, v / mx) for c, v, l in AREE)

def regioni():
    return '<div class="regs">%s</div>' % ''.join(
        '<div><h3>%s <small>%d %s</small></h3><ul>%s</ul></div>' % (r, len(c), 'sede' if len(c) == 1 else 'sedi', ''.join('<li data-city="%s" tabindex="-1">%s</li>' % (x, x) for x in c)) for r, c in REGIONI)

def logostrip(keys=('bv', 'accredia', 'confindustria', 'spazio', 'skills', 'strategia')):
    return '<ul class="logos">%s</ul>' % ''.join('<li>%s</li>' % logo(k) for k in keys)

def case33():
    return ('<div class="case rv"><p class="eyebrow lt">Caso cliente</p><b class="big">+33%</b><h3>di efficienza operativa in 12 mesi</h3>'
            '<p>Azienda produttiva con materie prime elettriche, elettroniche e meccaniche. Abbiamo riorganizzato il magazzino con la segmentazione ABC-FMR, che classifica gli articoli per valore e frequenza di movimento.</p>'
            '<div class="idx" role="img" aria-label="Indice di efficienza operativa: 100 all\'avvio, 133 dopo 12 mesi"><div><span>Avvio</span><i style="--v:.752"></i><em>100</em></div><div><span>Dopo 12 mesi</span><i style="--v:1"></i><em>133</em></div></div></div>')

# ------------------------------------------------------------------ moduli (un solo passo, convalida in pagina, nessun invio)
def field(fid, label, kind='text', req=True, auto='', opts=None, hint='', full=False, rows=4):
    r = ' required aria-required="true"' if req else ''
    lab = '<label for="%s">%s%s</label>' % (fid, E(label), '' if req else ' <span class="opt">(facoltativo)</span>')
    hid = ' aria-describedby="%s-h"' % fid if hint else ''
    if kind == 'select':
        ctl = '<select id="%s" name="%s"%s%s><option value="">Scegliete…</option>%s</select>' % (fid, fid.split('-', 1)[1], r, hid, ''.join('<option>%s</option>' % E(o) for o in opts))
    elif kind == 'textarea':
        ctl = '<textarea id="%s" name="%s" rows="%d"%s%s></textarea>' % (fid, fid.split('-', 1)[1], rows, r, hid)
    else:
        ctl = '<input id="%s" name="%s" type="%s"%s%s%s>' % (fid, fid.split('-', 1)[1], kind, (' autocomplete="%s"' % auto) if auto else '', r, hid)
    return '<div class="fld%s">%s%s%s<p class="err" id="%s-e" hidden></p></div>' % (
        ' full' if full else '', lab, ('<p class="hint" id="%s-h">%s</p>' % (fid, E(hint))) if hint else '', ctl, fid)

def form(fid, title, fields, submit, ok_title, ok_text):
    return ('<form class="form rv" id="%s" novalidate aria-labelledby="%s-t" data-ok-title="%s" data-ok-text="%s">'
            '<h3 id="%s-t">%s</h3><p class="req">I campi senza l\'indicazione «facoltativo» sono obbligatori.</p>'
            '<div class="esum" tabindex="-1" hidden></div><div class="fgr">%s'
            '<div class="fld full chk"><input type="checkbox" id="%s-privacy" name="privacy" required aria-required="true">'
            '<label for="%s-privacy">Ho letto la <a href="%s" target="_blank" rel="noopener">privacy policy</a> e acconsento al trattamento dei dati per ricevere una risposta.</label>'
            '<p class="err" id="%s-privacy-e" hidden></p></div></div>'
            '<button type="submit" class="btn">%s %s</button></form>') % (
        fid, fid, E(ok_title), E(ok_text), fid, E(title), ''.join(fields), fid, fid, PRIV, fid, E(submit), ARR)

def form_contatto():
    f = 'ct'
    return form(f, 'Scriveteci', [
        field(f + '-nome', 'Nome e cognome', auto='name'), field(f + '-azienda', 'Azienda', req=False, auto='organization'),
        field(f + '-email', 'Email', 'email', auto='email'), field(f + '-telefono', 'Telefono', 'tel', req=False, auto='tel'),
        field(f + '-argomento', 'Argomento', 'select', opts=['Servizi di logistica', 'Deposito merci', 'Software', 'Corsi LogisticLab', 'Partnership', 'Altro'], full=True),
        field(f + '-messaggio', 'Messaggio', 'textarea', full=True)],
        'Invia il messaggio', 'Grazie, abbiamo ricevuto il vostro messaggio', 'Vi risponderemo al più presto, per email o per telefono, dalla persona che segue l\'argomento scelto.')

def form_analisi():
    f = 'an'
    return form(f, 'Richiedi un\'analisi di fattibilità', [
        field(f + '-nome', 'Nome e cognome', auto='name'), field(f + '-azienda', 'Azienda', auto='organization'),
        field(f + '-email', 'Email di lavoro', 'email', auto='email'), field(f + '-telefono', 'Telefono', 'tel', auto='tel'),
        field(f + '-settore', 'Settore', 'select', opts=[s[1] for s in SETTORI] + ['Altro']),
        field(f + '-servizio', 'Cosa vi serve', 'select', opts=[s[1] for s in SVCS] + ['Non lo so ancora']),
        field(f + '-note', 'Raccontateci il vostro magazzino', 'textarea', req=False, full=True, hint='Volumi, spazi, numero di persone, tempi: anche solo una stima.')],
        'Richiedi l\'analisi', 'Grazie, la richiesta è arrivata', 'Un consulente vi contatterà entro 24 ore lavorative per raccogliere i dati del magazzino.')

def form_lavoro():
    f = 'lv'
    sedi = [c for r, cc in REGIONI for c in cc]
    return form(f, 'Candidatevi in due minuti', [
        field(f + '-nome', 'Nome e cognome', auto='name'), field(f + '-telefono', 'Telefono', 'tel', auto='tel'),
        field(f + '-email', 'Email', 'email', req=False, auto='email'),
        field(f + '-ruolo', 'Ruolo', 'select', opts=['Magazziniere', 'Carrellista', 'Addetto al picking', 'Impiegato logistico']),
        field(f + '-sede', 'Sede preferita', 'select', opts=sedi, full=True),
        field(f + '-esperienza', 'Cosa sapete già fare', 'textarea', req=False, full=True, rows=3)],
        'Invia la candidatura', 'Grazie, la candidatura è arrivata', 'Se il profilo è in linea con le posizioni aperte, vi chiameremo dalla sede che avete scelto.')

def side(items):
    return ('<aside class="fside rv" style="--d:1"><h3>Cosa succede dopo</h3><ol>%s</ol><div class="fsc"><h3>Preferite parlarne?</h3>'
            '<p><a href="%s">%s%s</a><a href="mailto:%s">%s%s</a></p></div></aside>') % (
        ''.join('<li>%s</li>' % E(s) for s in items), TELH, ico('phone'), TEL, MAIL, ico('mail'), MAIL)

SIDE_B2B = ['Leggiamo la richiesta e verifichiamo i requisiti.', 'Un consulente vi contatta entro 24 ore lavorative.', 'Ricevete l\'analisi con costi e tempi.']
FAQ_B2B = [('Qual è la dimensione minima di una commessa?', 'Il nostro modello di commessa parte da 500.000 € l\'anno, con una durata di almeno 2 anni e un WMS attivo. Per progetti più piccoli proponiamo la <a href="/servizi/consulenza-logistica">consulenza logistica</a>.'),
           ('Cosa vuol dire che il servizio è misurato su oltre 30 KPI?', 'Ogni commessa ha indicatori di magazzino concordati con voi, ad esempio produttività, precisione degli ordini e tempi di evasione, con report periodici.'),
           ('Dovremo cambiare i nostri sistemi?', 'No. Lavoriamo con il vostro WMS e con i flussi che avete già, senza sostituirli.')]

# ------------------------------------------------------------------ home
FASI = [('Ricevimento', 'La merce arriva, noi la prendiamo in carico', 'Scarichiamo, controlliamo e registriamo ogni pallet in ingresso. Ogni movimento entra nel vostro WMS e nei report della commessa.', 'polo', 'truck'),
        ('Stoccaggio', 'Ogni pallet ha il suo posto', 'Le ubicazioni seguono la rotazione degli articoli, per accorciare percorsi e tempi di prelievo.', 'corsia', 'warehouse'),
        ('Picking', 'Ordini preparati e controllati', 'Preleviamo, controlliamo e imballiamo gli ordini. Per l\'e-commerce anche confezioni personalizzate con il vostro marchio.', 'imballo', 'box'),
        ('Spedizione', 'Caricato, spedito, misurato', 'Carichiamo e spediamo. Persone, mezzi e oltre 30 KPI della commessa restano sotto controllo ogni giorno.', 'soppalco', 'forklift')]

# ------------------------------------------------------------------ azienda
def p_azienda():
    m = banner([('Azienda', None)], 'Azienda', 'Dal 2007 progettiamo efficienza, insieme ai nostri clienti',
               'Logi83 – Servizi Outsourcing è una società di Prato specializzata in outsourcing logistico e organizzazione del magazzino.', 'squadra')
    m += ('<section class="sec" id="chi-siamo"><div class="wrap split"><div class="rv"><p class="eyebrow">Chi siamo</p><h2>Facciamo funzionare i magazzini dei nostri clienti</h2></div>'
          '<div class="prose rv" style="--d:1"><p>Le aziende ci affidano il loro magazzino, o una parte del lavoro: ricevimento, stoccaggio, picking, preparazione degli ordini e spedizione. Noi mettiamo persone formate, mezzi e un metodo, e misuriamo il servizio con indicatori concordati commessa per commessa.</p>'
          '<p>Oltre alla logistica di magazzino seguiamo trasporti, data entry e pulizie, e affianchiamo i clienti nella progettazione logistica. Siamo specializzati nella logistica di produzione, nella logistica alimentare e nella fashion supply chain.</p>'
          '<ol class="hist"><li><b>2007</b><p>Nasce a Prato LOGI 83 – Servizi Outsourcing.</p></li><li><b>Oggi</b><p>600 persone, 450 mezzi e più di 50 magazzini gestiti, con 15 sedi in Toscana, Liguria, Emilia-Romagna, Lombardia, Veneto e Marche.</p></li></ol></div></div></section>')
    m += '<section class="sec dk"><div class="wrap">%s%s</div></section>' % (
        sh('Logi83 in numeri', 'I numeri di un gruppo solido'),
        nums(NUM4[:2] + [('25', 'M€', 'fatturato')] + NUM4[2:] + [('15', '', 'sedi')]))
    m += '<section class="sec"><div class="wrap">%s%s</div></section>' % (
        sh('Come lavoriamo', 'Tre cose che non cambiano da una commessa all\'altra'),
        feats([('target', 'Commesse su misura', 'Ogni commessa ha la sua organizzazione, il suo organico e i suoi indicatori: oltre 30 KPI di magazzino, con report periodici.'),
               ('cap', 'Persone formate', 'Formazione su sicurezza, mezzi e procedure con <a href="/logistic-lab">LogisticLab</a>, il nostro progetto dedicato.'),
               ('shield', 'Qualità certificata', 'Sistema di gestione per la qualità UNI EN ISO 9001:2015, certificato da Bureau Veritas con accreditamento Accredia.')]))
    m += ('<section class="sec pan" id="mission"><div class="wrap">%s<div class="mv"><div class="stm rv"><p class="k">Mission</p><blockquote>Mettere competenze tecniche, affidabilità e garanzia di efficienza al servizio dei processi logistici dei nostri clienti.</blockquote></div>'
          '<div class="stm lt rv" style="--d:1"><p class="k">Vision</p><blockquote>Magazzini che migliorano ogni giorno, perché ascoltiamo le esigenze dei clienti, anche quelle non dette, e le trasformiamo in processi misurabili.</blockquote></div></div>'
          '<h3 class="h4 rv">I principi della nostra politica per la qualità</h3>%s</div></section>') % (
        sh('Mission e vision', 'Progettiamo efficienza, insieme.', 'Crediamo nei benefici dell\'outsourcing. Per questo strutturiamo i nostri servizi intorno alla piena soddisfazione del cliente, in trasparenza verso il mercato e verso i nostri partner.'),
        feats([('target', 'Il cliente al centro', 'Procedure e fasi operative pensate per ottimizzare il servizio e prevenire le inefficienze. Accordi chiari e completi, reclami risolti in modo tempestivo.'),
               ('scale', 'Rispetto delle regole', 'Rispetto della legislazione vigente e della norma UNI EN ISO 9001:2015, con la formazione necessaria per gli obblighi di legge e per ogni commessa.'),
               ('people', 'Leadership e comunicazione', 'Informazione, formazione e sensibilizzazione di tutti i lavoratori, e un dialogo aperto con clienti, fornitori e parti interessate.'),
               ('loop', 'Miglioramento continuo', 'Valutazione sistematica di rischi e opportunità, monitoraggio dei processi e riesame periodico della politica.')], cols=4))
    P = [('bv', 'Bureau Veritas', 'Certificazione', 'Certifica il nostro sistema di gestione per la qualità secondo la norma UNI EN ISO 9001:2015.'),
         ('accredia', 'Accredia', 'Accreditamento', 'L\'ente italiano di accreditamento: garantisce la validità della certificazione.'),
         ('confindustria', 'Confindustria Firenze', 'Associazione', 'Siamo associati a Confindustria Firenze.'),
         ('spazio', 'Spazio Società Cooperativa', 'Cooperativa partner', 'Cooperativa di Prato specializzata nel facchinaggio, nel carico e scarico delle merci e nel trasporto di carichi.'),
         ('skills', 'Skills Società Cooperativa', 'Cooperativa partner', 'Partner di Logi83.'),
         ('strategia', 'Strategia Futura', 'Partner', 'Partner di Logi83.')]
    m += '<section class="sec" id="qualita"><div class="wrap">%s<ul class="pgrid">%s</ul></div></section>' % (
        sh('Qualità e partner', 'Chi garantisce la qualità del servizio', 'Affidiamo alle cooperative partner le attività di facchinaggio e logistica delle nostre commesse, con gli stessi standard di qualità e sicurezza.'),
        ''.join('<li class="rv" style="--d:%d"><div class="lg">%s</div><p class="tg">%s</p><h3>%s</h3><p>%s</p></li>' % (i % 3, logo(k), E(t), E(n), E(d)) for i, (k, n, t, d) in enumerate(P)))
    m += ('<section class="sec pan"><div class="wrap split"><div class="rv">%s</div><dl class="kv rv" style="--d:1">'
          '<div><dt>Ragione sociale</dt><dd>LOGI 83 – Servizi Outsourcing S.r.l.</dd></div><div><dt>Partita IVA e codice fiscale</dt><dd>05800990482</dd></div>'
          '<div><dt>Sede operativa</dt><dd>%s</dd></div><div><dt>Sede legale</dt><dd>%s</dd></div>'
          '<div><dt>REA</dt><dd>PO-532866</dd></div><div><dt>PEC</dt><dd>%s</dd></div></dl></div></section>') % (
        sh('Dati aziendali', 'Logi83 in breve'), ADDR, LADDR, PEC)
    m += cta('Parliamo del vostro magazzino', 'Un\'analisi di fattibilità per capire se e quanto conviene esternalizzare.', (ANALISI, 'Richiedi un\'analisi'), ('/contatti', 'Contattaci'), 'soppalco')
    page('/azienda', 'Azienda', 'Logi83, società di outsourcing logistico di Prato dal 2007: chi siamo, mission e vision, qualità e partner.', 'azienda', m, 'squadra')

# ------------------------------------------------------------------ servizi
def p_servizi():
    m = banner([('Servizi', None)], 'Servizi', 'Dal deposito al software, tutta la logistica in un solo partner',
               'Potete affidarci tutto il magazzino o una parte del lavoro. In entrambi i casi misuriamo il servizio con gli stessi indicatori.', 'soppalco',
               '<a class="btn" href="%s">Richiedi un\'analisi %s</a>' % (ANALISI, ARR))
    rows = ''
    for i, (k, t, u, im, d, ic) in enumerate(SVCS):
        rows += ('<li class="srow%s"><figure class="rv clip">%s</figure><div class="rv" style="--d:1"><span class="sno">%02d</span><h3>%s</h3><p>%s</p>'
                 '<a class="btn line" href="%s">Scopri il servizio <span class="sr">%s</span> %s</a></div></li>') % (
            ' rev' if i % 2 else '', pic(im, SZ_HALF, alt=''), i + 1, E(t), E(d), u, E(t), ARR)
    m += '<section class="sec"><div class="wrap">%s<ol class="srows">%s</ol></div></section>' % (sh('Cinque servizi', 'Scegliete da dove partire'), rows)
    m += '<section class="sec pan"><div class="wrap">%s%s</div></section>' % (
        sh('Come lavoriamo', 'Dalla prima analisi al servizio misurato', 'Lo stesso metodo per ogni servizio: capire il vostro magazzino, progettare, partire e misurare.'),
        steps([('Analisi', 'Raccogliamo volumi, flussi e costi attuali del vostro magazzino.'), ('Progetto', 'Disegniamo organizzazione, organico e KPI.'),
               ('Avvio', 'Partiamo con un piano di subentro condiviso.'), ('Misura', 'Report periodici sugli indicatori concordati.')]))
    m += ('<section class="sec dk"><div class="wrap">%s<ul class="sett">%s</ul></div></section>') % (
        sh('Settori', 'Ogni filiera ha i suoi ritmi', 'Siamo specializzati nella logistica di produzione, nella logistica alimentare e nella fashion supply chain.'),
        ''.join('<li class="rv" style="--d:%d">%s<h3>%s</h3><p>%s</p></li>' % (i % 3, ico(ic), E(t), E(d)) for i, (ic, t, d) in enumerate(SETTORI)))
    m += cta('Non sapete da dove partire?', 'Con l\'analisi di fattibilità guardiamo volumi, spazi e processi e vi diciamo quale servizio conviene.', (ANALISI, 'Richiedi un\'analisi'), ('/contatti', 'Contattaci'))
    page('/servizi', 'Servizi', 'Logistica e deposito merci, consulenza logistica, logistica in outsourcing, software AI per la logistica e logistica per e-commerce.', 'servizi', m, 'soppalco')

def svc_page(key, h1, lead, cando, mid, stp, faqs, formsec=None):
    k, t, u, im, d, ic = [s for s in SVCS if s[0] == key][0]
    ct = '<a class="btn" href="%s">%s %s</a><a class="btn line lt" href="%s">%s %s</a>' % (
        '#analisi' if key == 'outsourcing' else '/contatti#scrivi', 'Richiedi un\'analisi' if key == 'outsourcing' else 'Contattaci', ARR, TELH, ico('phone'), TEL)
    m = banner([('Servizi', '/servizi'), (t, None)], 'Servizi', h1, lead, im, ct)
    m += '<section class="sec"><div class="wrap">%s%s</div></section>' % (sh('Cosa facciamo', cando[0], cando[1]), feats(cando[2]))
    m += mid
    m += '<section class="sec pan"><div class="wrap">%s%s</div></section>' % (sh('Come funziona', stp[0], stp[1]), steps(stp[2]))
    if formsec: m += formsec
    m += faq(faqs)
    others = [s for s in SVCS if s[0] != key]
    m += '<section class="sec pan"><div class="wrap">%s<ul class="sgrid four">%s</ul></div></section>' % (sh('Servizi', 'Altri servizi'), ''.join(scard(s, i) for i, s in enumerate(others)))
    if not formsec:
        m += cta('Parliamo del vostro magazzino', 'Raccontateci cosa vi serve: vi mettiamo in contatto con la persona giusta.', ('/contatti#scrivi', 'Scriveteci'), (ANALISI, 'Richiedi un\'analisi'))
    page(u, t, d, 'servizi', m, im)

def p_deposito():
    mid = ('<section class="sec"><div class="wrap mapw"><div class="rv">%s%s<a class="lnk" href="/contatti#sedi">Tutte le sedi %s</a></div><figure class="mapf rv" style="--d:1">%s</figure></div></section>') % (
        sh('Spazi', 'Superfici dedicate nei nostri depositi', 'Magazzini a Mantova, Verona, Arezzo e Firenze, collegati alla sede di Prato e alle altre sedi del gruppo.'), areas(), ARR, mapsvg('md'))
    svc_page('deposito', 'Logistica e deposito merci: spazi, persone e controllo di ogni pallet',
             'Riceviamo, stocchiamo e movimentiamo la vostra merce nei nostri depositi, con superfici dedicate a Mantova, Verona, Arezzo e Firenze.',
             ('Dal ricevimento alla spedizione', 'Ogni movimento entra nel vostro WMS e nei report della commessa.', [
                 ('truck', 'Ricevimento e controllo', 'Scarichiamo, controlliamo e registriamo ogni pallet in ingresso.'),
                 ('warehouse', 'Stoccaggio e ubicazione', 'Ogni pallet ha il suo posto: le ubicazioni seguono la rotazione degli articoli.'),
                 ('chart', 'Gestione delle scorte', 'Giacenze allineate al vostro WMS, con inventari e report periodici.'),
                 ('box', 'Picking e preparazione ordini', 'Preleviamo, controlliamo e imballiamo gli ordini.'),
                 ('forklift', 'Facchinaggio', 'Carico, scarico e movimentazione delle merci con personale formato.'),
                 ('truck', 'Carico e trasporto', 'Carichiamo i mezzi e, se vi serve, seguiamo anche il trasporto.')]),
             mid,
             ('Quattro passaggi, sempre sotto controllo', 'Il viaggio del pallet, dal camion in arrivo a quello in partenza.', [
                 ('Ricevimento', 'La merce arriva, noi la prendiamo in carico.'), ('Stoccaggio', 'Ogni pallet nella sua ubicazione.'),
                 ('Picking', 'Ordini preparati e controllati.'), ('Spedizione', 'Caricato, spedito, misurato.')]),
             [('In quali città avete magazzini?', 'Abbiamo superfici dedicate a Mantova, Verona, Arezzo e Firenze, e 15 sedi in tutto. Le trovate nella pagina <a href="/contatti#sedi">Contatti</a>.'),
              ('Gestite anche il trasporto?', 'Sì: oltre al magazzino seguiamo trasporti e facchinaggio, con un solo referente.'),
              ('Posso usare il mio WMS?', 'Sì. Lavoriamo con il vostro WMS e con i flussi che avete già.')])

def p_consulenza():
    mid = ('<section class="sec"><div class="wrap proof">%s<div class="cert rv" style="--d:1"><h3>Anche per i progetti più piccoli</h3>'
           '<p>Se il vostro magazzino non raggiunge la soglia del nostro modello di commessa, la consulenza è il punto di partenza: progettiamo con voi e applicate il progetto con il vostro personale.</p>'
           '<h3>E se poi volete esternalizzare</h3><p>Lo stesso progetto può diventare una commessa di <a href="/servizi/logistica-in-outsourcing">logistica in outsourcing</a>, gestita da noi.</p></div></div></section>') % case33()
    svc_page('consulenza', 'Consulenza logistica per un magazzino più efficiente e più redditizio',
             'Analizziamo flussi, spazi e processi del vostro magazzino e progettiamo con voi un\'organizzazione che costa meno e rende di più.',
             ('Analisi, progetto e misura', 'Vi affianchiamo nella progettazione logistica, dal magazzino che avete a quello che vi serve.', [
                 ('chart', 'Analisi dei flussi', 'Volumi, percorsi e tempi: dove si perde efficienza e quanto costa.'),
                 ('layout', 'Layout e ubicazioni', 'Disposizione delle aree e delle scaffalature, ubicazioni per rotazione.'),
                 ('list', 'Segmentazione ABC-FMR', 'Articoli classificati per valore e frequenza di movimentazione.'),
                 ('target', 'KPI e controllo', 'Gli indicatori giusti per misurare il servizio, con report periodici.'),
                 ('loop', 'Valutazione dell\'outsourcing', 'Vi diciamo se e quanto conviene esternalizzare il magazzino.'),
                 ('doc', 'Progettazione logistica', 'Assistenza nella progettazione di nuovi magazzini e processi.')]),
             mid,
             ('Dal primo incontro ai risultati', 'Un percorso in quattro fasi, con obiettivi misurabili.', [
                 ('Ascolto', 'Obiettivi, vincoli e numeri del vostro magazzino.'), ('Analisi', 'Flussi, spazi, articoli e costi.'),
                 ('Progetto', 'Organizzazione, layout e KPI.'), ('Affiancamento', 'Vi accompagniamo nell\'avvio e misuriamo i risultati.')]),
             [('La consulenza è adatta anche a magazzini piccoli?', 'Sì: è il punto di partenza per i progetti sotto la soglia del nostro modello di commessa.'),
              ('Dopo la consulenza dobbiamo affidarvi il magazzino?', 'No. Potete applicare il progetto con il vostro personale, oppure affidarci la gestione in outsourcing.'),
              ('Che cos\'è la segmentazione ABC-FMR?', 'È una classificazione degli articoli per valore (A, B, C) e per frequenza di movimentazione (fast, medium, rare). Serve a decidere ubicazioni e percorsi di prelievo.')])

def p_outsourcing():
    mid = ('<section class="sec"><div class="wrap split"><figure class="ph2 rv clip">%s</figure><div class="rv" style="--d:1"><p class="eyebrow">Il modello di commessa</p><h2>Pensato per i magazzini che vogliono crescere</h2>'
           '<p class="intro">Il nostro modello di commessa è costruito per progetti con un valore annuo di almeno 500.000 €, una durata di almeno 2 anni e un WMS attivo.</p>'
           '<ul class="reqs"><li><b>500.000 €</b><span>valore minimo annuo</span></li><li><b>2 anni</b><span>durata minima</span></li><li><b>WMS</b><span>attivo</span></li></ul>'
           '<p class="h4">Dove siamo più forti</p><ul class="chips"><li>%s Logistica di produzione</li><li>%s Logistica alimentare</li><li>%s Fashion supply chain</li></ul></div></div></section>') % (
        pic('riunione', SZ_HALF), ico('forklift'), ico('box'), ico('tag'))
    fs = ('<section class="sec" id="analisi"><div class="wrap">%s<div class="fwrap">%s%s</div></div></section>') % (
        sh('Analisi di fattibilità', 'Conviene esternalizzare il vostro magazzino?', 'Due minuti per raccontarci il magazzino: guardiamo volumi, spazi e processi e vi diciamo se e quanto conviene.'),
        form_analisi(), side(SIDE_B2B))
    svc_page('outsourcing', 'Esternalizzate il magazzino a chi ne gestisce più di 50 in Italia',
             'Gestiamo il vostro magazzino con persone nostre, processi condivisi e KPI concordati con voi. Facchinaggio compreso.',
             ('Il vostro magazzino, gestito da noi', 'Nei vostri spazi o nei nostri depositi, con un solo interlocutore.', [
                 ('warehouse', 'Gestione completa', 'Ricevimento, stoccaggio, picking, preparazione ordini e spedizione.'),
                 ('forklift', 'Facchinaggio', 'Carico, scarico e movimentazione con personale formato.'),
                 ('people', 'Organico flessibile', 'Più persone nei picchi stagionali e nelle promozioni, senza assumere.'),
                 ('target', 'KPI e report', 'Indicatori concordati e report periodici: sapete quanto costa ogni attività.'),
                 ('loop', 'Subentro graduale', 'Un piano di avvio condiviso, senza fermare il magazzino.'),
                 ('phone', 'Un solo referente', 'Magazzino, facchinaggio e trasporti con un unico interlocutore.')]),
             mid,
             ('Tre passi per partire', 'Dall\'analisi di fattibilità all\'avvio della commessa.', [
                 ('Analisi', 'Raccogliamo volumi, flussi e costi attuali del vostro magazzino.'), ('Progetto', 'Disegniamo organizzazione, organico e KPI della commessa.'),
                 ('Avvio', 'Partiamo con un piano di subentro e report periodici.')]),
             FAQ_B2B, fs)

def swdiagram():
    L = [('ERP', 'gestionale aziendale', 70), ('WMS', 'magazzino', 160), ('Gestionale HR', 'persone', 250), ('E-commerce', 'ordini online', 340)]
    R = [('Piano delle persone', 150), ('Piano delle attività', 260)]
    s = ('<svg class="swd" viewBox="0 0 720 420" role="img" aria-labelledby="swd-t"><title id="swd-t">Il software legge i dati di ERP, WMS, gestionale HR ed e-commerce e produce il piano delle persone e delle attività</title>')
    for t, sub, cy in L:
        s += '<path class="ln" d="M200 %d C250 %d 250 205 290 205"/>' % (cy, cy)
    for t, cy in R:
        s += '<path class="ln y" d="M430 205 C470 205 470 %d 510 %d"/>' % (cy, cy)
    for t, sub, cy in L:
        s += '<rect class="bx" x="20" y="%d" width="180" height="58" rx="10"/><text class="t1" x="38" y="%d">%s</text><text class="t2" x="38" y="%d">%s</text>' % (cy - 29, cy - 3, t, cy + 16, sub)
    s += ('<rect class="core" x="290" y="135" width="140" height="140" rx="22"/><g transform="translate(332 160) scale(2.3)" class="cic">%s</g>'
          '<text class="t3" x="360" y="248" text-anchor="middle">Pianificazione</text>') % ICONS['ai']
    for t, cy in R:
        s += '<rect class="out" x="510" y="%d" width="190" height="62" rx="10"/><circle cx="534" cy="%d" r="7" class="yd"/><text class="t1 w" x="550" y="%d">%s</text>' % (cy - 31, cy, cy + 6, t)
    return s + '<text class="t2" x="20" y="404">Legge i dati dei vostri sistemi, senza sostituirli</text></svg>'

def p_software():
    mid = ('<section class="sec"><div class="wrap split"><figure class="swf rv clip">%s</figure><div class="rv" style="--d:1"><p class="eyebrow">Senza cambiare gestionale</p>'
           '<h2>Non sostituisce ERP, WMS e gestionale HR: acquisisce i dati che producono</h2>'
           '<ul class="ticks"><li>Si collega a ERP, WMS, gestionale HR ed e-commerce</li><li>Pianifica persone e attività con l\'intelligenza artificiale</li>'
           '<li>Un piano unico per chi organizza il magazzino</li><li>Nessuna migrazione: i vostri sistemi restano quelli di oggi</li></ul></div></div></section>') % swdiagram()
    svc_page('software', 'Software AI per pianificare persone e attività in magazzino',
             'Il nostro software legge i dati di ERP, WMS, gestionale HR ed e-commerce e pianifica persone e attività, senza sostituire i sistemi che usate già.',
             ('Dai dati dei sistemi al piano di lavoro', 'Un livello di pianificazione sopra i gestionali che avete già.', [
                 ('warehouse', 'Dati dal WMS', 'Il lavoro di magazzino da pianificare.'),
                 ('doc', 'Dati dall\'ERP', 'Le informazioni del gestionale aziendale.'),
                 ('people', 'Dati dal gestionale HR', 'Le persone disponibili.'),
                 ('cart', 'Dati dall\'e-commerce', 'Gli ordini online, se ne avete.'),
                 ('ai', 'Pianificazione', 'Il software incrocia i dati e propone il piano.'),
                 ('list', 'Piano di persone e attività', 'Chi fa cosa, e quando.')]),
             mid,
             ('Come si parte', 'Dalla demo al software collegato ai vostri sistemi.', [
                 ('Demo', 'Vi mostriamo il software e verifichiamo i sistemi che usate.'), ('Collegamento', 'Colleghiamo ERP, WMS, gestionale HR ed e-commerce.'),
                 ('Pianificazione', 'Il piano di persone e attività, pronto da usare.')]),
             [('Devo cambiare il mio WMS o il mio ERP?', 'No: il software dialoga con i sistemi che avete già e ne acquisisce i dati, senza sostituirli.'),
              ('Con quali sistemi funziona?', 'Con ERP, WMS, gestionale HR e piattaforme e-commerce. Indicateci i vostri nel <a href="/contatti#scrivi">modulo di contatto</a>: verifichiamo con voi il collegamento.')])

def p_ecommerce():
    mid = ('<section class="sec"><div class="wrap split rev"><figure class="ph2 rv clip">%s</figure><div class="rv" style="--d:1"><p class="eyebrow">Per i brand che vendono online</p><h2>Voi pensate a vendere, al resto pensiamo noi</h2>'
           '<p class="intro">Dallo stoccaggio al pacco pronto per il corriere, collegati al vostro shop.</p><ul class="ticks"><li>Stoccaggio, picking e imballo</li><li>Confezioni personalizzate con il vostro marchio</li><li>Gestione dei resi, se vi serve</li></ul></div></div></section>') % pic('tablet', SZ_HALF)
    svc_page('ecommerce', 'Logistica per e-commerce: gestiamo, personalizziamo e spediamo i vostri ordini',
             'Dallo stoccaggio al pacco pronto per il corriere, collegati al vostro shop. Voi pensate a vendere.',
             ('Tutto quello che succede dopo il clic', 'Un magazzino che lavora al ritmo del vostro shop.', [
                 ('link', 'Collegamento allo shop', 'Gli ordini arrivano in automatico dalla piattaforma e-commerce.'),
                 ('warehouse', 'Stoccaggio', 'Riceviamo e ubichiamo la merce, giacenze sempre aggiornate.'),
                 ('box', 'Picking e imballo', 'Prepariamo e controlliamo ogni ordine.'),
                 ('tag', 'Confezioni personalizzate', 'Pacchi che vi somigliano, con il vostro marchio.'),
                 ('truck', 'Spedizione', 'Il pacco pronto per il corriere.'),
                 ('return', 'Resi', 'Gestione dei resi e rimessa a stock.')]),
             mid,
             ('Tre passi per partire', 'Dall\'integrazione al primo ordine evaso.', [
                 ('Integrazione', 'Colleghiamo lo shop e importiamo il catalogo.'), ('Stoccaggio', 'Riceviamo e ubichiamo la merce.'), ('Evasione', 'Prepariamo e spediamo gli ordini ogni giorno.')]),
             [('Con quali piattaforme lavorate?', 'Indicateci la vostra nel <a href="/contatti#scrivi">modulo di contatto</a>: verifichiamo con voi il collegamento con lo shop e con il vostro gestionale.'),
              ('Gestite anche i resi?', 'Sì, se vi serve: la gestione dei resi e la rimessa a stock fanno parte del servizio.')])

# ------------------------------------------------------------------ LogisticLab
def p_lab():
    m = banner([('LogisticLab', None)], 'LogisticLab', 'LogisticLab, il nostro progetto per la formazione e la sicurezza',
               'Persone formate sono la base di un magazzino efficiente e sicuro. Con LogisticLab formiamo magazzinieri e addetti alla logistica su sicurezza, mezzi e procedure.',
               'formazione', '<a class="btn" href="#corsi">I corsi %s</a><a class="btn line lt" href="/contatti?argomento=corsi#scrivi">Richiedi informazioni</a>' % ARR)
    m += '<section class="sec"><div class="wrap">%s%s</div></section>' % (
        sh('Perché LogisticLab', 'Formazione e sicurezza, prima di tutto', 'La formazione è uno dei principi della nostra politica per la qualità: quella necessaria per gli obblighi di legge e quella specifica per le esigenze di ogni commessa.'),
        feats([('shield', 'Sicurezza', 'I rischi del magazzino, i dispositivi di protezione e i comportamenti corretti, per lavorare senza incidenti.'),
               ('forklift', 'Competenze', 'Mezzi, procedure e strumenti di lavoro: quello che serve per ogni ruolo e per ogni commessa.'),
               ('people', 'Consapevolezza', 'Informazione e sensibilizzazione di tutti i lavoratori sul ruolo che ognuno svolge.')]))
    C = [('shield', 'Per tutti', 'Sicurezza in magazzino', 'Le basi per lavorare in sicurezza, dal primo giorno.', ['Rischi tipici del magazzino', 'Dispositivi di protezione individuale', 'Movimentazione manuale dei carichi', 'Segnaletica, percorsi ed emergenze']),
         ('forklift', 'Carrellisti', 'Carrelli elevatori', 'Conduzione dei carrelli elevatori in sicurezza, teoria e pratica.', ['Controlli prima dell\'uso', 'Stabilità, portata e baricentro', 'Manovre e stoccaggio in quota', 'Prova pratica in area dedicata']),
         ('box', 'Addetti al picking', 'Picking e preparazione ordini', 'Prelevare, controllare e imballare in modo preciso e veloce.', ['Liste di prelievo e terminali', 'Prelievo e controllo degli ordini', 'Imballo e confezioni', 'Gli errori più comuni e come evitarli']),
         ('truck', 'Magazzinieri', 'Ricevimento e spedizione', 'Le operazioni alle baie di carico, in entrata e in uscita.', ['Controllo della merce in ingresso', 'Documenti di trasporto', 'Carico dei mezzi', 'Etichettatura e tracciabilità']),
         ('target', 'Capisquadra', 'Coordinamento e KPI', 'Organizzare il lavoro di una squadra e misurarlo.', ['Organizzazione dei turni', 'Indicatori di magazzino', 'Qualità e gestione delle non conformità', 'Comunicazione con il cliente'])]
    m += '<section class="sec pan" id="corsi"><div class="wrap">%s<ul class="crs">%s<li class="rv clip crimg">%s</li></ul></div></section>' % (
        sh('I corsi', 'Corsi per magazzinieri e addetti alla logistica di magazzino', 'Cinque percorsi per ruolo. Ognuno unisce teoria in aula e pratica in magazzino, in piccoli gruppi.'),
        ''.join('<li class="cr rv" style="--d:%d"><div class="crt"><span class="fi">%s</span><div><p class="tg">%s</p><h3>%s</h3></div></div><p>%s</p><ul>%s</ul><p class="meta"><span>Aula + pratica</span><span>Piccoli gruppi</span></p></li>' % (
            i % 3, ico(ic), E(tg), E(t), E(d), ''.join('<li>%s</li>' % E(x) for x in L)) for i, (ic, tg, t, d, L) in enumerate(C)),
        pic('coordinamento', SZ_CARD))
    m += '<section class="sec"><div class="wrap">%s%s</div></section>' % (
        sh('Come funziona', 'Dalla richiesta al primo giorno in aula'),
        steps([('Richiesta', 'Diteci quali corsi e per quante persone.'), ('Calendario', 'Vi proponiamo date e sede.'), ('Aula', 'Teoria con i nostri formatori.'), ('Pratica', 'Esercitazioni in magazzino.')]))
    m += cta('Volete formare il vostro personale?', 'Raccontateci quante persone e su quali temi: vi proponiamo il percorso.', ('/contatti?argomento=corsi#scrivi', 'Richiedi informazioni'), ('/lavora-con-noi', 'Lavora con noi'), 'formazione')
    page('/logistic-lab', 'LogisticLab · Corsi per magazzinieri', 'LogisticLab, il progetto di Logi83 per la formazione e la sicurezza: corsi per magazzinieri e addetti alla logistica di magazzino.', 'lab', m, 'formazione')

# ------------------------------------------------------------------ contatti
def p_contatti():
    m = banner([('Contatti', None)], 'Contatti', 'Parliamo del vostro magazzino',
               'Chiamateci, scriveteci o compilate il modulo: vi mettiamo in contatto con la persona giusta.', 'tablet')
    m += ('<section class="sec"><div class="wrap"><ul class="ccards">'
          '<li class="rv"><a href="%s"><span class="fi">%s</span><span>Telefono</span><b>%s</b></a></li>'
          '<li class="rv" style="--d:1"><a href="mailto:%s"><span class="fi">%s</span><span>Email</span><b>%s</b></a></li>'
          '<li class="rv" style="--d:2"><a href="mailto:%s"><span class="fi">%s</span><span>PEC</span><b>%s</b></a></li>'
          '<li class="rv" style="--d:3"><a href="%s" target="_blank" rel="noopener"><span class="fi">%s</span><span>Sede operativa</span><b>%s</b></a></li></ul></div></section>') % (
        TELH, ico('phone'), TEL, MAIL, ico('mail'), MAIL, PEC, ico('doc'), PEC, MAPS, ico('pin'), ADDR)
    m += '<section class="sec pan" id="scrivi"><div class="wrap">%s<div class="fwrap">%s%s</div></div></section>' % (
        sh('Modulo di contatto', 'Scriveteci', 'Scegliete l\'argomento: il messaggio arriva direttamente a chi se ne occupa.'),
        form_contatto(), side(['Il messaggio arriva a chi segue l\'argomento scelto.', 'Vi rispondiamo per email o per telefono.', 'Se serve, fissiamo un incontro.']))
    m += ('<section class="sec" id="sedi"><div class="wrap mapw"><div class="rv">%s%s<div class="sedi2"><div><p class="k">Sede operativa</p><p>%s</p></div><div><p class="k">Sede legale</p><p>%s</p></div></div>'
          '<a class="btn line" href="%s" target="_blank" rel="noopener">Indicazioni stradali %s</a></div><figure class="mapf rv clip" style="--d:1">%s</figure></div></section>') % (
        sh('Dove siamo', '15 sedi tra Tirreno e Adriatico', 'La sede è a Prato. Magazzini e commesse in Toscana, Liguria, Emilia-Romagna, Lombardia, Veneto e Marche.'),
        regioni(), ADDR, LADDR, MAPS, ARR, mapsvg('mc'))
    m += cta('Cercate lavoro in magazzino?', 'Magazzinieri, carrellisti e addetti al picking nelle nostre sedi. Candidarsi richiede due minuti.', ('/lavora-con-noi', 'Lavora con noi'), None, 'benvenuto')
    page('/contatti', 'Contatti', 'Telefono, email, PEC e sedi di Logi83, con il modulo di contatto.', 'contatti', m, 'tablet')

def p_lavora():
    m = banner([('Contatti', '/contatti'), ('Lavora con noi', None)], 'Lavora con noi', 'Lavora in magazzino con Logi83',
               'Cerchiamo magazzinieri, carrellisti e addetti al picking nelle nostre sedi. Candidarsi richiede due minuti.', 'benvenuto',
               '<a class="btn" href="#candidatura">Candidati ora %s</a>' % ARR)
    m += '<section class="sec"><div class="wrap">%s%s</div></section>' % (
        sh('Perché lavorare con noi', 'Un lavoro stabile, vicino a casa'),
        feats([('people', 'Un gruppo solido', '600 persone al lavoro in oltre 50 magazzini.'),
               ('cap', 'Formazione', 'Corsi su sicurezza e procedure prima di iniziare, con <a href="/logistic-lab">LogisticLab</a>.'),
               ('pin', 'Vicino a casa', 'Scegliete la sede più comoda tra le nostre 15.')]))
    m += '<section class="sec pan"><div class="wrap">%s%s</div></section>' % (
        sh('Ruoli', 'Chi cerchiamo'),
        feats([('warehouse', 'Magazziniere', 'Ricevimento, stoccaggio e spedizione delle merci.'), ('forklift', 'Carrellista', 'Movimentazione dei pallet con il carrello elevatore. Serve il patentino.'),
               ('box', 'Addetto al picking', 'Prelievo, controllo e imballo degli ordini.'), ('doc', 'Impiegato logistico', 'Documenti, sistemi di magazzino e rapporti con i clienti.')], cols=4))
    m += '<section class="sec"><div class="wrap">%s%s</div></section>' % (
        sh('Come funziona', 'Tre passi per iniziare'),
        steps([('Candidatura', 'Compilate il modulo in due minuti.'), ('Colloquio', 'Vi chiamiamo se il profilo è in linea.'), ('Inizio', 'Formazione e primo giorno in sede.')]))
    m += '<section class="sec pan" id="candidatura"><div class="wrap">%s<div class="fwrap">%s%s</div></div></section>' % (
        sh('Candidatura', 'Candidatevi in due minuti', 'Nessun curriculum obbligatorio: bastano il ruolo, la sede e un recapito.'),
        form_lavoro(), side(['Riceviamo la candidatura nella sede scelta.', 'Se il profilo è in linea vi chiamiamo.', 'Colloquio e formazione prima di iniziare.']))
    m += faq([('Serve esperienza?', 'Per alcune mansioni no: indicate nel modulo cosa sapete già fare.'), ('Serve il patentino del carrello elevatore?', 'Solo per il ruolo di carrellista.')])
    page('/lavora-con-noi', 'Lavora con noi', 'Lavora in magazzino con Logi83: magazzinieri, carrellisti, addetti al picking e impiegati logistici.', 'contatti', m, 'benvenuto')

def p_404():
    m = ('<section class="sec nf"><div class="wrap"><p class="nfn" aria-hidden="true">404</p><h1>Questa pagina non esiste</h1><p class="intro">Forse è stata spostata. Ripartite da qui:</p>'
         '<div class="ctas"><a class="btn" href="/">Home</a><a class="btn line" href="/servizi">Servizi</a><a class="btn line" href="/contatti">Contatti</a></div></div></section>')
    page('/404', 'Pagina non trovata', 'Pagina non trovata', None, m)

# ------------------------------------------------------------------ landing per le campagne (fuori dal menu)
from campagne_dati import LP, SIDE_B2B as LP_SIDE_B2B
AREE_LP = ['Toscana', 'Veneto', 'Lombardia', 'Emilia-Romagna', 'Marche', 'Liguria', 'Altra regione']
SETT_LP = ['Food & Beverage', 'Abbigliamento e fashion', 'Arredamento', 'Cosmetica', 'E-commerce', 'Produzione industriale', 'Altro']
SEDI_LP = ['Prato', 'Firenze', 'Arezzo', 'Verona', 'Mantova', 'Altra sede']
CORSI_LP = ['Sicurezza in magazzino', 'Carrelli elevatori', 'Picking e preparazione ordini', 'Ricevimento e spedizione', 'Coordinamento e KPI']

def grp(fid, label, kind, opts, req=True, name=None, full=True):
    """Gruppo di scelte (radio o checkbox) con legenda ed errore."""
    nm = name or fid.split('-', 1)[1]
    t = 'radio' if kind == 'radio' else 'checkbox'
    return ('<fieldset class="fld grp%s" id="%s" data-group="%s"%s aria-describedby="%s-e"><legend>%s%s</legend><div class="chs">%s</div><p class="err" id="%s-e" hidden></p></fieldset>') % (
        ' full' if full else '', fid, nm, ' data-req="1"' if req else '', fid, E(label),
        '' if req else ' <span class="opt">(facoltativo)</span>' if kind == 'radio' else ' <span class="opt">(anche più di una)</span>',
        ''.join('<label><input type="%s" name="%s" value="%s"><span>%s</span></label>' % (t, nm, E(o), E(o)) for o in opts), fid)

def lp_fields(kind, f):
    nome, email = field(f + '-nome', 'Nome e cognome', auto='name'), field(f + '-email', 'Email di lavoro', 'email', auto='email')
    azienda = field(f + '-azienda', 'Azienda', auto='organization')
    tel_opt = field(f + '-telefono', 'Telefono', 'tel', req=False, auto='tel')
    if kind == 'commessa':
        return [field(f + '-settore', 'Settore', 'select', opts=SETT_LP), field(f + '-area', 'Dove serve il servizio?', 'select', opts=AREE_LP),
                field(f + '-pallet', 'Pallet movimentati al mese', 'select', req=False, opts=['Meno di 500', '500–2.000', '2.000–5.000', 'Oltre 5.000'], full=True),
                nome, azienda, email, field(f + '-telefono', 'Telefono', 'tel', auto='tel')]
    if kind == 'deposito':
        return [field(f + '-merce', 'Che merce volete depositare?', full=True), field(f + '-area', 'In quale zona?', 'select', opts=['Mantova', 'Verona', 'Arezzo', 'Firenze', 'Prato', 'Altra zona']),
                field(f + '-posti', 'Posti pallet a stock', 'select', req=False, opts=['Meno di 200', '200–1.000', '1.000–5.000', 'Oltre 5.000']),
                nome, azienda, email, tel_opt]
    if kind == 'consulenza':
        return [field(f + '-obiettivo', 'Cosa volete ottenere?', 'select', opts=['Ridurre i costi', 'Riorganizzare layout e ubicazioni', 'Aumentare la produttività', 'Misurare il servizio con KPI', 'Valutare l\'outsourcing'], full=True),
                nome, azienda, email, tel_opt]
    if kind == 'software':
        return [grp(f + '-sistemi', 'Quali sistemi usate?', 'check', ['ERP', 'WMS', 'Gestionale HR', 'Piattaforma e-commerce']),
                field(f + '-persone', 'Persone in magazzino', 'select', req=False, opts=['Meno di 20', '20–100', 'Oltre 100'], full=True),
                nome, azienda, email, tel_opt]
    if kind == 'ecommerce':
        return [field(f + '-piattaforma', 'Piattaforma', 'select', opts=['Shopify', 'WooCommerce', 'Magento', 'PrestaShop', 'Altra']),
                field(f + '-ordini', 'Ordini al giorno', 'select', opts=['Meno di 100', '100–500', '500–2.000', 'Oltre 2.000']),
                grp(f + '-servizi', 'Servizi che vi servono', 'check', ['Stoccaggio', 'Picking e imballo', 'Confezioni personalizzate', 'Gestione resi'], req=False),
                nome, azienda, email, tel_opt]
    if kind == 'corsi':
        return [grp(f + '-chi', 'Chi siete?', 'radio', ['Un\'azienda', 'Un lavoratore o una lavoratrice', 'Cerco lavoro in magazzino']),
                grp(f + '-corsi', 'Corsi che vi interessano', 'check', CORSI_LP),
                field(f + '-persone', 'Quante persone?', 'select', req=False, opts=['1', '2–5', '6–15', 'Oltre 15']), field(f + '-sede', 'Sede preferita', 'select', req=False, opts=SEDI_LP),
                nome, field(f + '-email', 'Email', 'email', auto='email'), tel_opt]
    if kind == 'lavoro':
        return [field(f + '-mansione', 'Che lavoro cercate?', 'select', opts=['Magazziniere', 'Carrellista', 'Addetto al picking', 'Impiegato logistico']),
                field(f + '-sede', 'Sede preferita', 'select', opts=SEDI_LP), nome, field(f + '-telefono', 'Telefono', 'tel', auto='tel'),
                field(f + '-email', 'Email', 'email', req=False, auto='email', full=True)]

LP_FORM_TITLE = {'commessa': 'Analisi di fattibilità', 'deposito': 'Richiesta di spazi', 'consulenza': 'Richiesta di consulenza', 'software': 'Richiesta di demo',
                 'ecommerce': 'Preventivo per il vostro shop', 'corsi': 'Informazioni sui corsi', 'lavoro': 'Candidatura'}
LP_OK = {'commessa': ('Grazie, la richiesta è arrivata', 'Un consulente vi contatta entro 24 ore lavorative per completare l\'analisi.'),
         'deposito': ('Richiesta ricevuta', 'Verifichiamo la disponibilità di spazi nella zona che avete indicato e vi inviamo una proposta.'),
         'consulenza': ('Grazie, parliamo del vostro magazzino', 'Un consulente vi contatta per fissare un primo incontro.'),
         'software': ('Richiesta di demo ricevuta', 'Vi contattiamo per fissare la demo e verificare il collegamento con i sistemi che usate.'),
         'ecommerce': ('Grazie, la richiesta è arrivata', 'Un consulente vi contatta entro 24 ore lavorative con il preventivo.'),
         'corsi': ('Richiesta ricevuta', 'Vi inviamo il calendario e i dettagli dei corsi che avete scelto.'),
         'lavoro': ('Candidatura ricevuta', 'La riceve l\'ufficio del personale della sede che avete scelto. Se il profilo è in linea vi chiamiamo per un colloquio.')}
LP_EVENT = {'corsi': 'richiesta_corso', 'lavoro': 'candidatura'}   # tutte le altre: generate_lead

def lp_form(k, L):
    kind, f = L['form'], 'lp'
    pr = (" data-preset='%s'" % E(json.dumps(L['preset'], ensure_ascii=False))) if L.get('preset') else ''
    ok_t, ok_p = LP_OK[kind]
    return ('<form class="form lpform" id="lpf" novalidate aria-labelledby="lpf-t" data-lp="%s" data-kind="%s" data-event="%s"%s data-ok-title="%s" data-ok-text="%s">'
            '<h2 id="lpf-t">%s</h2><p class="req">Un minuto. I campi senza «facoltativo» sono obbligatori.</p><div class="esum" tabindex="-1" hidden></div><div class="fgr">%s'
            '<div class="fld full chk"><input type="checkbox" id="lp-privacy" name="privacy" required aria-required="true">'
            '<label for="lp-privacy">Ho letto la <a href="%s" target="_blank" rel="noopener">privacy policy</a> e acconsento a essere ricontattato.</label>'
            '<p class="err" id="lp-privacy-e" hidden></p></div></div><button type="submit" class="btn">%s %s</button>'
            '<p class="fnote">%s Preferite parlarne? <a href="%s">%s</a></p></form>') % (
        '/campagne/' + k, kind, LP_EVENT.get(kind, 'generate_lead'), pr, E(ok_t), E(ok_p), E(LP_FORM_TITLE[kind]), ''.join(lp_fields(kind, f)),
        PRIV, E(L['cta']), ARR, ico('phone'), TELH, TEL)

def p_landing(k):
    L = LP[k]
    job = L['form'] == 'lavoro'
    side = L.get('side') or (['Riceviamo la candidatura nella sede scelta.', 'Se il profilo è in linea vi chiamiamo.', 'Colloquio e formazione prima di iniziare.'] if job else LP_SIDE_B2B)
    ads = L.get('ads')
    kwjs = ''
    if ads:   # ?kw=: solo varianti predefinite (titolo, sottotitolo, preset), mai testo libero dall'URL
        V = {s: [v[0], v[1] if len(v) > 1 else None, v[2] if len(v) > 2 else None] for s, v in ads['kw'].items()}
        kwjs = ("<script>(function(){var V=%s,k=(new URLSearchParams(location.search).get('kw')||'').toLowerCase(),v=Object.prototype.hasOwnProperty.call(V,k)&&V[k];if(!v)return;"
                "var h=document.getElementById('lph1');h.textContent='';v[0].split(' ').forEach(function(w,i){var o=document.createElement('span'),s=document.createElement('span');"
                "o.className='w';s.style.setProperty('--i',i);s.textContent=w;o.appendChild(s);h.appendChild(o);h.appendChild(document.createTextNode(' '))});"
                "if(v[1])document.getElementById('lpsub').textContent=v[1];if(v[2])window.LP_PRESET=v[2];document.title=v[0]+' · Logi83'})()</script>") % json.dumps(V, ensure_ascii=False).replace('</', '<\\/')
    proof = ''.join('<li><b>%s</b><span>%s</span></li>' % (n, l) for n, l in [('600', 'persone al lavoro'), ('450', 'mezzi'), ('50+', 'magazzini gestiti'), ('30+', 'KPI di magazzino')])
    m = ('<section class="lph"><div class="lphi">%s</div><div class="wrap lphw"><div class="lpt"><p class="eyebrow lt">%s</p><h1 class="sw" id="lph1">%s</h1><p class="lead" id="lpsub">%s</p>%s'
         '<ul class="ticks lt">%s</ul><a class="btn white lpgo" href="#lpf">%s %s</a></div><div class="lpfw" id="lpform">%s</div></div></section>') % (
        pic(L['img'], '100vw', alt='', lazy=False), 'Lavora con noi' if job else 'Logi83 · logistica in outsourcing dal 2007', words(E(L['h1'])), E(L['sub']), kwjs,
        ''.join('<li>%s</li>' % E(t) for t in L['ticks']), E(L['cta']), ARR, lp_form(k, L))
    m += '<section class="lpproof"><div class="wrap"><ul class="lpn">%s</ul>%s</div></section>' % (proof, logostrip(('bv', 'accredia', 'confindustria')))
    m += '<section class="sec"><div class="wrap">%s<ul class="feats c3">%s</ul></div></section>' % (
        sh('Perché lavorare con noi' if job else 'Perché Logi83', 'Perché lavorare con noi' if job else 'Perché sceglierci'),
        ''.join('<li class="rv" style="--d:%d"><span class="fi">%s</span><h3>%s</h3><p>%s</p></li>' % (i, ico(['check', 'target', 'shield'][i]), E(a), E(b)) for i, (a, b) in enumerate(L['why'])))
    m += '<section class="sec pan"><div class="wrap">%s%s<div class="lpnext rv"><h3>Cosa succede dopo la richiesta</h3><ol>%s</ol></div></div></section>' % (
        sh('Come funziona', 'Tre passi per partire'), steps(L['steps']), ''.join('<li>%s</li>' % E(s) for s in side))
    m += faq(L['faq'])
    m += ('<section class="ctaf lpcta"><div class="ctai">%s</div><div class="wrap ctaw"><h2 class="sw">%s</h2><div class="ctas rv"><a class="btn white" href="#lpf">%s %s</a>'
          '<a class="btn line lt" href="%s">%s %s</a></div></div></section>') % (pic(L['img'], '100vw', alt=''), words('Iniziamo da <em>qui</em>' if not job else 'Candidatevi <em>ora</em>'),
                                                                         E(L['cta']), ARR, TELH, ico('phone'), TEL)
    hd = ('<header class="hd lphd"><div class="wrap hdw"><a class="logo" href="/" aria-label="Logi83, home">%s<b>LOGI83</b></a>'
          '<a class="btn sm line lptel" href="%s" aria-label="Chiama il %s">%s<span>%s</span></a></div></header>') % (MARK, TELH, TEL, ico('phone'), TEL)
    ft = ('<footer class="lpft"><div class="wrap"><p>LOGI 83 – Servizi Outsourcing S.r.l. · P.IVA 05800990482 · %s</p>'
          '<p><a href="%s" target="_blank" rel="noopener">Privacy Policy</a> · <button type="button" class="ckl" data-cookie-prefs>Preferenze cookie</button> · <a href="/">Il sito Logi83</a></p></div></footer>') % (ADDR, PRIV)
    bar = ('<div class="lpbar" id="lpbar"><a class="btn line" href="%s">%s Chiama</a><a class="btn" href="#lpf">%s</a></div>') % (TELH, ico('phone'), E(L['cta']))
    url = '/campagne/' + k
    html = (head(url, L['h1'], L['sub'], L['img']) + '<body class="lp">\n<a class="skip" href="#lpf">Vai al modulo</a>\n' + hd + '\n<main id="main">\n' + m + '\n</main>\n' + bar + '\n' + ft + '\n' +
            '<script src="/assets/consent.js?v=%s" defer></script>\n<script src="/assets/site.js?v=%s" defer></script>\n</body>\n</html>\n' % (VER['consent'], VER['js']))
    os.makedirs(ROOT + 'campagne', exist_ok=True)
    open(ROOT + 'campagne/%s.html' % k, 'w', encoding='utf-8').write(html)
    PAGES.append((url, 'campagne/%s.html' % k))

def kit():
    """Kit annunci del top, con il dominio di questo sito e i file di questo repository."""
    src = os.path.join(os.path.dirname(__file__), 'campagne-google-ads.top.md')
    if not os.path.exists(src):
        return
    s = open(src, encoding='utf-8').read().replace('https://logi83-prototipo.vercel.app', BASE)
    for a, b in KIT_FIX:
        s = s.replace(a, b)
    open(ROOT + 'campagne-google-ads.md', 'w', encoding='utf-8').write(s)
KIT_FIX = [
    ('Generato da `mk_site.py`.', 'Ripreso dal kit del prototipo top (logi83_1) e rigenerato da `sorgenti/build.py`: campagne, gruppi, varianti `?kw=` e parole chiave sono gli stessi, cambia solo il dominio.'),
    ('Oggi i moduli mostrano tutto il percorso ma non inviano nulla: destinatari e CRM sono in `RES` dentro `assets/forms.js`.',
     'Oggi i moduli delle landing convalidano i dati e mostrano la conferma, ma non inviano nulla: l\'invio al destinatario (email o CRM) va collegato nella parte «moduli» di `assets/site.js`.'),
    ('Creare in Google Ads due azioni di conversione', 'Creare in Google Ads le azioni di conversione'),
]

def main():
    avg_colors()
    for k, p in (('css', 'assets/style.css'), ('js', 'assets/site.js'), ('consent', 'assets/consent.js'), ('motion', 'assets/motion.js')):
        VER[k] = ver(p)
    for f in (p_home, p_azienda, p_servizi, p_deposito, p_consulenza, p_outsourcing, p_software, p_ecommerce, p_lab, p_contatti, p_lavora, p_404):
        f()
    for k in LP:
        p_landing(k)
    kit()
    for u, p in PAGES:
        print(u, '->', p)

if __name__ == '__main__':
    main()
