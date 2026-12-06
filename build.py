from pathlib import Path
import os, re, html
from urllib.parse import urlsplit
root=Path(__file__).resolve().parent
out=root/'public'
out.mkdir(exist_ok=True)
origin=os.environ.get('RENDER_EXTERNAL_URL','').rstrip('/')
assert urlsplit(origin).scheme=='https' and urlsplit(origin).netloc, 'Render HTTPS origin is required'
source=(root/'src/index.html').read_text(encoding='utf-8')
assert 'view-en' in source and 'view-ar' in source
source=re.sub(r'<meta\s+name=["\']robots["\'][^>]*>', '', source, flags=re.I)
source=source.replace('</head>', '<meta name="robots" content="index, follow"><link rel="canonical" href="'+html.escape(origin)+'/">\n</head>')
(out/'index.html').write_text(source,encoding='utf-8')
(out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+origin+'/sitemap.xml\n',encoding='utf-8')
(out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>'+html.escape(origin)+'/</loc></url></urlset>\n',encoding='utf-8')
(out/'404.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Page not found | CAPELIX PHARMA</title><h1>Page not found / الصفحة غير موجودة</h1><a href="/">CAPELIX PHARMA</a></html>',encoding='utf-8')
print('Built bilingual public review edition for',origin)
