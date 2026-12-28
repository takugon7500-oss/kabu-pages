"""各アプリのHTMLを集めて、GitHub Pagesに送る(平日の夕方にlaunchdから実行)"""
import os, re, shutil, subprocess, datetime
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
H = os.path.expanduser('~')
SRC = [('holdings', '保有銘柄', f'{H}/my_stocks/report.html'), ('report', '株レポート', f'{H}/stock_scan/web/index.html'), ('news', '株ニュース', f'{H}/stock_news/web/news/index.html'),
       ('flash', '株ニュース速報', f'{H}/stock_news/web/index.html'), ('sim', '運用シミュレーション', f'{H}/stock_sim/web/index.html')]
NOINDEX = '<meta name="robots" content="noindex,nofollow">'
for d, t, src in SRC:
    if not os.path.exists(src): continue
    s = open(src, encoding='utf-8').read()
    if 'noindex' not in s: s = s.replace('<head>', '<head>' + NOINDEX, 1)
    if '<meta name="apple-mobile-web-app-title"' not in s: s = s.replace('<head>', f'<head><meta name="apple-mobile-web-app-title" content="{t}"><meta name="apple-mobile-web-app-capable" content="yes">', 1)
    os.makedirs(d, exist_ok=True); open(f'{d}/index.html', 'w', encoding='utf-8').write(s)
now = datetime.datetime.now().strftime('%Y/%m/%d %H:%M')
META = {'holdings': ('💼', '保有銘柄', '保有株の大引け株価・損益・テクニカル・同業比較', '#f59f00,#e8590c'),
        'report': ('📊', '株レポート', 'ファンダ・テクニカル注目銘柄とおすすめ3銘柄', '#ff6b6b,#ee5a9a'),
        'news': ('📰', '株ニュース', '銘柄別ニュースと比較チャート', '#4dabf7,#5c7cfa'),
        'flash': ('⚡', 'ニュース速報', '平日5回更新の最新ヘッドライン', '#ffa94d,#ff8a3d'),
        'sim': ('💹', '運用シミュレーション', '仮想100万円の運用成績', '#38d9a9,#12b886')}
cards = ''
for d, t, _ in SRC:
    ic, ti, ds, g = META[d]; g1, g2 = g.split(',')
    cards += f'<a class="c" href="{d}/" style="--g1:{g1};--g2:{g2}"><span class="i">{ic}</span><span class="t"><b>{ti}</b><em>{ds}</em></span><span class="ar">&#8250;</span></a>'
CSS = """*{box-sizing:border-box}body{margin:0;min-height:100vh;font-family:-apple-system,"Hiragino Sans",sans-serif;color:#fff;background:radial-gradient(1200px 600px at 10% -10%,#2b3a8a55,transparent),radial-gradient(900px 500px at 100% 0,#7b2ff755,transparent),#0b0f1e;-webkit-font-smoothing:antialiased}
.w{max-width:520px;margin:0 auto;padding:max(48px,env(safe-area-inset-top)) 18px 40px}
h1{margin:0;font-size:34px;letter-spacing:.04em;font-weight:800;background:linear-gradient(90deg,#fff,#a5b4fc);-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{margin:6px 0 28px;font-size:13px;color:#9aa4c7;letter-spacing:.12em}
.c{display:flex;align-items:center;gap:14px;padding:16px;margin:14px 0;border-radius:20px;text-decoration:none;color:#fff;background:linear-gradient(135deg,#ffffff14,#ffffff06);border:1px solid #ffffff1f;box-shadow:0 8px 24px #0006;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);transition:transform .15s}
.c:active{transform:scale(.97)}
.i{flex:none;width:54px;height:54px;border-radius:15px;display:grid;place-items:center;font-size:27px;background:linear-gradient(135deg,var(--g1),var(--g2));box-shadow:0 6px 16px #0005}
.t{flex:1;min-width:0}.t b{display:block;font-size:18px}.t em{display:block;margin-top:3px;font-style:normal;font-size:12px;color:#9aa4c7}
.ar{font-size:28px;color:#6b76a0}
.f{margin-top:26px;text-align:center;font-size:12px;color:#6b76a0}"""
open('index.html', 'w', encoding='utf-8').write(f"""<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">{NOINDEX}
<meta name="apple-mobile-web-app-title" content="株"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="theme-color" content="#0b0f1e"><title>株アプリ</title>
<style>{CSS}</style></head>
<body><div class="w"><h1>株アプリ</h1><div class="sub">STOCK DASHBOARD</div>{cards}<div class="f">最終更新 {now}</div></div></body></html>""")
subprocess.run(['git', 'add', '-A'], check=True)
if subprocess.run(['git', 'diff', '--cached', '--quiet']).returncode:
    subprocess.run(['git', 'commit', '-qm', f'update {now}'], check=True)
    subprocess.run(['git', 'push', '-q', 'origin', 'main'], check=True)
print('PUB', now)
