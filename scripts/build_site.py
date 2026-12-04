#!/usr/bin/env python3
"""Render the bilingual Memphis homepage from profile.json."""
import html
import json
from pathlib import Path
from string import Template
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
HOME = '<span class="folder-icon" aria-hidden="true"><img src="assets/images/home-folder-yellow.svg?v=20261030-memphis" alt="" width="32" height="32"></span>'


def e(value):
    return html.escape(str(value), quote=True)


def ext(url, name, css=''):
    return f'<a class="{css}" href="{e(url)}" target="_blank" rel="noopener noreferrer">{name}</a>'


def render_publications(items, lang):
    zh = lang == 'zh'
    roles = {
        'first': '第一作者' if zh else 'First author',
        'co_first': '共同第一作者' if zh else 'Co-first author',
    }

    def paper(item):
        doi = item.get('doi')
        title = e(item['title'])
        in_press = item.get('status') == 'in_press'
        badge = roles.get(item['author_role'])
        links = [f'<span class="first-author">{badge}</span>'] if badge else []
        if doi:
            url = 'https://doi.org/' + doi
            title = ext(url, title, 'paper-title')
            links.append(ext(url, 'DOI', 'resource'))
        elif not in_press:
            url = 'https://pubmed.ncbi.nlm.nih.gov/?term=' + quote(item['title'])
            links.append(ext(url, 'PubMed 检索' if zh else 'Find on PubMed', 'resource'))

        before, name, after = item['authors'].partition('Wang, J.')
        authors = f'{e(before)}<strong>{e(name)}</strong>{e(after)}'
        citation = '<cite>' + e(item['journal']) + '</cite>'
        if in_press:
            citation += ' (in the press).'
        else:
            citation += f' <b>{e(item["volume"])},</b> {e(item["pages"])} ({e(item["year"])}).'
        quartile = item['cas_quartile']
        top = 'TOP' if item.get('cas_top') else ''
        historical = item.get('cas_historical')
        if zh:
            cas = f'中科院{quartile}区{top}'
            if historical:
                cas += '（历史分区）'
            metrics = f'[{cas}，IF {item["impact_factor"]:.1f}]'
        else:
            top_suffix = ' TOP' if top else ''
            cas = f'CAS Q{quartile}{top_suffix}'
            if historical:
                cas += ' (historical)'
            metrics = f'[{cas}, IF {item["impact_factor"]:.1f}]'
        return f'''<article class="paper" data-publication><span class="paper-year" aria-hidden="true">{e(item.get('year', '–'))}</span><div class="paper-body">
      <p class="authors" lang="en">{authors}</p>
      <h3 lang="en">{title}.</h3>
      <p class="venue"><span lang="en">{citation}</span> {metrics}</p>
      <div class="paper-links">{''.join(links)}</div></div></article>'''

    first = [item for item in items if item['author_role'] in roles]
    other = [item for item in items if item['author_role'] == 'collaborator']
    heading = '学术论文' if zh else 'Publications'
    metrics_note = (
        '影响因子采用 2026 年 JCR 发布的 2025 年数据。中科院分区默认采用 2025 年升级版大类。' if zh
        else 'Impact factors use 2025 data from the 2026 JCR. CAS zones use the 2025 broad subject categories unless marked historical.'
    )
    summary = f'合作作者论文 · {len(other)} 篇' if zh else f'Co-authored publications · {len(other)}'
    return (
        f'<section class="block publications" id="publications" aria-labelledby="publications-title">'
        f'<div class="section-heading"><h2 id="publications-title">{heading}</h2></div>'
        f'<p class="secondary">{metrics_note}</p>'
        + ''.join(paper(item) for item in first)
        + f'<details class="more-papers"><summary>{summary}<span aria-hidden="true">+</span></summary>'
        + ''.join(paper(item) for item in other)
        + '</details></section>'
    )


def render(data, lang):
    style = 'memphis'
    zh = lang == 'zh'
    def t(value):
        return e(value[lang] if isinstance(value, dict) else value)
    def label(chinese, english):
        return chinese if zh else english
    name = t(data['name'])
    nav = ''.join(f'<a href="#{key}">{label(cn,en)}</a>' for key,cn,en in [
        ('about','概况','About'), ('experience','经历','Experience'),
        ('publications','论文','Papers'), ('projects','项目','Projects'), ('contact','联系','Contact')
    ])
    counterpart = 'index.html' if zh else 'zh.html'
    mail = e(data['email'])
    # The decorative motif represents two research areas, not quantitative data.
    motif = '''<div class="memphis-art" aria-hidden="true"><span class="art-circle"></span><span class="art-dots"></span><svg class="art-wave" viewBox="0 0 180 34"><path d="M3 18 20 4 37 28 54 4 71 28 88 4 105 28 122 4 139 28 156 4 177 20" fill="none" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/></svg><span class="art-pill"></span></div>'''
    profile = f'''<aside class="identity-column"><div class="identity">
      <img class="profile-avatar" src="assets/images/jing-wang.jpg?v=20261031-avatar" alt="{label('王靖的照片', 'Portrait of Jing Wang')}" width="160" height="160" fetchpriority="high">
      <h1>{name}</h1><p class="other-name">{t(data['alternate_name'])}</p>
      <div class="identity-rule"></div><p class="identity-field">{t(data['field'])}</p>
      <p class="identity-institution">{t(data['affiliation'])}</p>
      <div class="identity-links"><a href="mailto:{mail}">{mail}</a>{ext('https://github.com/'+data['github'],'GitHub','github-link')}</div>
      <button class="print-button" type="button" data-print>{label('打印 / 保存 PDF','Print / Save PDF')}</button>
      {motif if style=='memphis' else ''}
    </div><div class="side-note"><h2>{label('研究方向','Research interests')}</h2><p>{t(data['interests'][0]['label'])}</p><p>{t(data['interests'][1]['label'])}</p><a href="#contact">{label('学术交流与合作','Research collaborations')}</a></div></aside>'''
    interests = ''.join(f'''<article class="research-area"><h3>{t(item['label'])}</h3><p>{t(item['text'])}</p></article>''' for item in data['interests'])
    about = f'''<section class="block about" id="about" aria-labelledby="about-title"><div class="section-heading"><h2 id="about-title">{label('研究概况','Research profile')}</h2><span class="small-mark" aria-hidden="true"></span></div>
      <p class="intro">{t(data['intro'])}</p><p class="summary">{t(data['summary'])}</p><div class="research-grid">{interests}</div></section>'''
    def career(item, kind):
        return f'''<li class="career-row"><span class="career-date">{e(item['date'])}</span><div class="career-description"><h3>{t(item['institution'])}</h3><p>{t(item['degree'])}</p><p class="secondary">{t(item['department'])}</p></div><span class="career-type">{kind}</span></li>'''
    experience = f'''<section class="block experience" id="experience" aria-labelledby="experience-title"><div class="section-heading"><h2 id="experience-title">{label('科研与教育经历','Experience & education')}</h2></div><ol class="career-list">'''
    experience += ''.join(career(item,label('科研','Research')) for item in data['experience'])
    experience += ''.join(career(item,label('教育','Education')) for item in data['education'])
    experience += '</ol></section>'
    publications = render_publications(data['publications'], lang)
    projects = f'''<section class="block projects" id="projects" aria-labelledby="projects-title"><div class="section-heading"><h2 id="projects-title">{label('科研项目','Research projects')}</h2></div><div class="project-list">'''
    for item in data['projects']:
        projects += f'''<article class="project"><div class="project-top"><span class="project-role">{t(item['role'])}</span><span class="date">{e(item['date'])}</span></div><h3>{t(item['title'])}</h3><p>{t(item['funder'])} · {t(item['amount'])}</p></article>'''
    projects += '</div></section>'
    patents = f'<section class="block patents" id="patents" aria-labelledby="patents-title"><div class="section-heading"><h2 id="patents-title">{label("发明专利","Patents")}</h2></div><ol class="patent-list">'
    for item in data['patents']:
        patents += f'<li><h3>{t(item["title"])}</h3><p>{t(item["inventors"])}</p><p class="secondary">{e(item["number"])} · {e(item["date"])}</p></li>'
    patents += '</ol></section>'
    contact = f'''<section class="block contact" id="contact" aria-labelledby="contact-title"><div class="section-heading"><h2 id="contact-title">{label('保持联系','Get in touch')}</h2></div><p>{label('欢迎与我联系。','Feel free to contact me.')}</p><a class="contact-link" href="mailto:{mail}">{mail}</a></section>'''
    content = about + experience + publications + projects + patents + contact
    canonical = data['url'] + ('/zh.html' if zh else '/')
    page_title = label('王靖 | 生物信息学与抗菌材料', 'Jing Wang | Bioinformatics & Antimicrobial Materials')
    person = {
        '@context': 'https://schema.org', '@type': 'Person',
        'name': 'Jing Wang', 'alternateName': '王靖', 'url': data['url'],
        'image': data['url'] + '/assets/images/jing-wang.jpg',
        'email': 'mailto:' + data['email'],
        'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'Inner Mongolia University'},
                     {'@type': 'CollegeOrUniversity', 'name': 'Heilongjiang University of Science and Technology'}],
        'knowsAbout': ['Bioinformatics', 'Multi-omics', 'Antimicrobial materials'],
        'sameAs': ['https://github.com/' + data['github']],
    }
    return Template((ROOT / 'src/page.html').read_text()).substitute(
        page_lang='zh-CN' if zh else 'en', page_title=e(page_title),
        description=t(data['intro']), canonical=e(canonical),
        structured_data=json.dumps(person, ensure_ascii=False).replace('</', '<\\/'),
        skip=label('跳至正文', 'Skip to content'),
        home_label=label('返回首页', 'Home'),
        home_icon=HOME, name=name, nav_links=nav,
        menu=label('主页导航', 'Main navigation'),
        switch_file=counterpart, switch_lang='en' if zh else 'zh-CN',
        switch_description=label('Switch to English', '切换为中文'),
        switch_label=label('EN', '中文'), identity=profile, content=content,
        year=e(data['updated'][:4]), back_top=label('返回顶部', 'Back to top'),
        template_credit=label('基于', 'Based on'),
    )


def main():
    profile = json.loads((ROOT / 'data/profile.json').read_text())
    for language, filename in [('en', 'index.html'), ('en', 'en.html'), ('zh', 'zh.html')]:
        (ROOT / filename).write_text(render(profile, language))
    base = profile['url']
    (ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n')
    (ROOT / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'<url><loc>{base}/{page}</loc><lastmod>{profile["updated"]}</lastmod></url>\n' for page in ['', 'zh.html'])
        + '</urlset>\n'
    )
    print(
        'Built English index.html, en.html alias and Chinese zh.html: '
        f'{len(profile["publications"])} publications, {len(profile["projects"])} projects, '
        f'{len(profile["patents"])} patents.'
    )


if __name__ == '__main__':
    main()
