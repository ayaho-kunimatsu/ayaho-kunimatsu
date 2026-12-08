#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""実際の SharePoint でパターン 1 を作るための素材（画像・PDF・Excel）を作る。

    python3 make_kit.py   # sharepoint-kit/ に出力（画像・PDF の描画に Playwright を使用）
"""
import json, os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "_src"))
from data import *  # noqa
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

OUT = os.path.join(ROOT, "sharepoint-kit")
ICONS = open(os.path.join(ROOT, "_src", "icons.svg"), encoding="utf-8").read()
FONT = "'IPAPGothic','Yu Gothic','Hiragino Sans',sans-serif"

def shade(hexc, k):
    h = hexc.lstrip("#"); r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    f = lambda v: max(0, min(255, int(v * k)))
    return f"#{f(r):02x}{f(g):02x}{f(b):02x}"

def bg_html(color, icon, w, h, accent="#c8a96a"):
    """文字なしの背景画像（文字は SharePoint のヒーロー／ニュースが重ねる）。"""
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden}}
.b{{position:relative;width:100%;height:100%;background:
 radial-gradient(circle at 78% 30%, {shade(color,1.55)} 0%, transparent 55%),
 linear-gradient(135deg, {shade(color,1.15)} 0%, {color} 45%, {shade(color,.55)} 100%)}}
.lines{{position:absolute;inset:0;background:repeating-linear-gradient(-35deg, rgba(255,255,255,.035) 0 2px, transparent 2px 46px)}}
.ring{{position:absolute;border-radius:50%;border:2px solid rgba(255,255,255,.10)}}
.ic{{position:absolute;right:{w*0.12}px;top:{h*0.18}px;width:{h*0.42}px;height:{h*0.42}px;fill:none;stroke:rgba(255,255,255,.7);stroke-width:.4;stroke-linecap:round;stroke-linejoin:round}}
.acc{{position:absolute;left:{w*0.06}px;top:{h*0.12}px;width:{w*0.08}px;height:4px;background:{accent}}}
.shade{{position:absolute;inset:0;background:linear-gradient(to top, rgba(0,0,0,.35), transparent 50%)}}
</style></head><body>{ICONS}<div class="b"><div class="lines"></div>
<div class="ring" style="width:{h*0.9}px;height:{h*0.9}px;right:{w*0.02}px;top:{-h*0.06}px"></div>
<div class="ring" style="width:{h*1.3}px;height:{h*1.3}px;right:{-w*0.06}px;top:{-h*0.26}px;border-color:rgba(200,169,106,.18)"></div>
<svg class="ic"><use href="#{icon}"/></svg><div class="acc"></div><div class="shade"></div></div></body></html>'''

def logo_html():
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{{margin:0;width:300px;height:300px}}
.b{{width:300px;height:300px;background:linear-gradient(135deg,#1b3f73,#0b2545);display:grid;place-items:center;color:#fff;font:700 150px/1 {FONT}}}
.b span{{border-bottom:6px solid #c8a96a;padding-bottom:10px}}</style></head><body><div class="b"><span>行</span></div></body></html>'''

def notice_pdf_html(x):
    pts = "".join(f"<li>{p}</li>" for p in x["points"])
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@page{{size:A4;margin:22mm 22mm}} body{{font:10.5pt/1.9 {FONT};color:#111}}
.r{{text-align:right}} h1{{text-align:center;font-size:14pt;margin:18px 0}} .stamp{{display:inline-block;border:1.5px solid #b00;color:#b00;padding:2px 10px;font-weight:700}}
.foot{{position:fixed;bottom:0;left:0;right:0;text-align:center;font-size:8pt;color:#666}}
</style></head><body>
<div class="r"><span class="stamp">{x["lv"]}</span>　{x["no"]}<br>{x["date"]}</div>
<p>各部店長 殿</p><div class="r">{x["dept"]}長</div>
<h1>{x["t"]}</h1>
<p>{x["summary"]}</p><p style="text-align:center">記</p>
<p>１．主な内容</p><ol>{pts}</ol>
<p>２．施行日　{x["eff"]}</p><p>３．対象　{x["target"]}</p><p>４．確認期限　{x["due"]}（ポータルの「確認しました」で記録してください）</p>
<p>５．照会先　{x["dept"]}（内線は行内ポータルの問い合わせ先を参照）</p>
<div class="r">以上</div>
<div class="foot">【情報管理区分：行内限り】これはサンプル（架空）の文書です</div></body></html>'''

def main():
    os.makedirs(OUT, exist_ok=True)
    tmp = tempfile.mkdtemp()
    jobs = []
    def job(kind, name, html, **kw):
        p = os.path.join(tmp, name + ".html"); open(p, "w", encoding="utf-8").write(html)
        jobs.append(dict(kind=kind, src=p, out=os.path.join(OUT, kw.pop("sub"), name + (".jpg" if kind == "png" else ".pdf")), **kw))

    heroes = [("01_頭取メッセージ", "#13315c", "megaphone"), ("02_顧客本位強化月間", "#5a2333", "gavel"),
              ("03_年末年始の営業体制", "#2f4d3a", "cal"), ("04_AML研修", "#0e5a6b", "learn"), ("05_相続事務改定", "#5c4a1f", "doc")]
    for n, c, ic in heroes: job("png", f"hero{n}", bg_html(c, ic, 1920, 1080), w=1920, h=1080, sub="01_画像")
    for nw in NEWS: job("png", f"news{int(nw['id']):02d}_{nw['cat']}", bg_html(nw["color"], nw["icon"], 1600, 900), w=1600, h=900, sub="01_画像")
    job("png", "logo_行内ポータル", logo_html(), w=300, h=300, sub="01_画像")
    for x in NOTICES:
        job("pdf", f"{x['no']}_{x['t']}".replace("/", "／"), notice_pdf_html(x), sub="02_通達")
    for d in ("01_画像", "02_通達", "03_リスト用Excel"): os.makedirs(os.path.join(OUT, d), exist_ok=True)
    mf = os.path.join(tmp, "jobs.json"); json.dump(jobs, open(mf, "w"))
    js = r'''const {chromium}=require('playwright');const J=require(process.argv[2]);
(async()=>{const b=await chromium.launch();for(const j of J){const p=await b.newPage({viewport:{width:j.w||800,height:j.h||600}});
await p.goto('file://'+j.src);if(j.kind==='png')await p.screenshot({path:j.out,type:'jpeg',quality:88});else await p.pdf({path:j.out,format:'A4',printBackground:true});await p.close()}await b.close()})();'''
    jp = os.path.join(tmp, "r.js"); open(jp, "w").write(js)
    subprocess.run(["node", jp, mf], check=True)

    # リスト用 Excel（SharePoint の「新しいリスト」→「Excel から」で読み込む）
    def xl(name, head, rows, widths):
        wb = Workbook(); ws = wb.active; ws.title = "Sheet1"
        ws.append(head); [ws.append(r) for r in rows]
        for c in ws[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="13315C")
        for i, wdt in enumerate(widths): ws.column_dimensions[chr(65 + i)].width = wdt
        from openpyxl.worksheet.table import Table, TableStyleInfo
        t = Table(displayName="T1", ref=f"A1:{chr(64+len(head))}{len(rows)+1}"); t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2")
        ws.add_table(t); wb.save(os.path.join(OUT, "03_リスト用Excel", name + ".xlsx"))
    xl("システム稼働状況", ["システム名", "状態", "備考", "表示順"],
       [(a, b, c, i + 1) for i, (a, b, c) in enumerate(SYSSTATUS)], [26, 12, 40, 8])
    xl("通達一覧", ["件名", "通達番号", "区分", "発信部署", "発信日", "確認期限"],
       [(x["t"], x["no"], x["lv"], x["dept"], x["date"], x["due"]) for x in NOTICES], [48, 16, 8, 22, 12, 12])
    print("ok:", sum(len(f) for _, _, f in os.walk(OUT)), "files")

if __name__ == "__main__":
    main()
