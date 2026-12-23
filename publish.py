"""各アプリのHTMLを集めて、GitHub Pagesに送る(平日の夕方にlaunchdから実行)"""
import os, re, shutil, subprocess, datetime
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
H = os.path.expanduser('~')
SRC = [('report', '株レポート', f'{H}/stock_scan/web/index.html'), ('news', '株ニュース', f'{H}/stock_news/web/news/index.html'),
       ('flash', '株ニュース速報', f'{H}/stock_news/web/index.html'), ('sim', '運用シミュレーション', f'{H}/stock_sim/web/index.html')]
NOINDEX = '<meta name="robots" content="noindex,nofollow">'
for d, t, src in SRC:
    if not os.path.exists(src): continue
    s = open(src, encoding='utf-8').read()
    if 'noindex' not in s: s = s.replace('<head>', '<head>' + NOINDEX, 1)
    if '<meta name="apple-mobile-web-app-title"' not in s: s = s.replace('<head>', f'<head><meta name="apple-mobile-web-app-title" content="{t}"><meta name="apple-mobile-web-app-capable" content="yes">', 1)
    os.makedirs(d, exist_ok=True); open(f'{d}/index.html', 'w', encoding='utf-8').write(s)
now = datetime.datetime.now().strftime('%Y/%m/%d %H:%M')
links = ''.join(f'<a href="{d}/">{t}</a>' for d, t, _ in SRC)
open('index.html', 'w', encoding='utf-8').write(f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{NOINDEX}
<meta name="apple-mobile-web-app-title" content="株"><meta name="apple-mobile-web-app-capable" content="yes"><title>株アプリ</title>
<style>body{{font-family:-apple-system,"Hiragino Sans",sans-serif;max-width:480px;margin:40px auto;padding:0 16px}}a{{display:block;padding:18px;margin:12px 0;border:1px solid #8884;border-radius:12px;font-size:20px;text-decoration:none;color:inherit;background:#8881}}small{{opacity:.6}}</style></head>
<body><h1>株アプリ</h1>{links}<small>更新 {now}</small></body></html>''')
subprocess.run(['git', 'add', '-A'], check=True)
if subprocess.run(['git', 'diff', '--cached', '--quiet']).returncode:
    subprocess.run(['git', 'commit', '-qm', f'update {now}'], check=True)
    subprocess.run(['git', 'push', '-q', 'origin', 'main'], check=True)
print('PUB', now)
