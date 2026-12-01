"""Build the static portfolio with Python 3; no packages required."""
from html import escape
import json
from pathlib import Path

root = Path(__file__).resolve().parent
projects = json.loads((root / 'projects.json').read_text())
linkedin = 'https://www.linkedin.com/in/matthew-lauu/'
resume = 'matthew-lau-resume.pdf'


def page(title, description, content, prefix='', active=''):
    nav = [
        ('Projects', prefix + 'index.html#projects', 'projects'),
        ('About', prefix + 'about.html', 'about'),
    ]
    links = ''.join(
        f'<a target="_blank" rel="noopener noreferrer" href="{url}"{" aria-current=\"page\"" if active == key else ""}>{label}</a>'
        for label, url, key in nav
    )
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{escape(description)}">
<meta name="theme-color" content="#173d32">
<title>{escape(title)}</title>
<link rel="stylesheet" href="{prefix}style.css">
</head>
<body>
<a target="_blank" rel="noopener noreferrer" class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar">
<a target="_blank" rel="noopener noreferrer" class="wordmark" href="{prefix}index.html">Matthew Lau</a>
<nav aria-label="Main navigation">{links}</nav>
</div></header>
<main id="main">{content}</main>
<footer class="foot"><div class="wrap bar"><span>Matthew Lau</span>
<a target="_blank" rel="noopener noreferrer" href="{linkedin}">LinkedIn ↗</a></div></footer>
</body>
</html>'''


def write(path, html):
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html + '\n', encoding='utf-8')


def asset_url(url, prefix):
    return escape(prefix + url if not url.startswith('https://') else url)


def card(p):
    slug, title = escape(p['slug']), escape(p['title'])
    return f'''<article class="card"><a target="_blank" rel="noopener noreferrer" href="{slug}.html">
<img src="{escape(p['cover'])}" alt="" loading="lazy">
<div class="card-text"><p class="meta">{escape(p['category'])}</p>
<h3>{title} <span aria-hidden="true">↗</span></h3>
<p>{escape(p['summary'])}</p></div></a></article>'''


def gallery_item(item):
    title = escape(item['title'])
    if 'video' in item:
        video = asset_url(item['video'], '')
        poster = asset_url(item['poster'], '')
        media = f'<video controls playsinline preload="none" poster="{poster}" src="{video}" aria-label="{title}"></video><a target="_blank" rel="noopener noreferrer" href="{video}">Open demo video ↗</a>'
    else:
        url = asset_url(item['src'], '')
        media = f'<a target="_blank" rel="noopener noreferrer" href="{url}"><img src="{url}" alt="{escape(item["alt"])}" loading="lazy"></a>'
    return f'<figure>{media}<figcaption><strong>{title}</strong> {escape(item.get("caption", ""))}</figcaption></figure>'


def section(detail):
    label = escape(detail['label'])
    if link := detail.get('link'):
        content = f'<a target="_blank" rel="noopener noreferrer" href="{asset_url(link["url"], "")}">{escape(link["text"])} ↗</a>'
    else:
        content = escape(detail['text'])
    return f'<section><h2>{label}</h2><p>{content}</p></section>'


intro = ('I’m a mechanical engineering student at Purdue University interested in robotics, prosthetics, '
         'and product development. I enjoy figuring out why something falls short and testing ways to improve it, '
         'with the goal of building products that make everyday tasks easier and give people more independence.')
home = f'''<section class="hero"><div class="wrap">
<p class="meta">Purdue University · B.S. expected 2028</p>
<h1>Matthew Lau</h1><p class="role">Mechanical Engineering</p>
<p class="lede">{intro}</p>
<div class="actions"><a target="_blank" rel="noopener noreferrer" class="button primary" href="#projects">View projects ↓</a>
<a target="_blank" rel="noopener noreferrer" class="button" href="{resume}">Résumé PDF ↗</a><a target="_blank" rel="noopener noreferrer" class="button" href="{linkedin}">LinkedIn ↗</a></div>
</div></section>
<section id="projects" class="wrap block"><h2>Selected projects</h2>
<div class="cards">{''.join(map(card, projects))}</div></section>'''
write('index.html', page('Matthew Lau | Mechanical Engineering Portfolio', intro, home))

about = '''<div class="wrap block"><div class="prose"><h1>About me</h1>
<p class="lede">I’m a mechanical engineering undergraduate at Purdue University and a proud San Franciscan. Outside of school, I love spending time with friends, whether we’re playing soccer, watching the Warriors, or exploring a new hiking trail. I enjoy digging into NBA history and stats, following the NFL, and playing fantasy football with friends.</p>
<p>I also enjoy walking around San Francisco and noticing what gives each neighborhood its character. I’m curious about how American cities have grown, how their public transit works, and what makes them easy to explore on foot. Trying cuisines from around the world is another way I like to discover new places and learn about different cultures.</p>
<h2>Work experience</h2>
<dl class="experience">
<dt>Mechanical Engineer Co-op @ GE Appliances</dt><dd>Incoming spring co-op in Louisville, Kentucky, focused on appliance product development and improvement.</dd>
<dt>Seasonal Scooper @ Salt &amp; Straw</dt><dd>May–Aug 2026 · Coordinated with team members to serve guests and keep service moving on high-volume days.</dd>
<dt>Summer Event Staff @ Jeff Duerson Staffing, LLC</dt><dd>Jun–Aug 2025 · Supported catering and guest service at events in San Francisco.</dd>
<dt>Soccer Referee @ San Francisco Youth Soccer</dt><dd>Aug 2019–Oct 2023 · Officiated youth matches and led clinics on rules, safety, and sportsmanship.</dd>
</dl></div></div>'''
write('about.html', page('About | Matthew Lau', 'About Matthew Lau and his work experience.', about, active='about'))

for index, p in enumerate(projects):
    title = escape(p['title'])
    next_project = projects[(index + 1) % len(projects)]
    content = f'''<div class="wrap block">
<a target="_blank" rel="noopener noreferrer" class="back" href="index.html#projects">← All projects</a>
<div class="project-hero"><div>
<p class="meta">{escape(p['category'])}</p><h1>{title}</h1>
<p class="lede">{escape(p['intro'])}</p></div>
<a target="_blank" rel="noopener noreferrer" href="{escape(p['cover'])}"><img src="{escape(p['cover'])}" alt="{title} project cover"></a></div>
<div class="case-grid"><div class="prose">{''.join(map(section, p['details']))}</div>
<section class="gallery"><h2>Project media</h2>{''.join(map(gallery_item, p['gallery']))}</section>
</div>
<nav class="next" aria-label="Project navigation"><a target="_blank" rel="noopener noreferrer" href="index.html#projects">All projects</a>
<a target="_blank" rel="noopener noreferrer" href="{escape(next_project['slug'])}.html">Next: {escape(next_project['title'])} →</a></nav>
</div>'''
    write(f"{p['slug']}.html", page(p['title'] + ' | Matthew Lau', p['summary'], content, ''))
