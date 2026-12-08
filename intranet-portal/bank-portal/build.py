#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""行内ポータル（SharePoint 標準機能で実現できる見た目）のモックを生成する。

    python3 build.py

_src/ のデータ・CSS・アイコンから、ホーム 5 パターン（p1〜p5.html）と
クリック先のページ一式（pages/）を作る。表示内容はすべて架空のサンプル。
"""
import html, json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "_src"))
from data import *  # noqa

H = html.escape
ICONS = open(os.path.join(ROOT, "_src", "icons.svg"), encoding="utf-8").read()

THEMES = {
    1: dict(tp="#13315c", td="#0b2545", tl="#dfe7f1", tlr="#f3f6fa"),
    2: dict(tp="#1e3a5f", td="#10243d", tl="#dde5ef", tlr="#f4f7fa"),
    3: dict(tp="#0e4f5c", td="#08333c", tl="#dbe9ec", tlr="#f2f7f8"),
    4: dict(tp="#2b4a3c", td="#1a3127", tl="#dfe8e3", tlr="#f3f7f5"),
    5: dict(tp="#4a2433", td="#2f1520", tl="#ece1e5", tlr="#f8f4f6"),
}
PATTERN_NAMES = {1: "ホーム サイト標準型", 2: "通達・業務起点型", 3: "検索・タスク起点型",
                 4: "営業店ネットワーク型", 5: "規程・ナレッジ重視型"}

DEPT_LIST = list(DEPTS.keys())
def dept_href(name, P): return f"{P}dept-{DEPT_LIST.index(name)+1:02d}.html" if name in DEPTS else f"{P}dept-01.html"
def sys_href(name, P):
    for i, s in enumerate(SYSTEMS):
        if s[1] == name: return f"{P}sys-{i+1}.html"
    return f"{P}sys-1.html"
def ycode(c): return "y-" + re.sub(r"[^0-9]", "", c) + {"相": "so", "預": "yo", "為": "ka", "融": "yu", "共": "ky", "人": "ji", "総": "sm", "シ": "it"}[c[0]]

def I(name, cls="f"): return f'<svg class="{cls}"><use href="#{name}"/></svg>'

# ------------------------------------------------------------------ ページ枠
def theme_style(n):
    t = THEMES[n]
    return f":root{{--tp:{t['tp']};--td:{t['td']};--tl:{t['tl']};--tlr:{t['tlr']}}}"

THEME_JS = "<script>(function(){var T=%s;var n=+localStorage.getItem('bp-pattern')||1;var t=T[n]||T[1];var r=document.documentElement.style;r.setProperty('--tp',t.tp);r.setProperty('--td',t.td);r.setProperty('--tl',t.tl);r.setProperty('--tlr',t.tlr);})();</script>" % json.dumps(THEMES)

def hubnav(P, home_href, active):
    def on(k): return " on" if active == k else ""
    jimu_links = "".join(f'<a href="{P}jimu-{k}.html">{H(v["t"])}</a>' for k, v in list(JIMU.items())[:4])
    dl = DEPT_LIST
    def dlinks(names): return "".join(f'<a href="{dept_href(n, P)}">{H(n)}</a>' for n in names)
    return f'''<nav class="hubnav" data-wp="ハブ ナビゲーション（メガ メニュー）">
  <span class="hn">{PORTAL}</span>
  <div class="it{on('home')}"><a id="homeLink" href="{home_href}">ホーム</a></div>
  <div class="it{on('kitei')}"><a href="{P}kitei.html">規程・事務手続{I('chev','f chev')}</a>
    <div class="mega">
      <div><h4>規程・要領</h4><a href="{P}kitei.html">規程集（すべて）</a><a href="{P}doc-k01.html">就業規則</a><a href="{P}doc-k02.html">職務権限規程</a><a href="{P}doc-k04.html">情報セキュリティ規程</a></div>
      <div><h4>事務手続</h4>{jimu_links}<a href="{P}jimu.html">事務手続の一覧</a></div>
      <div><h4>通達・様式</h4><a href="{P}tsutatsu.html">通達一覧</a><a href="{P}yoshiki.html">様式・帳票</a></div>
      <div><h4>ヘルプ</h4><a href="{P}faq.html">よくある質問</a><a href="{P}system-status.html">システム稼働状況</a></div>
    </div>
  </div>
  <div class="it{on('dept')}"><a href="{dept_href('事務統括部', P)}">本部各部{I('chev','f chev')}</a>
    <div class="mega">
      <div><h4>管理部門</h4>{dlinks(dl[0:4])}</div>
      <div><h4>営業・審査</h4>{dlinks(dl[4:6])}</div>
      <div><h4>事務・統制</h4>{dlinks(dl[6:9])}</div>
      <div><h4>システム</h4>{dlinks(dl[9:])}</div>
    </div>
  </div>
  <div class="it{on('branch')}"><a href="{P}branches.html">営業店</a></div>
  <div class="it{on('comp')}"><a href="{P}compliance.html">コンプライアンス</a></div>
  <div class="it{on('train')}"><a href="{P}training.html">研修・資格</a></div>
  <div class="it{on('ben')}"><a href="{P}benefits.html">福利厚生</a></div>
  <div class="it{on('people')}"><a href="{P}people.html">行員を探す</a></div>
</nav>'''

def portal_header():
    return f'''<header class="sitehead" data-wp="サイト ヘッダー（標準）＋秘密度ラベル">
  <div class="logo" style="background:var(--tp);font-family:'Yu Mincho','Hiragino Mincho ProN',serif">{BANK[0]}</div>
  <div><h1>{PORTAL}</h1><div class="meta"><span class="label">行内限り</span><span>{BANK}</span></div></div>
  <div class="right"><a class="cmd" href="#">{I('star')}フォロー中</a><a class="cmd" href="#">{I('share')}共有</a></div>
</header>'''

def page(title, body, *, P, home_href, active="", pattern=None, header=None, sitenav=""):
    css_href = ("" if P else "../") + "assets/portal.css"
    if P: css_href = "assets/portal.css"
    head_theme = f"<style>{theme_style(pattern)}</style><script>localStorage.setItem('bp-pattern','{pattern}')</script>" if pattern else THEME_JS
    search_action = f"{P}search.html"
    home_fix = "" if pattern else "<script>(function(){var n=+localStorage.getItem('bp-pattern')||1;var a=document.getElementById('homeLink');if(a)a.href='../p'+n+'.html';document.querySelectorAll('[data-home]').forEach(function(e){e.href='../p'+n+'.html'});})();</script>"
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H(title)}</title>
<link rel="stylesheet" href="{css_href}">
{head_theme}
</head>
<body>
{ICONS}
<div class="mocknote">モック（SharePoint 標準機能で作れる見た目）・表示内容はすべて架空のサンプルです。右下のボタンで各ブロックの Web パーツ名を表示できます。</div>
<div class="suite">
  <div class="waffle"><i><b></b><b></b><b></b><b></b><b></b><b></b><b></b><b></b><b></b></i></div>
  <span class="app">SharePoint</span>
  <form class="srch" action="{search_action}">{I('search')}<input name="q" placeholder="{PORTAL} を検索" style="border:0;outline:none;background:none;flex:1;font:inherit"></form>
  <span class="ic">{I('gear')}</span><span class="ic">{I('help')}</span><span class="avatar">山田</span>
</div>
{hubnav(P, home_href, active)}
{header if header is not None else portal_header()}
{sitenav}
{body}
<footer data-wp="サイト フッター">
  <span class="fl"><i style="background:var(--tp)">{BANK[0]}</i>{BANK} {PORTAL}</span>
  <a href="{P}faq.html">よくある質問</a><a href="{P}system-status.html">システム稼働状況</a><a href="{P}dept-{DEPT_LIST.index('経営企画部')+1:02d}.html">掲載依頼（経営企画部）</a>
</footer>
<button class="toggle" id="tg">Web パーツ名を表示</button>
<script>document.getElementById("tg").onclick=function(e){{var on=document.body.classList.toggle("anno");e.target.textContent=on?"Web パーツ名を隠す":"Web パーツ名を表示";}};</script>
{home_fix}
</body>
</html>
'''

# ------------------------------------------------------------------ Web パーツ
def wp(label, inner, title=None, allhref=None, aud=None, extra=""):
    h = ""
    if title:
        a = f'<a class="all" href="{allhref}">すべて表示</a>' if allhref else ""
        t = f'<span class="tag-aud">対象：{H(aud)}</span>' if aud else ""
        h = f'<div class="wph"><h2>{H(title)}{t}</h2>{a}</div>'
    return f'<div class="wp" data-wp="{H(label)}" {extra}>{h}{inner}</div>'

def sec(cls, *cols, bg=""):
    inner = "".join(f'<div class="col">{"".join(c) if isinstance(c, list) else c}</div>' for c in cols)
    return f'<section class="sec {bg}"><div class="canvas {cls}">{inner}</div></section>'

def ql_compact(items): return '<div class="ql-compact">' + "".join(f'<a href="{h}"><span class="ico">{I(i)}</span>{H(t)}</a>' for i, t, h in items) + "</div>"
def ql_list(items): return '<div class="ql-list">' + "".join(f'<a href="{h}">{I(i)}<span>{H(t)}{f"<small>{H(s)}</small>" if s else ""}</span></a>' for i, t, s, h in items) + "</div>"
def ql_btn(items, cols=None):
    st = f' style="grid-template-columns:{cols}"' if cols else ""
    return f'<div class="ql-btn"{st}>' + "".join(f'<a href="{h}">{I(i)}{H(t)}</a>' for i, t, h in items) + "</div>"
def ql_tiles(items): return '<div class="ql-tiles">' + "".join(f'<a href="{h}">{I(i)}{H(t)}</a>' for i, t, h in items) + "</div>"

def hero(items):
    out = []
    for t, more, h, c, ic in items:
        out.append(f'<a href="{h}" style="--bgc:{c}"><span class="pic">{I(ic)}</span><div class="ov"><h3>{H(t)}</h3><div class="more">{H(more)} ›</div></div></a>')
    return '<div class="hero">' + "".join(out) + "</div>"

def news_item(n, P):
    return (f'<a href="{P}news-{n["id"]}.html"><div class="th" style="background:{n["color"]}">{I(n["icon"])}</div>'
            f'<div><h3>{H(n["t"])}</h3><p>{H(n["desc"])}</p><div class="by">{H(n["author"])} · {n["date"]}</div></div></a>')
def news_list(P, items=None): return '<div class="news">' + "".join(news_item(n, P) for n in (items or NEWS[:4])) + "</div>"
def news_top(P):
    b = NEWS[0]
    big = (f'<a class="big" href="{P}news-{b["id"]}.html"><div class="th" style="background:{b["color"]}">{I(b["icon"])}</div>'
           f'<h3>{H(b["t"])}</h3><p>{H(b["desc"])}</p><div class="by" style="font-size:12px;color:var(--n2)">{H(b["author"])} · {b["date"]}</div></a>')
    return f'<div class="ts"><div>{big}</div><div class="news small">' + "".join(news_item(n, P) for n in NEWS[1:5]) + "</div></div>"

def events_compact(P, n=4):
    return '<div class="ev">' + "".join(f'<a href="{P}events.html"><div class="d"><small>{m}</small><b>{d}</b></div><div><h3>{H(t)}</h3><div class="m">{w} {H(tm)} · {H(pl)}</div></div></a>' for m, d, w, t, tm, pl in EVENTS[:n]) + "</div>"
def events_film(P):
    return '<div class="film">' + "".join(f'<a href="{P}events.html"><div class="top"><small>{m}（{w}）</small><b>{d}</b></div><div class="bd"><h3>{H(t)}</h3><div class="m">{H(tm)}<br>{H(pl)}</div></div></a>' for m, d, w, t, tm, pl in EVENTS[:4]) + "</div>"

def pill(lv): return f'<span class="pill {"r" if lv=="重要" else "b"}">{lv}</span>'
def fi(f): return f'<span class="fi {f}">{"PDF" if f=="pdf" else "W"}</span>'

def notices_table(P, button=True, n=5, search=True):
    rows = "".join(f'''<tr><td class="ttl">{fi(x["f"])}<a href="{P}tsutatsu-{x["id"]}.html">{H(x["t"])}</a></td>
<td class="sub hide-m">{x["no"]}</td><td>{pill(x["lv"])}</td><td class="sub hide-m">{H(x["dept"])}</td><td class="nw hide-m">{x["due"]}</td>
{'<td><button class="fbtn" onclick="spToast(this)">確認しました</button></td>' if button else ''}</tr>''' for x in NOTICES[:n])
    bar = f'<div class="lbar"><span class="lsrch">{I("search")}<input placeholder="通達を検索" onkeydown="if(event.key===\'Enter\')location.href=\'{P}search.html?q=\'+encodeURIComponent(this.value)"></span><span class="view">{I("filter")}確認期限順</span></div>' if search else ""
    th = "<th>確認</th>" if button else ""
    return f'<div class="lst">{bar}<table class="grid"><thead><tr><th>名前</th><th class="hide-m">通達番号</th><th>区分</th><th class="hide-m">発信部署</th><th class="hide-m">確認期限</th>{th}</tr></thead><tbody>{rows}</tbody></table></div>'

TOAST = '''<div id="toast" style="display:none;position:fixed;left:50%;transform:translateX(-50%);bottom:24px;background:#323130;color:#fff;padding:10px 16px;border-radius:4px;font-size:14px;z-index:60"></div>
<script>function spToast(b){var t=document.getElementById("toast");t.textContent="フロー「通達確認の記録」を実行しました（確認者・日時を記録）";t.style.display="block";setTimeout(function(){t.style.display="none"},2600);}</script>'''

def dash(cards):
    out = []
    for c, ic, title, big, sub, btn, h, prim in cards:
        bigh = f'<div class="big">{big}</div>' if big else ""
        out.append(f'<div class="card"><div class="ch"><span class="ci" style="background:{c}">{I(ic)}</span>{H(title)}</div><div class="cb">{bigh}<div class="cs">{sub}</div></div><a class="cbtn{"" if prim else " sec"}" href="{h}">{H(btn)}</a></div>')
    return '<div class="dash">' + "".join(out) + "</div>"

def std_dash(P):
    return dash([("#0f6cbd", "check", "承認", "2", "件の承認待ち（電子稟議）", "表示", sys_href("電子稟議", P), True),
                 ("#5b5fc7", "task", "割り当てられたタスク", "3", "件（本日期限 1）", "表示", f"{P}tsutatsu.html", False),
                 ("#038387", "learn", "Viva Learning", "", "<b style='font-size:14px;color:var(--n)'>AML/CFT 年次研修</b><br>必須・期限 12/20", "受講する", f"{P}training.html", True),
                 ("#8a6100", "clock", "勤怠管理", "", "<b style='font-size:14px;color:var(--n)'>休暇・時間外の申請</b><br>勤怠管理システムを開きます", "開く", sys_href("勤怠管理", P), False)])

def people_wp(P, items=None):
    items = items or PEOPLE[:4]
    return '<div class="ppl">' + "".join(f'<a class="pc" href="{P}people.html?q={H(n.split()[0])}"><span class="av" style="background:{c}">{n[:2]}</span><span><b>{H(n)}</b><small>{H(d)} {H(r)}・内線 {x}</small></span></a>' for n, d, r, x, c in items) + "</div>"

def hc_list(items): return '<div class="hc">' + "".join(f'<a href="{h}">{fi(f)}<span><span class="t">{H(t)}</span><small>{H(s)}</small></span></a>' for f, t, s, h in items) + "</div>"
def hc_cards(items): return '<div class="hcc">' + "".join(f'<a href="{h}"><div class="pv"><i></i><i></i><i></i><i></i></div><div class="bd">{fi(f)}<span>{H(t)}<small>{H(s)}</small></span></div></a>' for f, t, s, h in items) + "</div>"

def sites_wp(P, names):
    return '<div class="sites">' + "".join(f'<a href="{dept_href(n, P)}"><span class="lg" style="background:{DEPTS[n][1]}">{n[:2]}</span><span>{H(n)}<small>{H(DEPTS[n][0])}</small></span></a>' for n in names) + "</div>"

def status_table(P, n=4):
    rows = "".join(f'<tr><td>{H(a)}</td><td><span class="dot" style="--c:{"#107c10" if b=="正常" else "#c19c00"}">{H(b)}</span></td></tr>' for a, b, c in SYSSTATUS[:n])
    return f'<table class="grid"><thead><tr><th>システム名</th><th>状態</th></tr></thead><tbody>{rows}</tbody></table>'

def countdown(title, d, h, m, link, ltext):
    return f'<div class="cd"><div class="ttl">{H(title)}</div><div class="nums"><div><b>{d}</b><small>日</small></div><div><b>{h}</b><small>時間</small></div><div><b>{m}</b><small>分</small></div></div><a href="{link}">{H(ltext)} ›</a></div>'

def txt(inner, style=""): return f'<div class="txt" style="{style}">{inner}</div>'
def collapsible(title, inner, open_=False): return f'<details class="cs"{" open" if open_ else ""}><summary>{H(title)}</summary><div class="in">{inner}</div></details>'

def faq_dl(P, cats=None):
    out = []
    for cat, qs in FAQ:
        if cats and cat not in cats: continue
        out.append(collapsible(cat, '<dl class="qa">' + "".join(f"<dt>{H(q)}</dt><dd>{H(a)}</dd>" for q, a in qs) + "</dl>"))
    return "".join(out)

def classification_band():
    return sec("c1", wp("テキスト（セクション背景：強調）", txt(f"【情報管理区分：行内限り】本ポータルの内容を行外に持ち出すことを禁止します", "font-size:13px;text-align:center")), bg="strong")

def systems_ql(P): return ql_compact([(i, t, sys_href(t, P)) for i, t, d in SYSTEMS])

def jimu_ql(P, keys=None):
    keys = keys or list(JIMU)[:4]
    return ql_list([("doc", JIMU[k]["t"], JIMU[k]["cat"], f"{P}jimu-{k}.html") for k in keys])

def comp_ql(P):
    return ql_list([("shield", "コンプライアンス・マニュアル", "2026年4月版", f"{P}doc-k05.html"),
                    ("shield", "AML/CFT 対応マニュアル", "第7版", f"{P}doc-k11.html"),
                    ("shield", "反社会的勢力 照会手続", "コンプライアンス統括部", f"{P}compliance.html"),
                    ("shield", "顧客情報漏えい時の報告手順", "コンプライアンス統括部", f"{P}compliance.html")])

def contacts_table(P):
    rows = [("事務統括部", "事務取扱要領・事務手続の照会", "3100"), ("システム部", "端末障害・ID・パスワード", "4100"),
            ("人事部", "人事・給与・休暇・研修", "2200"), ("コンプライアンス統括部", "法令遵守・AML・反社照会", "5100")]
    body = "".join(f'<tr><td class="nw"><a href="{dept_href(a, P)}" style="color:var(--tp)">{a}</a></td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows)
    return f'<table class="grid" style="background:#fff"><thead><tr><th>部署</th><th>主な問い合わせ内容</th><th>内線</th></tr></thead><tbody>{body}</tbody></table>'

# ------------------------------------------------------------------ ホーム 5 パターン
def home1(P):
    return "".join([
        sec("c1", wp("ヒーロー（タイル レイアウト・5 項目）", hero([
            (NEWS[0]["t"], "メッセージを読む", f"{P}news-1.html", "#13315c", "megaphone"),
            ("12月は顧客本位の業務運営 強化月間", "取組を確認", f"{P}news-5.html", "#5a2333", "gavel"),
            ("年末年始の営業体制", "体制を確認", f"{P}news-3.html", "#3d5a3a", "cal"),
            ("AML/CFT 必須研修のご案内", "受講する", f"{P}training.html", "#0e5a6b", "learn"),
            ("相続事務の改定（12/15 施行）", "改定内容", f"{P}tsutatsu-121.html", "#5c4a1f", "doc")]))),
        sec("c2", wp("ニュース（トップ ストーリー／ハブ内の全サイト）", news_top(P), "お知らせ", f"{P}news.html"),
                  wp("Viva Connections ダッシュボード", std_dash(P), "ダッシュボード")),
        sec("c1", wp("クイック リンク（コンパクト）", systems_ql(P), "業務システム")),
        sec("c2", wp("イベント（フィルムストリップ）", events_film(P), "行事予定", f"{P}events.html"),
                  wp("強調表示されたコンテンツ（通達ライブラリ・区分=重要）", hc_list([(x["f"], x["t"], f'{x["no"]}・確認期限 {x["due"]}', f'{P}tsutatsu-{x["id"]}.html') for x in NOTICES if x["lv"] == "重要"]), "重要な通達", f"{P}tsutatsu.html")),
        sec("c3", wp("サイト（ハブに関連付けたサイト）", sites_wp(P, ["事務統括部", "人事部", "システム部", "コンプライアンス統括部"]), "本部各部", dept_href("事務統括部", P)),
                  wp("クイック リンク（リスト）", jimu_ql(P), "よく参照される事務手続", f"{P}jimu.html"),
                  wp("リスト（システム稼働状況）＋列の書式", status_table(P), "システム稼働状況", f"{P}system-status.html")),
    ])

def home2(P):
    return "".join([
        classification_band(),
        sec("c2", wp("ドキュメント ライブラリ（通達）＋列の書式（確認ボタン）", notices_table(P), "通達・回覧", f"{P}tsutatsu.html"),
                  wp("Viva Connections ダッシュボード", std_dash(P), "ダッシュボード")),
        sec("c1", wp("クイック リンク（コンパクト）", systems_ql(P), "業務システム")),
        sec("c2", wp("ニュース（リスト／ハブ内の全サイト）", news_list(P), "お知らせ", f"{P}news.html"),
                  wp("イベント（コンパクト）", events_compact(P), "行事予定", f"{P}events.html")),
        sec("c3", wp("クイック リンク（リスト）", comp_ql(P), "コンプライアンス"),
                  wp("クイック リンク（リスト）", jimu_ql(P), "よく参照される事務手続", f"{P}jimu.html"),
                  wp("リスト（システム稼働状況）＋列の書式", status_table(P), "システム稼働状況", f"{P}system-status.html")),
        sec("c2", wp("リスト（問い合わせ先）", contacts_table(P), "本部各部 問い合わせ先", dept_href("事務統括部", P)),
                  [wp("テキスト", txt(f'<h3>内部通報窓口（ヘルプライン）</h3><p>行内窓口：コンプライアンス統括部 内線 5100<br>行外窓口：顧問法律事務所（匿名可）</p><p><a href="{P}compliance.html" style="color:var(--tp);font-weight:600">詳しく見る ›</a></p>')),
                   wp("クイック リンク（ボタン）", ql_btn([("alert", "システム障害時の連絡", f"{P}system-status.html"), ("alert", "災害時の安否確認・BCP", f"{P}doc-k14.html")]), "緊急時対応")], bg="bg"),
        TOAST,
    ])

def home3(P):
    task_groups = [
        ("お客さま対応", [("doc", "相続の手続をしたい", f"{P}jimu-souzoku.html"), ("user", "口座開設の本人確認", f"{P}jimu-honnin.html"),
                       ("alert", "詐欺が疑われる", f"{P}jimu-furikome.html"), ("heart", "高齢のお客さま対応", f"{P}jimu-koureisha.html")]),
        ("自分のこと（人事・労務）", [("cal", "休暇を申請したい", sys_href("勤怠管理", P)), ("yen", "経費を精算したい", sys_href("経費精算", P)),
                              ("learn", "必須研修を受けたい", f"{P}training.html"), ("home", "住所が変わった", f"{P}faq.html")]),
        ("IT・端末", [("lock", "パスワードを忘れた", sys_href("IT ヘルプデスク", P)), ("term", "端末が動かない", sys_href("IT ヘルプデスク", P)),
                    ("globe", "在宅で接続したい", f"{P}faq.html"), ("shield", "不審メールを受けた", f"{P}news-4.html")]),
        ("申請・報告", [("doc", "稟議を起案したい", sys_href("電子稟議", P)), ("alert", "事務ミスを報告したい", f"{P}jimu-jimumisu.html"),
                     ("folder", "様式を探したい", f"{P}yoshiki.html"), ("building", "備品を購入したい", f"{P}doc-{ycode('総-03')}.html")]),
    ]
    groups = [wp("テキスト＋クイック リンク（ボタン）", ql_btn(items, "1fr 1fr"), g) for g, items in task_groups]
    popular = ql_btn([("search", f"「{k}」で検索", f"{P}search.html?q={k}") for k in ["相続", "本人確認", "経費", "パスワード", "詐欺", "休暇"]], "repeat(auto-fill,minmax(150px,1fr))")
    return "".join([
        sec("c1", wp("テキスト（セクション背景：強調）", txt('<h3 style="font-size:24px">何をお探しですか？</h3><p style="margin:0">画面上部の検索ボックスから、規程・通達・様式・行員を横断して検索できます。よく使う言葉は「ブックマーク」として登録され、正しいページが一番上に表示されます。</p>', "color:#fff")), bg="strong"),
        sec("c1", wp("クイック リンク（ボタン）→ 検索結果ページへのリンク", popular, "よく検索されている言葉")),
        sec("c11", groups[0], groups[1]),
        sec("c11", groups[2], groups[3]),
        sec("c2", wp("折りたたみ可能なセクション＋テキスト", faq_dl(P), "よくある質問", f"{P}faq.html"),
                  [wp("最近のドキュメント（個人ごとに表示）", hc_list([("pdf", "相続事務取扱要領（第9版）", "昨日 開いたファイル", f"{P}doc-k10.html"), ("doc", "事務ミス報告書（共-01）", "12/3 開いたファイル", f"{P}doc-{ycode('共-01')}.html"), ("pdf", "AML/CFT 対応マニュアル", "12/1 開いたファイル", f"{P}doc-k11.html")]), "最近使ったファイル"),
                   wp("Viva Connections ダッシュボード", dash([("#0f6cbd", "check", "承認", "2", "件の承認待ち", "表示", sys_href("電子稟議", P), True), ("#038387", "learn", "必須研修", "1", "件 未受講", "受講", f"{P}training.html", False)]), "わたしのタスク")]),
        sec("c2", wp("ニュース（リスト・コンパクト／ハブ内の全サイト）", news_list(P, NEWS[:3]), "お知らせ", f"{P}news.html"),
                  wp("リスト（システム稼働状況）＋列の書式", status_table(P), "システム稼働状況", f"{P}system-status.html")),
    ])

def home4(P):
    renraku = [("重要", "特殊詐欺被害防止に係る窓口声かけの徹底", "営業統括部", "tsutatsu-120.html"),
               ("重要", "相続事務 改定要領の施行（12/15）に向けた準備", "事務統括部", "tsutatsu-121.html"),
               ("周知", "年末年始の現金輸送体制（補充依頼の締切変更）", "総務部", "tsutatsu-115.html"),
               ("周知", "IB 計画停止に伴うお客さま案内文", "システム部", "tsutatsu-118.html")]
    rows = "".join(f'<tr><td>{pill(l)}</td><td class="ttl"><a href="{P}{h}">{H(t)}</a></td><td class="sub hide-m">{d}</td></tr>' for l, t, d, h in renraku)
    tbl = f'<div class="lst"><div class="lbar"><span class="view" style="margin-left:0">{I("filter")}本日の事務連絡（営業店あて）</span></div><table class="grid"><thead><tr><th>区分</th><th>件名</th><th class="hide-m">発信部署</th></tr></thead><tbody>{rows}</tbody></table></div>'
    tiles = ql_tiles([("cash", "窓口事務", f"{P}jimu-honnin.html"), ("doc", "相続", f"{P}jimu-souzoku.html"), ("alert", "特殊詐欺対策", f"{P}jimu-furikome.html"),
                      ("heart", "高齢者対応", f"{P}jimu-koureisha.html"), ("bank", "融資事務", f"{P}doc-k09.html"), ("globe", "為替事務", f"{P}doc-k08.html"),
                      ("folder", "様式・帳票", f"{P}yoshiki.html"), ("alert", "事務ミス報告", f"{P}jimu-jimumisu.html")])
    area_people = [p for p in PEOPLE if p[1] in ("営業統括部", "事務統括部", "相続事務センター", "システム部")]
    return "".join([
        classification_band(),
        sec("c2", wp("リスト（事務連絡）ビュー：本日・営業店あて＋列の書式", tbl, "本日の事務連絡", f"{P}tsutatsu.html", aud="営業店"),
                  [wp("カウントダウン タイマー", countdown("年末最終営業日（12/30）まで", "23", "6", "15", f"{P}news-3.html", "年末年始の営業体制")),
                   wp("クイック リンク（ボタン）", ql_btn([("cash", "現金補充の依頼", sys_href("勘定系端末", P)), ("phone", "ATM 障害の連絡", f"{P}system-status.html")], "1fr 1fr"), aud="営業店")]),
        sec("c1", wp("クイック リンク（タイル）", tiles, "営業店でよく使う", aud="営業店")),
        sec("c2", wp("ニュース（リスト）＋対象ユーザー設定（地区別に出し分け）", news_list(P, [NEWS[5], NEWS[2], NEWS[4]]), "地区・営業店のお知らせ", f"{P}news.html", aud="中部地区"),
                  wp("イベント（コンパクト）＋対象ユーザー設定", events_compact(P, 3), "地区の予定", f"{P}events.html", aud="中部地区")),
        sec("c3", wp("ユーザー（本部の窓口担当）", people_wp(P, area_people), "本部の窓口担当"),
                  wp("クイック リンク（リスト）", ql_list([("lock", "防犯・強盗対応マニュアル", "総務部", f"{P}doc-k13.html"), ("alert", "BCP（事業継続計画）", "リスク統括部", f"{P}doc-k14.html"), ("building", "営業店一覧", "店番・電話番号", f"{P}branches.html")]), "防犯・BCP"),
                  wp("リスト（システム稼働状況）＋列の書式", status_table(P, 5), "システム稼働状況", f"{P}system-status.html")),
    ])

def home5(P):
    cats = ql_tiles([("gavel", "規程集", f"{P}kitei.html"), ("doc", "事務取扱要領", f"{P}kitei.html"), ("folder", "様式・帳票", f"{P}yoshiki.html"),
                     ("megaphone", "通達", f"{P}tsutatsu.html"), ("help", "よくある質問", f"{P}faq.html"), ("list", "事務手続", f"{P}jimu.html")])
    recent = [x for x in KITEI if x[4] >= "2026/09/01"]
    lib_rows = "".join(f'<tr><td class="ttl">{fi(f)}<a href="{P}doc-{i}.html">{H(t)}</a></td><td><span class="pill n">{c}</span></td><td class="sub hide-m">{H(d)}</td><td class="nw hide-m">{u}</td><td class="sub hide-m">{v}</td></tr>' for i, t, c, d, u, v, f in KITEI[:7])
    lib = f'<div class="lst"><div class="lbar"><span class="lsrch">{I("search")}<input placeholder="規程集を検索" onkeydown="if(event.key===\'Enter\')location.href=\'{P}search.html?q=\'+encodeURIComponent(this.value)"></span><span class="view">{I("filter")}すべてのドキュメント</span></div><table class="grid"><thead><tr><th>名前</th><th>種類</th><th class="hide-m">所管部署</th><th class="hide-m">改定日</th><th class="hide-m">版</th></tr></thead><tbody>{lib_rows}</tbody></table></div>'
    return "".join([
        sec("c1", wp("テキスト（セクション背景：淡色）", txt(f'<h3>規程・事務手続ポータル</h3><p style="margin:0">規程・要領・様式・通達はすべてここから参照できます。印刷物ではなく、常に最新版をこのポータルで確認してください。</p>')), bg="bg"),
        sec("c1", wp("クイック リンク（タイル）", cats, "カテゴリから探す")),
        sec("c2", wp("強調表示されたコンテンツ（規程集・更新日の新しい順）", hc_list([(f, f"{t}（{v}）", f"{d}・{u} 改定", f"{P}doc-{i}.html") for i, t, c, d, u, v, f in sorted(recent, key=lambda x: x[4], reverse=True)]), "最近改定された規程・要領", f"{P}kitei.html"),
                  [wp("カウントダウン タイマー", countdown("相続事務取扱要領 改定施行まで", "8", "0", "0", f"{P}tsutatsu-121.html", "改定内容（通達）")),
                   wp("テキスト", txt('<h3>改定の確認方法</h3><p>改定時は通達で周知されます。新旧対照表は各文書の「関連ファイル」から参照できます。</p>'))]),
        sec("c2", wp("ドキュメント ライブラリ（規程集）", lib, "規程集", f"{P}kitei.html"),
                  wp("強調表示されたコンテンツ（カード・閲覧数の多い順）", hc_cards([("doc", "預金事務取扱要領", "第21版", f"{P}doc-k07.html"), ("pdf", "就業規則", "第12版", f"{P}doc-k01.html"), ("pdf", "AML/CFT 対応マニュアル", "第7版", f"{P}doc-k11.html"), ("doc", "相続事務取扱要領", "第9版", f"{P}doc-k10.html")]), "よく見られている文書")),
        sec("c2", wp("折りたたみ可能なセクション＋テキスト", faq_dl(P, ["事務・手続", "人事・労務"]), "規程・手続に関するよくある質問", f"{P}faq.html"),
                  wp("ユーザー（規程の問い合わせ先）", people_wp(P, [p for p in PEOPLE if p[1] in ("事務統括部", "人事部", "コンプライアンス統括部", "相続事務センター")]), "規程の問い合わせ先")),
        sec("c1", wp("ニュース（リスト／カテゴリ=規程改定）", news_list(P, [NEWS[4], NEWS[3]]), "規程・制度に関するお知らせ", f"{P}news.html")),
    ])

HOMES = {1: home1, 2: home2, 3: home3, 4: home4, 5: home5}

# ------------------------------------------------------------------ 下層ページ
def subpage(fname, title, body, active="", header=None, sitenav=""):
    write(os.path.join("pages", fname), page(f"{title} - {PORTAL}", body, P="", home_href="../p1.html", active=active, header=header, sitenav=sitenav))

def crumbs(*items):
    out = ['<a data-home href="../p1.html">ホーム</a>']
    for t, h in items: out.append(f'<a href="{h}">{H(t)}</a>' if h else H(t))
    return '<div class="crumbs">' + " ＞ ".join(out) + "</div>"

def page_title(title, author, date, color="#13315c"):
    return f'<div class="pta"><h1>{H(title)}</h1><div class="by"><span class="av" style="background:{color}">{author[:2]}</span><span><b>{H(author)}</b>{date}</span></div></div>'

def social():
    return f'<div class="social"><span>{I("like")}いいね！</span><span>{I("chat")}コメント</span><span>{I("eye")}閲覧 1,248 回</span><span>{I("bookmark")}後で読むために保存</span></div>'

def build_subpages():
    # 通達一覧
    rows = "".join(f'<tr data-lv="{x["lv"]}" data-dept="{x["dept"]}"><td class="ttl">{fi(x["f"])}<a href="tsutatsu-{x["id"]}.html">{H(x["t"])}</a></td><td class="sub">{x["no"]}</td><td>{pill(x["lv"])}</td><td class="sub">{H(x["dept"])}</td><td class="nw">{x["date"]}</td><td class="nw">{x["due"]}</td><td><button class="fbtn" onclick="spToast(this)">確認しました</button></td></tr>' for x in NOTICES)
    depts = sorted(set(x["dept"] for x in NOTICES))
    fpane = '<h4>区分</h4>' + "".join(f'<label><input type="checkbox" data-f="lv" value="{v}">{v}<small>{sum(1 for x in NOTICES if x["lv"]==v)}</small></label>' for v in ["重要", "周知"]) + '<h4>発信部署</h4>' + "".join(f'<label><input type="checkbox" data-f="dept" value="{d}">{d}</label>' for d in depts)
    lib = f'''<div class="wrap-page">{crumbs(("通達", None))}
<div class="bcrumb">通達 <span>/ すべてのドキュメント</span></div>
<div class="cbar" data-wp="ライブラリのコマンド バー（閲覧者向け）" style="position:relative"><a href="#">{I("filter")}フィルター</a><a href="#">{I("list")}ビュー：すべて</a><span class="sp"></span><a href="#">{I("share")}リンクのコピー</a></div>
<div class="lib" data-wp="ドキュメント ライブラリ＋フィルター ウィンドウ＋列の書式" style="position:relative"><div class="fp">{fpane}</div>
<div class="libmain"><div class="vt" id="vt"><a class="on" data-v="all">すべて</a><a data-v="imp">重要のみ</a><a data-v="due">確認期限が近い</a></div>
<table class="grid"><thead><tr><th>名前</th><th>通達番号</th><th>区分</th><th>発信部署</th><th>発信日</th><th>確認期限</th><th>確認</th></tr></thead><tbody id="tb">{rows}</tbody></table>
<p class="note-sp">「確認しました」は列の書式（executeFlow）で Power Automate のフローを呼び出し、確認者・日時を「通達確認記録」リストに記録します。</p></div></div></div>
{TOAST}
<script>
var view="all";function apply(){{var f={{lv:[],dept:[]}};document.querySelectorAll('.fp input:checked').forEach(function(c){{f[c.dataset.f].push(c.value)}});
document.querySelectorAll('#tb tr').forEach(function(r,i){{var ok=(!f.lv.length||f.lv.indexOf(r.dataset.lv)>=0)&&(!f.dept.length||f.dept.indexOf(r.dataset.dept)>=0);
if(view==="imp"&&r.dataset.lv!=="重要")ok=false;if(view==="due"&&i>2)ok=false;r.style.display=ok?"":"none"}})}}
document.querySelectorAll('.fp input').forEach(function(c){{c.onchange=apply}});
document.querySelectorAll('#vt a').forEach(function(a){{a.onclick=function(){{view=a.dataset.v;document.querySelectorAll('#vt a').forEach(function(b){{b.classList.toggle('on',b===a)}});apply()}}}});
</script>'''
    subpage("tsutatsu.html", "通達", lib, active="kitei")

    # 通達詳細
    for x in NOTICES:
        props = "".join(f'<div><small>{k}</small><b>{H(v)}</b></div>' for k, v in [("通達番号", x["no"]), ("区分", x["lv"]), ("発信部署", x["dept"]), ("発信日", x["date"]), ("施行日", x["eff"]), ("確認期限", x["due"]), ("対象", x["target"])])
        pts = "".join(f"<li>{H(p)}</li>" for p in x["points"])
        related = [n for n in NOTICES if n["id"] != x["id"]][:3]
        doc_page = f'''<div class="fv"><div class="tb">{fi(x["f"])}<b>{H(x["no"])}_{H(x["t"])}.{"pdf" if x["f"]=="pdf" else "docx"}</b><span class="sp"></span>{I("download")}ダウンロード {I("print")}印刷</div>
<div class="pg"><div class="r">{x["no"]}<br>{x["date"]}</div><p>各部店長 殿</p><div class="r">{H(x["dept"])}長</div><h4>{H(x["t"])}</h4><p>{H(x["summary"])}</p><p>記</p><ol>{pts}</ol><p>施行日　{x["eff"]}</p><div class="r">以上</div></div></div>'''
        body = f'''<div class="wrap-page">{crumbs(("通達", "tsutatsu.html"), (x["no"], None))}
{page_title(x["t"], x["dept"], f'{x["date"]} 発信', "#13315c")}
<div class="c21">
<div class="col">
 {wp("ページ プロパティ（通達の列を表示）", f'<div class="pprops">{props}</div>')}
 {wp("テキスト", txt(f'<h3>要旨</h3><p>{H(x["summary"])}</p><h3>主な内容</h3><ol>{pts}</ol>'))}
 {wp("ファイルとメディア（ファイル ビューアー）", doc_page, "通達本文")}
</div>
<div class="col">
 {wp("ボタン（Power Automate のフローを起動）", f'<button class="btnwp" onclick="spToast(this)">{I("check")}内容を確認しました</button><p class="note-sp">押すと確認者・日時が記録されます。確認期限：{x["due"]}</p>', "確認の記録")}
 {wp("強調表示されたコンテンツ（通達ライブラリ・同じ区分）", hc_list([(n["f"], n["t"], n["no"], f'tsutatsu-{n["id"]}.html') for n in related]), "関連する通達", "tsutatsu.html")}
 {wp("ユーザー（問い合わせ先）", people_wp("", [p for p in PEOPLE if p[1] == x["dept"]] or PEOPLE[3:4]), "問い合わせ先")}
</div></div></div>{TOAST}'''
        subpage(f"tsutatsu-{x['id']}.html", x["t"], body, active="kitei")

    # ニュース一覧・記事
    body = f'<div class="wrap-page">{crumbs(("お知らせ", None))}<div class="pta"><h1>お知らせ</h1></div>' + wp("ニュース（リスト・すべてのニュース）", news_list("", NEWS)) + "</div>"
    subpage("news.html", "お知らせ", body)
    for n in NEWS:
        paras = "".join(f"<p>{H(p)}</p>" for p in n["body"])
        quote = f'<blockquote>{H(n["quote"])}</blockquote>' if n["quote"] else ""
        others = [m for m in NEWS if m["id"] != n["id"]][:3]
        body = f'''<div class="pta-img" style="background:{n["color"]}" data-wp="タイトル領域（画像・オーバーレイ レイアウト）"><span class="pic">{I(n["icon"])}</span><div class="wrap-page"><div class="cat">{H(n["cat"])}</div><h1>{H(n["t"])}</h1></div></div>
<div class="wrap-page">{crumbs(("お知らせ", "news.html"), (n["cat"], None))}
<div class="pta" style="padding-top:8px"><div class="by"><span class="av" style="background:{n["color"]}">{n["author"][:2]}</span><span><b>{H(n["author"])}</b>{n["date"]} 公開</span></div></div>
<div class="c21"><div class="col">
{wp("テキスト（本文）", f'<div class="article">{paras}{quote}</div>')}
{social()}
<div class="cmtbox">コメントを追加する…</div>
</div><div class="col">{wp("ニュース（リスト・コンパクト）", news_list("", others), "ほかのお知らせ", "news.html")}</div></div></div>'''
        subpage(f"news-{n['id']}.html", n["t"], body)

    # 行事予定
    rows = "".join(f'<a href="#"><div class="d"><small>{m}</small><b>{d}</b></div><div><h3>{H(t)}</h3><div class="m">{w}曜日 {H(tm)} · {H(pl)}</div></div></a>' for m, d, w, t, tm, pl in EVENTS)
    body = f'<div class="wrap-page">{crumbs(("行事予定", None))}<div class="pta"><h1>行事予定</h1></div><div class="cbar" style="position:relative" data-wp="イベント リストのコマンド バー"><a href="#">{I("cal")}カレンダー表示</a><a href="#">{I("list")}リスト表示</a><span class="sp"></span><a href="#">{I("plus")}Outlook に追加</a></div>' + wp("イベント（すべてのイベント・リスト）", f'<div class="ev">{rows}</div>') + "</div>"
    subpage("events.html", "行事予定", body)

    # 規程集
    rows = "".join(f'<tr data-c="{c}" data-d="{d}"><td class="ttl">{fi(f)}<a href="doc-{i}.html">{H(t)}</a></td><td><span class="pill n">{c}</span></td><td class="sub">{H(d)}</td><td class="nw">{u}</td><td class="sub">{v}</td></tr>' for i, t, c, d, u, v, f in KITEI)
    cs = ["規程", "要領", "マニュアル", "基準"]; ds = sorted(set(k[3] for k in KITEI))
    fpane = '<h4>文書の種類</h4>' + "".join(f'<label><input type="checkbox" data-f="c" value="{c}">{c}<small>{sum(1 for k in KITEI if k[2]==c)}</small></label>' for c in cs) + '<h4>所管部署</h4>' + "".join(f'<label><input type="checkbox" data-f="d" value="{d}">{d}</label>' for d in ds)
    body = f'''<div class="wrap-page">{crumbs(("規程・事務手続", None), ("規程集", None))}
<div class="bcrumb">規程集 <span>/ すべてのドキュメント</span></div>
<div class="cbar" style="position:relative" data-wp="ライブラリのコマンド バー（閲覧者向け）"><a href="#">{I("filter")}フィルター</a><a href="#">{I("list")}ビュー：種類別</a><span class="sp"></span><a href="#">{I("share")}リンクのコピー</a></div>
<div class="lib" style="position:relative" data-wp="ドキュメント ライブラリ＋フィルター ウィンドウ（メタデータ：種類・所管部署）"><div class="fp">{fpane}</div>
<div class="libmain"><table class="grid"><thead><tr><th>名前</th><th>種類</th><th>所管部署</th><th>改定日</th><th>版</th></tr></thead><tbody id="tb">{rows}</tbody></table>
<p class="note-sp">原本は文書管理システムで管理し、ここには PDF（閲覧用）を掲載します。版管理を有効にし、旧版は「バージョン履歴」から参照できます。</p></div></div></div>
<script>function apply(){{var f={{c:[],d:[]}};document.querySelectorAll('.fp input:checked').forEach(function(x){{f[x.dataset.f].push(x.value)}});
document.querySelectorAll('#tb tr').forEach(function(r){{r.style.display=(!f.c.length||f.c.indexOf(r.dataset.c)>=0)&&(!f.d.length||f.d.indexOf(r.dataset.d)>=0)?"":"none"}})}}
document.querySelectorAll('.fp input').forEach(function(x){{x.onchange=apply}});</script>'''
    subpage("kitei.html", "規程集", body, active="kitei")

    # 様式
    rows = "".join(f'<tr><td class="ttl">{fi(f)}<a href="doc-{ycode(c)}.html">{H(t)}</a></td><td class="sub">{c}</td><td><span class="pill n">{k}</span></td><td class="sub">{H(d)}</td></tr>' for c, t, k, d, f in YOSHIKI)
    body = f'<div class="wrap-page">{crumbs(("規程・事務手続", None), ("様式・帳票", None))}<div class="bcrumb">様式・帳票 <span>/ 業務別</span></div>' + wp("ドキュメント ライブラリ（様式）", f'<table class="grid"><thead><tr><th>名前</th><th>様式番号</th><th>業務</th><th>所管部署</th></tr></thead><tbody>{rows}</tbody></table><p class="note-sp">様式は必ずここから最新版をダウンロードして使用してください。</p>') + "</div>"
    subpage("yoshiki.html", "様式・帳票", body, active="kitei")

    # 文書ビューアー（規程・様式）
    docs = [(i, t, f, f"{c}・{d}・{u} 改定・{v}", "kitei.html", "規程集") for i, t, c, d, u, v, f in KITEI] + \
           [(ycode(c), f"{t}（{c}）", f, f"様式・{k}・{d}", "yoshiki.html", "様式・帳票") for c, t, k, d, f in YOSHIKI]
    for i, t, f, meta, back, backname in docs:
        ext = "pdf" if f == "pdf" else "docx"
        body = f'''<div style="background:#323130;color:#fff;display:flex;align-items:center;gap:14px;padding:8px 20px;font-size:14px" data-wp="ファイル ビューアー（ファイルを開いた画面）"><a href="{back}" style="display:flex;align-items:center;gap:4px">{I("back")}{backname}</a><b>{H(t)}.{ext}</b><span style="flex:1"></span><span>{I("download")} ダウンロード</span><span>{I("print")} 印刷</span><span>{I("share")} 共有</span></div>
<div class="fv" style="border:0;min-height:560px;padding:10px 0"><div class="pg"><div class="r">{H(meta)}</div><h4>{H(t)}</h4><p>第1条（目的）<br>この{"規程" if "規程" in t else "文書"}は、当行における業務の適正な運営を確保するため、必要な事項を定めることを目的とする。</p><p>第2条（適用範囲）<br>この{"規程" if "規程" in t else "文書"}は、当行の全部店および全行員に適用する。</p><p>第3条（所管）<br>この{"規程" if "規程" in t else "文書"}の所管部署は、{H(meta.split("・")[1])}とする。</p><p style="color:#a19f9d">（以下 サンプルのため省略）</p></div></div>'''
        subpage(f"doc-{i}.html", t, body, active="kitei", header="")

    # 事務手続
    items = [("doc", v["t"], f'{v["cat"]}・{v["dept"]}・{v["upd"]} 更新', f"jimu-{k}.html") for k, v in JIMU.items()]
    body = f'<div class="wrap-page">{crumbs(("規程・事務手続", None), ("事務手続", None))}<div class="pta"><h1>事務手続</h1></div>' + sec("c2", wp("強調表示されたコンテンツ（サイトのページ・タグ=事務手続）", hc_list([("doc", t, s, h) for _, t, s, h in items])), wp("テキスト", txt("<h3>このページについて</h3><p>営業店でよく使う事務手続を、事務取扱要領に基づいて手順の形でまとめています。正本は各事務取扱要領です。</p>"))) + "</div>"
    subpage("jimu.html", "事務手続", body, active="kitei")
    for k, v in JIMU.items():
        secs = "".join(collapsible(h, "<ol>" + "".join(f"<li>{H(s)}</li>" for s in steps) + "</ol>", open_=True) for h, steps in v["sections"])
        forms = [(f"doc-{ycode(re.search(r'（(.+?)）', fm).group(1))}.html" if re.search(r'（(.+?)）', fm) and any(re.search(r'（(.+?)）', fm).group(1) == y[0] for y in YOSHIKI) else "yoshiki.html", fm) for fm in v["forms"]]
        body = f'''<div class="wrap-page">{crumbs(("事務手続", "jimu.html"), (v["t"], None))}
{page_title(v["t"], v["dept"], f'{v["upd"]} 更新・根拠：{v["ref"]}', "#ca5010")}
<div class="c21"><div class="col">
{wp("テキスト", txt(f'<p>{H(v["intro"])}</p>'))}
{wp("折りたたみ可能なセクション（手順ごと）", secs)}
{wp("テキスト（強調）", txt(f'<p style="border-left:4px solid var(--red);padding:8px 14px;background:var(--redbg);margin:0"><b class="red">注意</b>　{H(v["caution"])}</p>'))}
</div><div class="col">
{wp("クイック リンク（リスト）", ql_list([("folder", fm, "様式", h) for h, fm in forms]), "使用する様式")}
{wp("クイック リンク（リスト）", ql_list([("gavel", v["ref"], "根拠規程", "kitei.html")]), "根拠")}
{wp("ユーザー（問い合わせ先）", people_wp("", [p for p in PEOPLE if p[1] in (v["dept"], "相続事務センター" if v["cat"]=="相続" else "")]), "問い合わせ先")}
</div></div></div>'''
        subpage(f"jimu-{k}.html", v["t"], body, active="kitei")

    # FAQ
    body = f'<div class="wrap-page">{crumbs(("よくある質問", None))}<div class="pta"><h1>よくある質問</h1></div>' + wp("折りたたみ可能なセクション＋テキスト（カテゴリ別）", faq_dl("")) + '<p class="note-sp">解決しない場合は各部の問い合わせ先へ連絡してください。</p></div>'
    subpage("faq.html", "よくある質問", body)

    # システム稼働状況
    rows = "".join(f'<tr><td>{H(a)}</td><td><span class="dot" style="--c:{"#107c10" if b=="正常" else "#c19c00"}">{H(b)}</span></td><td class="sub">{H(c)}</td><td class="nw">2026/12/07 8:00</td></tr>' for a, b, c in SYSSTATUS)
    hist = [("2026/12/06", "インターネットバンキング", "計画停止", "基盤更改。予定どおり 6:00 に再開"), ("2026/11/18", "ATM ネットワーク", "障害", "一部 ATM で 10:12〜10:40 取引不可。復旧済"), ("2026/10/30", "メール", "計画停止", "メンテナンス 22:00〜24:00")]
    hrows = "".join(f'<tr><td class="nw">{a}</td><td>{b}</td><td><span class="pill {"y" if c=="計画停止" else "r"}">{c}</span></td><td>{d}</td></tr>' for a, b, c, d in hist)
    body = f'<div class="wrap-page">{crumbs(("システム稼働状況", None))}<div class="pta"><h1>システム稼働状況</h1></div>' + sec("c1", wp("リスト（システム稼働状況）＋列の書式", f'<table class="grid"><thead><tr><th>システム名</th><th>状態</th><th>備考</th><th>最終更新</th></tr></thead><tbody>{rows}</tbody></table>', "現在の状況"), wp("リスト（障害・計画停止履歴）", f'<table class="grid"><thead><tr><th>日付</th><th>システム</th><th>種別</th><th>内容</th></tr></thead><tbody>{hrows}</tbody></table>', "障害・計画停止の履歴"), wp("テキスト", txt("<h3>障害を見つけたら</h3><p>IT ヘルプデスク（内線 4100）へ連絡してください。営業時間外はシステム部 当番（内線 4999）へ。</p>"))) + "</div>"
    subpage("system-status.html", "システム稼働状況", body)

    # 業務システムへのリンク（中継）
    for i, (ic, name, desc) in enumerate(SYSTEMS):
        body = f'<div class="wrap-page" style="padding-top:40px;padding-bottom:60px">' + wp("（説明用）クイック リンクのリンク先", f'''<div style="display:flex;gap:20px;align-items:center;border:1px solid var(--nl);padding:24px;border-radius:4px;max-width:720px"><span style="width:64px;height:64px;background:var(--tlr);display:grid;place-items:center;color:var(--tp)">{I(ic)}</span><div><h2 style="margin:0;font-size:22px">{H(name)}</h2><p style="margin:4px 0;color:var(--n2)">{H(desc)}</p><p class="note-sp">実際のポータルでは、クイック リンクに行内システムの URL を登録し、新しいタブで直接開きます（このモックでは行内システムの画面は表示しません）。</p><a class="btnwp" data-home href="../p1.html" style="margin-top:8px">ポータルに戻る</a></div></div>''') + "</div>"
        subpage(f"sys-{i+1}.html", name, body)

    # 行員を探す（検索：ユーザー）
    pdata = json.dumps([dict(n=n, d=d, r=r, x=x, c=c) for n, d, r, x, c in PEOPLE], ensure_ascii=False)
    body = f'''<div class="serp">{crumbs(("行員を探す", None))}
<div class="sbox">{I("search")}<input id="pq" placeholder="氏名・部署で検索"></div>
<div class="verts" data-wp="Microsoft Search（ユーザー タブ）" style="position:relative"><a href="search.html">すべて</a><a href="search.html">ファイル</a><a href="search.html">ニュース</a><a class="on">ユーザー</a></div>
<div class="resp" id="pr"></div><p class="note-sp">行員の情報は Microsoft Entra ID（旧 Azure AD）の登録内容（部署・役職・内線）が表示されます。</p></div>
<script>var P={pdata};var q=new URLSearchParams(location.search).get("q")||"";var i=document.getElementById("pq");i.value=q;
function r(){{var v=i.value.trim();document.getElementById("pr").innerHTML=P.filter(function(p){{return !v||(p.n+p.d+p.r).indexOf(v)>=0}}).map(function(p){{return '<div class="pc"><span class="av" style="background:'+p.c+'">'+p.n.slice(0,2)+'</span><span><b>'+p.n+'</b><small>'+p.d+' '+p.r+'</small><small>内線 '+p.x+'・Teams でチャット</small></span></div>'}}).join("")||'<p>該当する行員は見つかりませんでした。</p>'}}
i.oninput=r;r();</script>'''
    subpage("people.html", "行員を探す", body, active="people", header="")

    # 検索結果
    idx = []
    for x in NOTICES: idx.append(dict(v="通達", t=x["t"], p=f"{PORTAL} › 通達 › {x['no']}", s=x["summary"], h=f"tsutatsu-{x['id']}.html", f=x["f"]))
    for n in NEWS: idx.append(dict(v="ニュース", t=n["t"], p=f"{PORTAL} › お知らせ › {n['dept']}", s=n["desc"], h=f"news-{n['id']}.html", f="news"))
    for k, v in JIMU.items(): idx.append(dict(v="事務手続", t=v["t"], p=f"{PORTAL} › 事務手続", s=v["intro"], h=f"jimu-{k}.html", f="page"))
    for i, t, c, d, u, v2, f in KITEI: idx.append(dict(v="規程・要領", t=t, p=f"{PORTAL} › 規程集 › {c}", s=f"所管：{d}・{u} 改定・{v2}", h=f"doc-{i}.html", f=f))
    for c, t, k, d, f in YOSHIKI: idx.append(dict(v="様式", t=f"{t}（{c}）", p=f"{PORTAL} › 様式・帳票 › {k}", s=f"所管：{d}", h=f"doc-{ycode(c)}.html", f=f))
    for n, d, r, x, c in PEOPLE: idx.append(dict(v="ユーザー", t=n, p=d, s=f"{d} {r}・内線 {x}", h=f"people.html?q={n.split()[0]}", f="user", c=c))
    for d in DEPTS: idx.append(dict(v="サイト", t=d, p=f"{PORTAL} › 本部各部", s=DEPTS[d][0], h=dept_href(d, ""), f="site"))
    bm = {k: dict(t=t, h=h) for k, (t, h) in BOOKMARKS.items()}
    body = f'''<div class="serp">
<div class="sbox">{I("search")}<input id="q" placeholder="{PORTAL} を検索"></div>
<div class="verts" id="verts" data-wp="Microsoft Search（検索結果ページ・カスタムの分類タブ）" style="position:relative"></div>
<div class="sflt"><span>更新日 {I("chev","f chev")}</span><span>ファイルの種類 {I("chev","f chev")}</span><span>所管部署 {I("chev","f chev")}</span></div>
<div id="ans"></div><div id="res"></div>
<p class="note-sp">「通達」「規程・要領」「様式」のタブは、検索の管理画面で作るカスタムの分類（バーティカル）です。一番上の枠の結果は「ブックマーク」で登録した回答です。</p></div>
<script>var IDX={json.dumps(idx, ensure_ascii=False)};var BM={json.dumps(bm, ensure_ascii=False)};
var V=["すべて","通達","規程・要領","様式","事務手続","ニュース","サイト","ユーザー"];var cur="すべて";var qi=document.getElementById("q");
qi.value=new URLSearchParams(location.search).get("q")||"";
function esc(s){{return s.replace(/[&<>"]/g,function(c){{return{{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c]}})}}
function hl(s,q){{s=esc(s);return q?s.split(esc(q)).join("<mark>"+esc(q)+"</mark>"):s}}
function icon(f){{return f==="pdf"?'<span class="fi pdf">PDF</span>':f==="doc"?'<span class="fi doc">W</span>':'<span class="fi" style="background:var(--tp)">'+(f==="news"?"N":f==="site"?"S":"P")+'</span>'}}
function run(){{var q=qi.value.trim();var hits=IDX.filter(function(x){{return !q||(x.t+x.s+x.p).indexOf(q)>=0}});
document.getElementById("verts").innerHTML=V.map(function(v){{var n=v==="すべて"?hits.length:hits.filter(function(x){{return x.v===v}}).length;return '<a class="'+(v===cur?"on":"")+'" data-v="'+v+'">'+v+' ('+n+')</a>'}}).join("");
document.querySelectorAll("#verts a").forEach(function(a){{a.onclick=function(){{cur=a.dataset.v;run()}}}});
var b=null;Object.keys(BM).forEach(function(k){{if(q&&q.indexOf(k)>=0)b=BM[k]}});
document.getElementById("ans").innerHTML=b&&cur==="すべて"?'<a class="ans" href="'+b.h+'"><span class="ai"><svg class="f"><use href="#bookmark"/></svg></span><span><small>ブックマーク</small><h3>'+esc(b.t)+'</h3><small>管理者が登録したおすすめの結果</small></span></a>':"";
var list=hits.filter(function(x){{return cur==="すべて"||x.v===cur}});
document.getElementById("res").innerHTML=list.length?list.map(function(x){{if(x.v==="ユーザー")return '<a class="res" href="'+x.h+'"><span class="pc" style="padding:0"><span class="av" style="background:'+x.c+'">'+x.t.slice(0,2)+'</span><span><h3>'+hl(x.t,q)+'</h3><span class="path">'+esc(x.s)+'</span></span></span></a>';
return '<a class="res" href="'+x.h+'">'+icon(x.f)+'<span><h3>'+hl(x.t,q)+'</h3><div class="path">'+esc(x.p)+'</div><p>'+hl(x.s,q)+'</p></span></a>'}}).join(""):'<p>「'+esc(q)+'」に一致する結果はありません。キーワードを変えて検索してください。</p>'}}
qi.addEventListener("keydown",function(e){{if(e.key==="Enter"){{history.replaceState(null,"","?q="+encodeURIComponent(qi.value));run()}}}});run();</script>'''
    subpage("search.html", "検索結果", body, header="")

    # 部署サイト
    for i, (d, (desc, color)) in enumerate(DEPTS.items()):
        head = f'''<header class="sitehead compact" data-wp="サイト ヘッダー（コンパクト）＋サイト ナビゲーション（水平）"><div class="logo" style="background:{color}">{d[:2]}</div><div><h1>{H(d)}</h1><div class="meta"><span class="label">行内限り</span><span>{H(desc)}</span></div></div><div class="right"><a class="cmd" href="#">{I("star")}フォロー</a></div></header>'''
        nav = f'<nav class="sitenav"><a class="on" href="#">ホーム</a><a href="#">業務案内</a><a href="kitei.html">所管の規程・要領</a><a href="yoshiki.html">様式</a><a href="#">メンバー</a></nav>'
        own = [k for k in KITEI if k[3] == d]
        dnews = [n for n in NEWS if n["dept"] == d] or NEWS[:2]
        dp = [p for p in PEOPLE if p[1] == d] or PEOPLE[:2]
        body = sec("c2",
            [wp("テキスト", txt(f'<h3>{H(d)}について</h3><p>{H(d)}は、{H(desc)}を担当しています。各種お問い合わせは下記の担当者までご連絡ください。</p>')),
             wp("ニュース（リスト／このサイト）", news_list("", dnews), "部からのお知らせ", "news.html")],
            [wp("ユーザー（担当者）", people_wp("", dp), "担当者"),
             wp("強調表示されたコンテンツ（規程集・所管部署=この部）", hc_list([(f, t, f"{u} 改定・{v}", f"doc-{k}.html") for k, t, c, dd, u, v, f in own]) if own else '<p class="note-sp">所管の規程はありません。</p>', "所管の規程・要領", "kitei.html")])
        subpage(f"dept-{i+1:02d}.html", d, body, active="dept", header=head, sitenav=nav)

    # 営業店一覧
    rows = "".join(f'<tr><td class="sub">{a}</td><td>{H(b)}</td><td><span class="pill n">{c}</span></td><td class="nw">{d}</td></tr>' for a, b, c, d in BRANCHES)
    body = f'<div class="wrap-page">{crumbs(("営業店", None))}<div class="pta"><h1>営業店一覧</h1></div>' + wp("リスト（営業店）＋グループ化（地区）", f'<div class="lst"><div class="lbar"><span class="view" style="margin-left:0">{I("filter")}地区別</span></div><table class="grid"><thead><tr><th>店番</th><th>店名</th><th>地区</th><th>電話番号</th></tr></thead><tbody>{rows}</tbody></table></div>') + "</div>"
    subpage("branches.html", "営業店一覧", body, active="branch")

    # コンプライアンス
    body = sec("c2",
        [wp("テキスト", txt("<h3>コンプライアンス</h3><p>法令等遵守は、銀行業務の基盤です。判断に迷ったときは、一人で抱えずに相談してください。</p>")),
         wp("強調表示されたコンテンツ（規程集・所管=コンプライアンス統括部）", hc_list([(f, t, f"{u} 改定・{v}", f"doc-{k}.html") for k, t, c, d, u, v, f in KITEI if d == "コンプライアンス統括部"]), "規程・マニュアル", "kitei.html"),
         wp("クイック リンク（リスト）", ql_list([("shield", "反社会的勢力 照会手続", "照会は所定の画面から", "#"), ("shield", "顧客情報漏えい時の報告手順", "第一報は内線 5199", "#"), ("shield", "利益相反管理方針", "", "#"), ("shield", "インサイダー取引防止", "", "#")]), "手続・方針")],
        [wp("テキスト（セクション背景：淡色）", txt("<h3>内部通報窓口（ヘルプライン）</h3><p>行内窓口：コンプライアンス統括部 内線 5100<br>行外窓口：顧問法律事務所（匿名可）<br>通報者の秘密は守られ、不利益な取扱いはありません。</p>"), extra='style="background:var(--tlr);padding:14px"'),
         wp("イベント（コンパクト）", events_compact("", 5)[0:0] + '<div class="ev"><a href="training.html"><div class="d"><small>12月</small><b>18</b></div><div><h3>AML/CFT 研修（役席者向け）</h3><div class="m">金 14:00〜16:00 · Teams</div></div></a><a href="training.html"><div class="d"><small>12月</small><b>20</b></div><div><h3>AML/CFT 必須研修 受講期限</h3><div class="m">日 · 全行員</div></div></a></div>', "研修の予定", "events.html")])
    subpage("compliance.html", "コンプライアンス", body, active="comp")

    # 研修
    rows = "".join(f'<tr><td>{H(a)}</td><td><span class="pill {"r" if b=="必須" else "n"}">{b}</span></td><td class="nw">{c}</td><td><span class="pill {"g" if d=="修了" else "y"}">{d}</span></td></tr>' for a, b, c, d in TRAININGS)
    body = sec("c2",
        [wp("リスト（研修）ビュー：自分の受講状況", f'<table class="grid"><thead><tr><th>研修名</th><th>区分</th><th>期限</th><th>状況</th></tr></thead><tbody>{rows}</tbody></table>', "わたしの研修"),
         wp("テキスト", txt("<h3>資格取得の支援</h3><p>銀行業務検定、FP 技能検定、証券外務員の受験料を補助しています。申込は人事部サイトから。</p>"))],
        [wp("Viva Learning", dash([("#038387", "learn", "Viva Learning", "", "<b style='font-size:14px;color:var(--n)'>AML/CFT 年次研修</b><br>必須・期限 12/20・所要 40 分", "受講する", sys_href("eラーニング", ""), True)]), "おすすめの研修"),
         wp("ユーザー（問い合わせ先）", people_wp("", [p for p in PEOPLE if p[1] == "人事部"]), "研修の問い合わせ")])
    subpage("training.html", "研修・資格", body, active="train")

    # 福利厚生
    body = sec("c2",
        [wp("テキスト", txt("<h3>福利厚生</h3><p>休暇制度、健康診断、育児・介護の支援制度などをまとめています。</p>")),
         wp("折りたたみ可能なセクション＋テキスト", collapsible("休暇制度", "<p>年次有給休暇、連続休暇（年1回・5営業日）、特別休暇（慶弔・リフレッシュ）があります。</p>", True) + collapsible("健康診断", "<p>定期健康診断は毎年6月に実施します。人間ドックの費用補助があります。</p>") + collapsible("育児・介護", "<p>育児休業、短時間勤務、介護休業の制度があります。詳しくは人事部へ。</p>"), "制度の案内")],
        [wp("クイック リンク（ボタン）", ql_btn([("clock", "勤怠管理で休暇申請", sys_href("勤怠管理", "")), ("heart", "健康相談窓口", "#"), ("doc", "就業規則", "doc-k01.html")], "1fr"), "よく使うリンク"),
         wp("ユーザー（問い合わせ先）", people_wp("", [p for p in PEOPLE if p[1] == "人事部"]), "問い合わせ先")])
    subpage("benefits.html", "福利厚生", body, active="ben")

# ------------------------------------------------------------------ 出力
def write(rel, content):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as fp: fp.write(content)

def main():
    css = open(os.path.join(ROOT, "_src", "sp.css"), encoding="utf-8").read()
    write("assets/portal.css", css); write("pages/assets/portal.css", css)
    for n, fn in HOMES.items():
        write(f"p{n}.html", page(f"ホーム（パターン{n}：{PATTERN_NAMES[n]}） - {PORTAL}", fn("pages/"), P="pages/", home_href=f"p{n}.html", active="home", pattern=n))
    build_subpages()
    print("generated:", sum(len(f) for _, _, f in os.walk(os.path.join(ROOT, "pages"))), "files in pages/")

if __name__ == "__main__":
    main()
