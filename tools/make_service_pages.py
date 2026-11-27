#!/usr/bin/env python3
"""One page per service for crownvolt.com.au (27 Nov 2026, modelled on ProCircuit's service pages).

Writes services/<slug>.html (served at /services/<slug> by the vercel.json rewrite) and rewrites the footer
"Services" column on the real pages. Edit SERVICES below and re-run:  python3 tools/make_service_pages.py
Copy rules: plain English, no time promises, no invented results/reviews/licence numbers, real photos only."""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://crownvolt.com.au'
PHONE, PHONE_TEL = '0430 064 848', '0430064848'
AREAS = ['Beaudesert', 'Boronia Heights', 'Brisbane', 'Burleigh Heads', 'Carina', 'Carindale', 'Gold Coast', 'Greenbank',
         'Ipswich', 'Maudsland', 'North Maclean', 'Park Ridge', 'Park Ridge South', 'Redland Bay', 'South Maclean',
         'Toowoomba', 'Victoria Point', 'Wynnum']

ICONS = {
    'home': '<path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/>',
    'office': '<rect x="4" y="2" width="16" height="20" rx="1"/><line x1="9" y1="6" x2="9" y2="6.01"/><line x1="15" y1="6" x2="15" y2="6.01"/><line x1="9" y1="10" x2="9" y2="10.01"/><line x1="15" y1="10" x2="15" y2="10.01"/><line x1="9" y1="14" x2="9" y2="14.01"/><line x1="15" y1="14" x2="15" y2="14.01"/>',
    'board': '<rect x="3" y="3" width="18" height="18" rx="1"/><path d="M8 8h8v8H8z"/>',
    'data': '<rect x="2" y="3" width="20" height="8" rx="1"/><line x1="6" y1="7" x2="6.01" y2="7"/><line x1="10" y1="7" x2="10.01" y2="7"/><path d="M12 11v4"/><path d="M6 21v-2a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v2"/>',
    'ev': '<rect x="4" y="3" width="11" height="18" rx="2"/><path d="M15 8h2a2 2 0 0 1 2 2v5a1.5 1.5 0 0 0 3 0V9l-2-2"/><path d="M10 7l-2 4h3l-2 4"/>',
    'light': '<path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/>',
    'water': '<path d="M12 22c4-4 6-7 6-11a6 6 0 0 0-12 0c0 4 2 7 6 11z"/><circle cx="12" cy="11" r="2.4"/>',
}
TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" width="16" height="16"><polyline points="20 6 9 17 4 12"/></svg>'


def icon(name, size=22):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


# hero: a real photo of that kind of work, or None for a plain navy hero (no photo of that work exists yet)
SERVICES = [
    dict(slug='residential-electrical', icon='home', name='Residential Electrical', short='Residential',
         title='Residential Electrician Brisbane &amp; SEQ | CrownVolt Electrical',
         meta="Residential electrician across Brisbane, Logan, the Redlands and the Gold Coast: renovation wiring, power points, LED mirrors and downlights, repairs. Free on-site quotes from Lucas.",
         h1='Residential electrical work, done properly.',
         sub='Renovation wiring, new power points, lighting and repairs for your home, installed cleanly and finished properly.',
         hero='images/bathroom-double-vanity-led-mirrors.jpg',
         why=('Every home job, start to finish.',
              'Whether it is one extra power point or the wiring for a full bathroom or kitchen renovation, Lucas looks at the job first, gives you a fixed price, and leaves the place tidy when he goes.'),
         included=['Bathroom and kitchen renovation wiring', 'New power points, USB outlets and switches',
                   'LED mirrors, downlights and pendant lights', 'Fault-finding and general repairs',
                   'Everything tested before we finish'],
         who='Homeowners, renovators and landlords across South East QLD.',
         photos=[('images/bathroom-timber-vanity-oval-mirror-hires.jpg', 'Bathroom renovation with backlit LED oval mirror'),
                 ('images/kitchen-full-room-wide.jpg', 'Kitchen renovation with pendant lighting'),
                 ('images/bathroom-checkerboard-clawfoot-tub-hires.jpg', 'Bathroom renovation, freestanding tub')],
         faqs=[('Do you do small jobs?', 'Yes. One power point or a light that has stopped working is worth a call.'),
               ('Can you work with my builder or renovator?', 'Yes. Lucas can wire a bathroom or kitchen renovation around the other trades on the job.'),
               ('How much will it cost?', 'It depends on the job. Lucas comes out, sees it, and gives you a fixed price before any work starts.')],
         related=['lighting', 'switchboard-upgrades', 'hot-water-systems']),
    dict(slug='commercial-electrical', icon='office', name='Commercial Electrical & Fit-Outs', short='Commercial & Fit-Outs',
         title='Commercial Electrician &amp; Fit-Outs Brisbane &amp; SEQ | CrownVolt Electrical',
         meta='Commercial electrician for shops, gyms, offices and businesses across Brisbane and South East QLD: fit-outs, lighting, dimmers, equipment repairs and maintenance.',
         h1='Commercial electrical and fit-outs.',
         sub='Fit-outs, repairs and maintenance for businesses, worked around your hours so you can keep trading.',
         hero='images/commercial-gym-mirror-fitout.jpg',
         why=('One call, several problems sorted.',
              "At World's Gym Flagstone, Lucas installed dimmers, repaired the sauna lighting and fixed an LED mirror in the same visit. That is the kind of work he does for businesses: find the problems, fix them properly, and keep disruption low."),
         included=['Shop, office and gym fit-outs', 'Lighting, dimmers and LED installs', 'Equipment and sauna electrical repairs',
                   'Power, circuits and switchboard work', 'Ongoing maintenance when you need it'],
         who='Shops, gyms, offices and small businesses across South East QLD.',
         photos=[('images/commercial-gym-mirror-fitout.jpg', "World's Gym Flagstone, commercial electrical work"),
                 ('images/commercial-sauna-led-lighting.jpg', "World's Gym Flagstone, sauna LED lighting repair"),
                 ('images/shed-highbay-lighting-hires.jpg', 'LED highbay lighting install')],
         faqs=[('Can you work outside our trading hours?', 'Tell Lucas when the business is quietest and he will work around it where he can.'),
               ('Do you do maintenance as well as new work?', 'Yes, repairs and maintenance as well as fit-outs.'),
               ('How do I get a price?', 'Get in touch with what you need. Lucas will look at the site and give you a written quote.')],
         related=['switchboard-upgrades', 'data-cabling', 'lighting']),
    dict(slug='switchboard-upgrades', icon='board', name='Switchboard Upgrades & Safety Switches', short='Switchboards & Safety',
         title='Switchboard Upgrades &amp; Safety Switches Brisbane &amp; SEQ | CrownVolt Electrical',
         meta='Switchboard upgrades, sub-boards and safety switches across Brisbane, Logan, the Redlands and the Gold Coast, done to current standards by a licensed electrician.',
         h1='Switchboard upgrades and safety switches.',
         sub='Modern safety switches, circuit breakers and sub-boards, done to current standards and clearly labelled.',
         hero='images/switchboard-upgrade.jpg',
         why=('Your switchboard protects every circuit.',
              'A safety switch cuts the power in a fraction of a second when current leaks to earth. Older boards with ceramic fuses often have no safety switch on some circuits. A modern board protects your power and lighting, and leaves room for what you add later, like air-con or an EV charger.'),
         signs=['Ceramic fuses, or circuits with no safety switch', 'Power trips often, or the board feels warm',
                'Lights flicker when appliances start', 'Adding an EV charger, air-con or a renovation',
                'Buying, selling or renting out a home'],
         included=['A look at your board and wiring before we quote', 'Safety switches and circuit breakers',
                   'Switchboard and sub-board upgrades', 'Clear labelling on every circuit', 'Everything tested when we finish'],
         panel=("Queensland's safety switch rules",
                'Homes that are sold or rented in Queensland need an approved safety switch on their power point circuits. Lucas can check yours and fit what is needed.'),
         who='Homes and businesses across South East QLD.',
         photos=[('images/switchboard-upgrade.jpg', 'Switchboard and meter box upgrade')],
         faqs=[('Will my power be off?', 'For part of the job. Lucas will tell you roughly how long when he books it in.'),
               ('Do you do commercial switchboards?', 'Yes, as well as homes.'),
               ('How much does a switchboard upgrade cost?', 'It depends on the board and what needs fixing. Lucas will look at it and give you a fixed price first.')],
         related=['ev-chargers', 'residential-electrical', 'commercial-electrical']),
    dict(slug='data-cabling', icon='data', name='Data Cabling & Communications', short='Data & Communications',
         title='Data Cabling, TV &amp; Network Points Brisbane &amp; SEQ | CrownVolt Electrical',
         meta='Data cabling, network and TV points across Brisbane and South East QLD for homes, offices and new fit-outs. Free on-site quotes from CrownVolt Electrical.',
         h1='Data cabling and communications.',
         sub='Network, data and TV points run cleanly through your home or business, so your internet and screens work where you need them.',
         hero=None,
         why=('Wired where you actually need it.',
              'Wi-Fi only goes so far. A data point in the office, the lounge or the shed gives you a steady connection for work, streaming and cameras. Lucas runs the cable through the walls and ceilings so it is out of sight.'),
         included=['Data and network points', 'TV and antenna points', 'Cabling for new fit-outs and renovations',
                   'Cable runs hidden in walls and ceilings', 'Every point tested before we finish'],
         who='Homes, home offices and businesses across South East QLD.',
         photos=[],
         faqs=[('Can you add data points to an existing house?', 'Usually, yes. Lucas will check the walls and roof space and tell you the best way to run it.'),
               ('Can you do it during a renovation?', 'That is the easiest time, before the walls are closed up.'),
               ('How do I get a price?', 'Tell Lucas how many points you need and where. He will give you a fixed price before starting.')],
         related=['commercial-electrical', 'residential-electrical', 'switchboard-upgrades']),
    dict(slug='ev-chargers', icon='ev', name='EV Charger Installation', short='EV Chargers',
         title='EV Charger Installation Brisbane &amp; SEQ | CrownVolt Electrical',
         meta='Home and business EV charger installation across Brisbane, Logan, the Redlands and the Gold Coast, including a check that your switchboard can handle it.',
         h1='EV charger installation.',
         sub='A wall charger at home or work, installed safely, with a check that your switchboard and wiring can handle it.',
         hero=None,
         why=('Charge at home, properly.',
              'A dedicated wall charger is safer and much faster than a standard power point. Before installing one, Lucas checks your switchboard and supply, because an older board may need an upgrade first.'),
         included=['A check of your switchboard and supply', 'Dedicated circuit and protection for the charger',
                   'Wall charger installed where you park', 'Tested and shown to you before we leave'],
         who='EV owners and businesses with staff or customer parking across South East QLD.',
         photos=[],
         faqs=[('Do I need to buy the charger first?', 'Talk to Lucas first. He can tell you what will suit your car and your switchboard.'),
               ('Will my switchboard need upgrading?', 'Sometimes. Lucas checks it before quoting so there are no surprises.'),
               ('How much does it cost?', 'It depends on the charger and how far the cable has to run. Lucas will give you a fixed price after seeing the site.')],
         related=['switchboard-upgrades', 'residential-electrical', 'commercial-electrical']),
    dict(slug='lighting', icon='light', name='Lighting & Downlights', short='Lighting',
         title='Lighting, Downlights &amp; Feature Lighting Brisbane &amp; SEQ | CrownVolt Electrical',
         meta='LED downlights, pendant lights, feature lighting, patio lights and shed highbays across Brisbane and South East QLD. Free on-site quotes from CrownVolt Electrical.',
         h1='Lighting, downlights and feature lighting.',
         sub='LED downlights, pendants, patio lights, shed highbays and custom feature lighting that makes a space stand out.',
         hero='images/garage-hexagon-led-lighting.jpg',
         why=('Light that changes the room.',
              'Good lighting is the cheapest way to change how a space looks and feels. From swapping old downlights for LEDs to a custom hexagon ceiling in a garage, Lucas plans where the light should fall and installs it neatly.'),
         included=['LED downlight upgrades', 'Pendant and feature lighting', 'Patio, alfresco and outdoor lighting',
                   'Shed and garage highbay lighting', 'LED strip and under-bench lighting'],
         who='Homes, sheds, garages and businesses across South East QLD.',
         photos=[('images/garage-hexagon-led-lighting.jpg', 'Custom hexagon LED feature lighting in a garage'),
                 ('images/patio-alfresco-downlights.jpg', 'Patio and alfresco downlights'),
                 ('images/kitchen-led-underbench-strip.jpg', 'Kitchen island LED under-bench strip lighting'),
                 ('images/shed-highbay-lighting-hires.jpg', 'Shed LED highbay lighting')],
         faqs=[('Can you replace my old downlights with LEDs?', 'Yes. It is one of the most common jobs.'),
               ('Do you do custom feature lighting?', 'Yes, like the hexagon garage ceiling in the photos. Tell Lucas what you have in mind.'),
               ('How do I get a price?', 'Send a few details or photos of the space. Lucas will give you a fixed price before starting.')],
         related=['residential-electrical', 'commercial-electrical', 'switchboard-upgrades']),
    dict(slug='hot-water-systems', icon='water', name='Hot Water System Connections', short='Hot Water Systems',
         title='Hot Water System Electrical Connection Brisbane &amp; SEQ | CrownVolt Electrical',
         meta='Electrical connection and dedicated circuits for new hot water systems across Brisbane and South East QLD, coordinated with your plumber.',
         h1='Hot water system connections.',
         sub='Electrical connection and dedicated circuits for new hot water systems, wired to spec and ready for the plumber to finish the job.',
         hero='images/hotwater-system-install.jpg',
         why=('The electrical half of a new hot water system.',
              'A new electric or heat pump hot water system needs the right circuit and isolation switch. Lucas wires it to the manufacturer’s spec and works around your plumber so the swap goes smoothly.'),
         included=['Electrical connection for new hot water systems', 'Dedicated circuits and isolation switches',
                   'Checks on the existing circuit', 'Coordinated with your plumber'],
         who='Homeowners and landlords replacing or adding a hot water system.',
         photos=[('images/hotwater-system-install.jpg', 'Hot water system electrical connection')],
         faqs=[('Do you install the hot water system itself?', 'Lucas does the electrical side. The plumbing is done by a licensed plumber, and he works with yours.'),
               ('Does a heat pump need a different circuit?', 'It can. Lucas checks what the new unit needs before connecting it.'),
               ('How do I get a price?', 'Tell Lucas what system you are putting in. He will give you a fixed price for the electrical work.')],
         related=['switchboard-upgrades', 'residential-electrical', 'lighting']),
]
BY = {s['slug']: s for s in SERVICES}
URL = lambda s: f"/services/{s['slug']}"


def head(title, meta, canonical, ld):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-M3LS2122NC"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-M3LS2122NC');
  </script>
  <meta charset="UTF-8" />
  <link rel="icon" type="image/png" href="/favicon.png" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{html.escape(meta)}" />
  <link rel="canonical" href="{SITE}{canonical}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800;900&family=Open+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/css/styles.css" />
  <!-- Generated by tools/make_service_pages.py. Only verified facts: no licence number, address, hours or reviews. -->
  <script type="application/ld+json">
{json.dumps(ld, indent=2, ensure_ascii=False)}
  </script>
</head>
<body>
'''


def nav():
    return f'''
  <div class="topbar">
    <div class="inner topbar-inner">
      <span class="topbar-left">Licensed Electrician &nbsp;·&nbsp; Servicing South East QLD</span>
      <div class="topbar-right">
        <a href="https://www.instagram.com/crownvolt.electrical/" target="_blank" rel="noopener">Instagram</a>
        <a href="tel:{PHONE_TEL}"><strong>{PHONE}</strong></a>
      </div>
    </div>
  </div>

  <header class="nav">
    <div class="inner nav-inner">
      <a href="/" class="nav-logo">
        <img src="/logo.png" alt="CrownVolt Electrical" style="height:46px;width:auto;" />
      </a>
      <ul class="nav-links">
        <li><a href="/">Home</a></li>
        <li><a href="/about.html">About</a></li>
        <li><a href="/services.html" class="is-active">Services</a></li>
        <li><a href="/contact.html">Contact</a></li>
      </ul>
      <a href="tel:{PHONE_TEL}" class="btn btn-primary nav-cta-btn">Free Quote</a>
      <button class="nav-hamburger" id="hamburger" aria-label="Menu">
        <span></span><span></span><span></span>
      </button>
    </div>
    <nav class="nav-mobile" id="mobileMenu">
      <a href="/">Home</a>
      <a href="/about.html">About</a>
      <a href="/services.html">Services</a>
      <a href="/contact.html">Contact</a>
      <a href="tel:{PHONE_TEL}" class="btn btn-primary">{PHONE}</a>
    </nav>
  </header>
'''


def footer_services_col(prefix='/'):
    items = '\n'.join(f'            <li><a href="{URL(s)}">{s["short"].replace("&", "&amp;")}</a></li>' for s in SERVICES)
    return f'''        <div class="footer-col">
          <h4>Services</h4>
          <ul>
{items}
          </ul>
        </div>'''


def footer():
    areas = '\n'.join(f'          <li>{a}</li>' for a in AREAS)
    return f'''
  <footer class="footer">
    <div class="inner">
      <div class="footer-grid">
        <div class="footer-brand">
          <div class="footer-logo">
            <img src="/logo.png" alt="CrownVolt Electrical" style="height:50px;width:auto;margin-bottom:12px;" />
          </div>
          <p>Licensed electrician servicing South East QLD. Residential, commercial and maintenance electrical work.</p>
        </div>
{footer_services_col()}
        <div class="footer-col">
          <h4>Contact</h4>
          <ul>
            <li><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
            <li><a href="mailto:admin@crownvolt.com.au">admin@crownvolt.com.au</a></li>
            <li><a href="https://www.instagram.com/crownvolt.electrical/" target="_blank" rel="noopener">Instagram</a></li>
            <li><a href="/contact.html">Free Quote</a></li>
          </ul>
        </div>
      </div>
    </div>
    <div class="inner footer-areas" aria-labelledby="footer-areas-title">
      <h4 id="footer-areas-title">Areas we serve</h4>
      <p>Lucas works across Brisbane, Logan, the Redlands, the Gold Coast, Ipswich and out to Toowoomba.</p>
      <ul>
{areas}
      </ul>
    </div>
    <div class="footer-bottom">
      <div class="inner footer-bottom-inner">
        <span>&copy; 2026 CrownVolt Electrical. All rights reserved.</span>
        <span>Website by <a href="https://syntrasoftware.com" style="color:var(--c-secondary);">Syntra Software</a></span>
      </div>
    </div>
  </footer>

  <script src="/js/main.js"></script>
</body>
</html>
'''


def cta(h2='Ready to Get It Wired Right?', p='Book a free on-site quote. Lucas sees the job, then gives you a real fixed-price number.'):
    return f'''
  <section class="cta-banner">
    <div class="inner cta-inner">
      <h2>{h2}</h2>
      <p>{p}</p>
      <div class="cta-buttons">
        <a href="tel:{PHONE_TEL}" class="btn btn-dark">Call {PHONE}</a>
        <a href="/contact.html" class="btn btn-outline">Book a Free Quote</a>
      </div>
    </div>
  </section>
'''


def ticks(items):
    return '\n'.join(f'          <li>{TICK}{html.escape(i)}</li>' for i in items)


def page(s):
    name_esc = s['name'].replace('&', '&amp;')
    biz = {'@id': f'{SITE}/#business'}
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Service', 'name': s['name'], 'serviceType': s['name'], 'description': html.unescape(s['meta']),
         'url': SITE + URL(s), 'provider': {'@type': 'Electrician', '@id': f'{SITE}/#business', 'name': 'CrownVolt Electrical',
                                            'telephone': '+61430064848', 'url': SITE + '/'},
         'areaServed': [{'@type': 'Place', 'name': f'{a} QLD'} for a in AREAS]},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in s['faqs']]},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Services', 'item': SITE + '/services.html'},
            {'@type': 'ListItem', 'position': 3, 'name': s['name'], 'item': SITE + URL(s)}]}]}
    hero_photo = (f'<div class="page-hero-photo" style="background-image:url(\'/{s["hero"]}\');"></div>\n    ' if s['hero'] else '')
    out = head(s['title'], html.unescape(s['meta']), URL(s), ld) + nav()
    out += f'''
  <section class="page-hero">
    {hero_photo}<div class="page-hero-overlay"></div>
    <div class="inner page-hero-content">
      <nav class="crumbs fade-up" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/services.html">Services</a> / <span>{html.escape(s['short'])}</span></nav>
      <span class="section-label fade-up">{name_esc}</span>
      <h1 class="fade-up d1">{html.escape(s['h1'])}</h1>
      <p class="fade-up d2">{html.escape(s['sub'])}</p>
      <div class="svc-hero-cta fade-up d3">
        <a href="tel:{PHONE_TEL}" class="btn btn-primary">Call {PHONE}</a>
        <a href="/contact.html" class="btn btn-outline">Free on-site quote</a>
      </div>
    </div>
  </section>
'''
    first = s['photos'][0] if s['photos'] else None
    if first:
        out += f'''
  <section class="service-detail">
    <div class="inner service-row">
      <div class="service-row-photo fade-up">
        <img src="/{first[0]}" alt="{html.escape(first[1])}" loading="lazy" />
      </div>
      <div class="service-row-text fade-up d1">
        <div class="icon">{icon(s['icon'])}</div>
        <h2>{html.escape(s['why'][0])}</h2>
        <p>{html.escape(s['why'][1])}</p>
      </div>
    </div>
  </section>
'''
    else:
        out += f'''
  <section class="service-detail">
    <div class="inner svc-text">
      <div class="service-row-text fade-up">
        <div class="icon">{icon(s['icon'])}</div>
        <h2>{html.escape(s['why'][0])}</h2>
        <p>{html.escape(s['why'][1])}</p>
      </div>
    </div>
  </section>
'''
    if s.get('signs'):
        cards = '\n'.join(f'        <div class="svc-sign fade-up">{TICK}<span>{html.escape(x)}</span></div>' for x in s['signs'])
        out += f'''
  <section class="svc-block svc-soft">
    <div class="inner">
      <span class="section-label">Signs it's time</span>
      <h2 class="section-title">When to upgrade.</h2>
      <div class="svc-signs">
{cards}
      </div>
    </div>
  </section>
'''
    panel = ''
    if s.get('panel'):
        panel = f'''
      <div class="svc-panel fade-up d1">
        <h3>{html.escape(s['panel'][0])}</h3>
        <p>{html.escape(s['panel'][1])}</p>
      </div>'''
    out += f'''
  <section class="svc-block">
    <div class="inner svc-two">
      <div class="service-row-text fade-up">
        <span class="section-label">What's included</span>
        <h2>{name_esc}</h2>
        <ul>
{ticks(s['included'])}
        </ul>
      </div>
      <div class="svc-side">
        <div class="svc-panel fade-up">
          <h3>Who it's for</h3>
          <p>{html.escape(s['who'])}</p>
        </div>{panel}
      </div>
    </div>
  </section>
'''
    if len(s['photos']) > 1:
        tiles = '\n'.join(f'        <div class="gallery-item"><img src="/{p}" alt="{html.escape(a)}" loading="lazy" /><span class="gallery-item-cap">{html.escape(a)}</span></div>'
                          for p, a in s['photos'][1:])
        out += f'''
  <section class="gallery">
    <div class="inner">
      <div class="gallery-intro">
        <div>
          <span class="section-label fade-up">Lucas's work</span>
          <h2 class="section-title fade-up d1" style="margin-bottom:0;">Recent jobs</h2>
        </div>
      </div>
      <div class="gallery-grid">
{tiles}
      </div>
    </div>
  </section>
'''
    steps = [('Get in touch', f'Call {PHONE} or send a few details. Photos of the job help.'),
             ('Free on-site quote', 'Lucas sees the job and gives you a fixed price before anything starts.'),
             ('The work', 'Done to current standards, tested, and left tidy.')]
    st = '\n'.join(f'        <div class="svc-step fade-up"><b>{i}</b><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p></div>' for i, (t, d) in enumerate(steps, 1))
    out += f'''
  <section class="svc-block svc-soft">
    <div class="inner">
      <span class="section-label">How it works</span>
      <h2 class="section-title">Three simple steps.</h2>
      <div class="svc-steps">
{st}
      </div>
    </div>
  </section>
'''
    fq = '\n'.join(f'        <details class="svc-faq"><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in s['faqs'])
    rel = '\n'.join(f'''        <a class="service-icon-card svc-link" href="{URL(BY[r])}"><div class="icon">{icon(BY[r]['icon'])}</div><h3>{BY[r]['short'].replace('&', '&amp;')}</h3><p>{html.escape(BY[r]['sub'])}</p></a>''' for r in s['related'])
    areas = ', '.join(AREAS[:-1]) + ' and ' + AREAS[-1]
    out += f'''
  <section class="svc-block">
    <div class="inner svc-two">
      <div>
        <span class="section-label">Questions</span>
        <h2 class="section-title">Common questions.</h2>
{fq}
      </div>
      <div class="svc-panel">
        <h3>Where Lucas works</h3>
        <p>{html.escape(s['name'])} across {areas}.</p>
      </div>
    </div>
  </section>

  <section class="services">
    <div class="inner">
      <span class="section-label">Related services</span>
      <h2 class="section-title">Also from CrownVolt.</h2>
      <div class="services-grid svc-related">
{rel}
      </div>
      <p class="svc-all"><a href="/services.html">See every service</a></p>
    </div>
  </section>
'''
    out += cta() + footer()
    return out


def hub_grid():
    cards = '\n'.join(f'''        <a class="service-icon-card svc-link fade-up" href="{URL(s)}"><div class="icon">{icon(s['icon'])}</div><h3>{s['short'].replace('&', '&amp;')}</h3><p>{html.escape(s['sub'])}</p><span class="svc-more">More about {s['short'].replace('&', '&amp;').lower()}</span></a>''' for s in SERVICES)
    return f'''  <!-- SERVICE PAGES (generated by tools/make_service_pages.py) -->
  <section class="services svc-hub">
    <div class="inner">
      <span class="section-label fade-up">Every service</span>
      <h2 class="section-title fade-up d1">Choose a service.</h2>
      <div class="services-grid svc-hubgrid">
{cards}
      </div>
    </div>
  </section>
  <!-- /SERVICE PAGES -->
'''


def main():
    os.makedirs(os.path.join(ROOT, 'services'), exist_ok=True)
    for s in SERVICES:
        open(os.path.join(ROOT, 'services', s['slug'] + '.html'), 'w').write(page(s))
    col = re.compile(r'        <div class="footer-col">\n          <h4>Services</h4>.*?</ul>\n        </div>', re.S)
    for f in ['index.html', 'about.html', 'services.html', 'contact.html']:
        p = os.path.join(ROOT, f); t = open(p).read()
        t2 = col.sub(lambda m: footer_services_col(), t, count=1)
        if f == 'services.html':
            t2 = re.sub(r'  <!-- SERVICE PAGES.*?<!-- /SERVICE PAGES -->\n', '', t2, flags=re.S)
            t2 = t2.replace('  <!-- RESIDENTIAL -->', hub_grid() + '\n  <!-- RESIDENTIAL -->', 1)
            offers = ',\n'.join(f'      {{ "@type": "Offer", "itemOffered": {{ "@type": "Service", "name": "{s["name"]}", "url": "{SITE}{URL(s)}" }} }}' for s in SERVICES)
            t2 = re.sub(r'"makesOffer": \[.*?\n    \]', '"makesOffer": [\n' + offers + '\n    ]', t2, count=1, flags=re.S)
        open(p, 'w').write(t2)
    urls = [('/', '1.0'), ('/services.html', '0.9')] + [(URL(s), '0.8') for s in SERVICES] + [('/contact.html', '0.8'), ('/about.html', '0.7')]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>2026-11-27</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>{p}</priority>\n  </url>\n' for u, p in urls) + '</urlset>\n'
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(sm)
    print('wrote', len(SERVICES), 'service pages')


if __name__ == '__main__':
    main()
