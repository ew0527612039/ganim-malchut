# Generates the city pages, sitemap and robots for ganim.gmalchut.com. Run: python3 _src/build.py
import json, datetime, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://ganim.gmalchut.com"
TODAY = datetime.date.today().isoformat()
CITIES = [
  {"slug": "beit-shemesh", "name": "בית שמש", "in": "בבית שמש",
   "intro": "גני מלכות בבית שמש הם גני ילדות לבנות בחינוך חרדי. הבנות לומדות בקבוצות קטנות, עם גננת שמכירה כל אחת מהן, וסדר יום שמתחיל בתפילה ובברכות. ההרשמה לגני הרשת בבית שמש נעשית כאן באתר, ותשובה מגיעה למייל.",
   "maon": False},
  {"slug": "modiin-illit", "name": "מודיעין עילית", "in": "במודיעין עילית",
   "intro": "במודיעין עילית פועלים גני מלכות לבנות בגילאי 3 עד 6, בחינוך חרדי ועם יחס אישי. כל משפחה נרשמת באתר, מקבלת קישור אישי לבדיקת מצב הבקשה, והמשרד משבץ לגן המתאים לפי השכונה.",
   "maon": True},
  {"slug": "ahisamach", "name": "אחיסמך", "in": "באחיסמך",
   "intro": "באחיסמך הרשת מחזיקה גם גני ילדות לבנות וגם מעונות יום לפעוטות. בגני מלכות באחיסמך הבנות עוברות יום מובנה של תפילה, משחק ולמידה, עם קשר שוטף בין הגננת לבית.",
   "maon": True},
]
FAQ = [
  ("לאילו גילאים מיועדים הגנים?", "לבנות בגילאי 3 עד 6: טרום טרום חובה, טרום חובה וחובה. לגיל 3 חודשים עד 3 יש את מעונות מלכות."),
  ("איך נרשמים?", "ממלאים את טופס ההרשמה באתר עם פרטי הילדה וההורים. אחרי השליחה מגיע מייל עם קישור להשלמת הפרטים ולבדיקת מצב הבקשה."),
  ("מתי נדע לאיזה גן שובצנו?", "אחרי השלמת הפרטים המשרד משבץ לגן המתאים ושולח אישור במייל. בכל רגע אפשר לבדוק את מצב הבקשה בקישור האישי."),
]
VALUES = [("צוות מסור", "גננות מסורות ומקצועיות, בהדרכה פדגוגית צמודה."),
          ("התנסות ומשחק", "מרכזי למידה, פינות סוציו־דרמטיות מאובזרות, משחקי תנועה ומשחקים דידקטיים."),
          ("חוויה ושמחה", "פעילות חברתית ענפה: ריתמיקה, מסיבות וחוויות מיוחדות.")]
CSS = """.back{display:inline-flex;align-items:center;gap:6px;white-space:nowrap;min-height:40px;padding:0 14px;margin-inline-start:14px;border-radius:999px;border:1.5px solid var(--line);color:var(--ink);text-decoration:none;font-weight:700;font-size:15px;margin-inline-end:auto}.back:hover{border-color:var(--ink)}.w:has(>.back){gap:12px}
.upd{display:grid;gap:16px;padding:0;list-style:none}.upd li{background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px}.upd .meta{color:var(--mute);font-size:14px;margin-bottom:6px}.upd img{width:100%;max-height:360px;object-fit:cover;border-radius:12px;margin-top:10px}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 16px}.tabs[hidden]{display:none}.tabs button{min-height:44px;padding:0 18px;border-radius:999px;border:1.5px solid var(--line);background:#fff;font:inherit;font-weight:700;cursor:pointer}.tabs button[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.lib{display:grid;gap:12px;padding:0;list-style:none}.lib li{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 16px;display:flex;flex-wrap:wrap;align-items:center;gap:10px 16px}.lib li b{flex:1 1 220px}.lib audio{width:min(320px,100%)}.empty{background:#fff;border:1px dashed var(--line);border-radius:18px;padding:28px;text-align:center;color:var(--mute)}.empty[hidden]{display:none}
:root{--ink:#0A1322;--mute:#55627A;--paper:#F4F3EE;--berry:#C92A62;--berryL:#FBE4EC;--line:rgba(10,19,34,.10)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}body{margin:0;background:var(--paper);color:var(--ink);font-family:Heebo,system-ui,sans-serif;font-size:18px;line-height:1.7}
a{color:var(--berry)}h1,h2,h3{font-family:Rubik,system-ui,sans-serif;line-height:1.15;margin:0}
.w{max-width:960px;margin:0 auto;padding:0 20px}
header{padding:18px 0;border-bottom:1px solid var(--line)}header .w{display:flex;justify-content:space-between;align-items:center;gap:12px}
.brand{display:flex;align-items:center;gap:10px;font-family:Rubik,sans-serif;font-weight:800;font-size:22px;color:var(--ink);text-decoration:none}
.brand i{display:grid;place-items:center;width:36px;height:36px;border-radius:10px;background:var(--ink);color:#FF9BBE}.brand svg{width:20px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 24px;border-radius:999px;background:var(--berry);color:#fff;font-weight:700;text-decoration:none;font-family:Rubik,sans-serif}
.btn.s{min-height:40px;padding:0 18px;background:var(--ink)}.btn.g{background:transparent;color:var(--ink);border:1.5px solid var(--line)}
.btn:focus-visible,a:focus-visible{outline:3px solid var(--berry);outline-offset:3px}
.crumb{font-size:15px;color:var(--mute);margin:28px 0 10px}.crumb a{color:var(--mute)}
.hero{padding:10px 0 48px}.hero h1{font-size:clamp(38px,6vw,64px);font-weight:800}.hero h1 span{background:linear-gradient(100deg,#FFC2D6,#FBD5E2 60%,#FFE3EC) no-repeat 100% 86%/100% .44em}
.hero p{font-size:20px;color:var(--mute);max-width:60ch;margin:18px 0 28px}.cta{display:flex;flex-wrap:wrap;gap:12px}
.ph{margin:0 0 56px;border-radius:28px;overflow:hidden;aspect-ratio:16/8}.ph img{width:100%;height:100%;object-fit:cover;display:block}
section{padding:0 0 56px}section h2{font-size:clamp(28px,3.4vw,38px);font-weight:800;margin-bottom:20px}
.vals{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none}
.vals li{background:#fff;border-radius:22px;padding:24px}.vals b{display:block;font-family:Rubik,sans-serif;font-size:21px;margin-bottom:6px}.vals span{color:var(--mute)}
.ages{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none}
.ages li{background:var(--ink);color:#fff;border-radius:22px;padding:24px}.ages em{display:block;font-style:normal;font-family:Rubik,sans-serif;font-weight:800;font-size:44px;color:#FF9BBE;line-height:1}
ol.steps{margin:0;padding:0 22px 0 0}ol.steps li{margin-bottom:10px}
details{background:#fff;border-radius:18px;padding:16px 22px;margin-bottom:10px}summary{cursor:pointer;font-weight:700;font-family:Rubik,sans-serif;font-size:19px}details p{margin:10px 0 0;color:var(--mute)}
.note{background:var(--berryL);border-radius:22px;padding:22px 24px}
.cities{display:flex;flex-wrap:wrap;gap:10px;padding:0;margin:0;list-style:none}.cities a{display:inline-block;padding:8px 18px;border-radius:999px;border:1.5px solid var(--line);color:var(--ink);text-decoration:none;font-weight:700}
footer{border-top:1px solid var(--line);padding:28px 0 40px;color:var(--mute);font-size:15px}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none}
.cards li{background:#fff;border-radius:22px;padding:22px 24px}.cards b{display:block;font-family:Rubik,sans-serif;font-size:22px}
.cards .role{color:var(--mute);margin:2px 0 12px}.cards a.tel{display:inline-block;font-family:Rubik,sans-serif;font-weight:700;font-size:20px;color:var(--ink);text-decoration:none;border-bottom:2px solid var(--berryL);margin-inline-end:14px}
.cards .tl{display:flex;align-items:baseline;gap:10px;margin-bottom:8px}.cards small{color:var(--mute);font-size:15px}.line{background:var(--ink);color:#fff;border-radius:22px;padding:22px 24px;display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;justify-content:space-between}.line a{color:#fff;font-family:Rubik,sans-serif;font-weight:800;font-size:24px;text-decoration:none}
.quotes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none}
.quotes li{background:#fff;border-radius:22px;padding:24px 26px;position:relative}.quotes p{margin:0;font-size:19px}.quotes cite{display:block;margin-top:12px;font-style:normal;font-weight:700;color:var(--berry)}
.empty{background:#fff;border-radius:22px;padding:28px;color:var(--mute)}
@media (max-width:700px){.cards,.quotes{grid-template-columns:1fr}}
.fm{background:#fff;border-radius:22px;padding:24px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 16px}
.fm label{display:block;font-weight:700;font-size:16px}.fm label>input,.fm label>select,.fm label>textarea{display:block;margin-top:6px}.fm label>small{display:block;margin-top:4px}.fm .full{grid-column:1/-1}
.fm input,.fm select,.fm textarea{font:inherit;font-weight:400;font-size:17px;padding:12px 14px;border:1.5px solid var(--line);border-radius:14px;background:#fff;color:var(--ink);width:100%;box-sizing:border-box}
.fm textarea{min-height:110px;resize:vertical}.fm input:focus,.fm select:focus,.fm textarea:focus{outline:3px solid var(--berryL);border-color:var(--berry)}
.fm .req{color:var(--berry)}.fm .chk{display:flex;align-items:flex-start;gap:10px;font-weight:400}.fm .chk input{display:inline-block;width:auto;margin-top:5px}
.fm .msg{grid-column:1/-1;min-height:1.4em;font-weight:700}.fm .msg.bad{color:#b42318}.fm .msg.ok{color:#067647}
.fm button{grid-column:1/-1;justify-self:start;border:0;cursor:pointer}.fm button[disabled]{opacity:.6;cursor:wait}
.done{background:#fff;border-radius:22px;padding:28px;font-size:19px}
@media (max-width:700px){.fm{grid-template-columns:1fr}}


@media (max-width:720px){.vals,.ages{grid-template-columns:1fr}.ph{aspect-ratio:4/3;border-radius:20px}}"""
CROWN = '<svg viewBox="0 0 32 24" aria-hidden="true"><path d="M4 18 2.5 6l7.5 6L16 3l6 9 7.5-6L28 18z" fill="currentColor"/></svg>'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rubik:wght@700;800&family=Heebo:wght@400;700&display=swap">'
ICON = '<link rel="icon" type="image/png" href="/img/favicon.png"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png">'
e = html.escape

MAILFIX = '\n<!-- mailfix -->\n' + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mailfix.html'), encoding='utf-8').read().strip()
FOOTER_T = '<footer><div class="w">© {year} גני מלכות · <a href="https://gmalchut.com" target="_blank" rel="noopener">רשת מלכות</a> · <a href="https://maonmalchut.com" target="_blank" rel="noopener">מעונות מלכות</a><br>מופעלת על ידי קהילה חינוכית קצות החושן (ע״ר), מס׳ עמותה 580428266 · רח׳ קצות החושן 7, מודיעין עילית · <a href="tel:08-9799009" dir="ltr">08-9799009</a> · <a href="mailto:rishumganim27@gmail.com" dir="ltr">rishumganim27@gmail.com</a></div></footer>'

XLINK = '<script>/* קישורים בין אתרי הרשת נפתחים בכרטיסייה חדשה */document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href]");if(!a||e.defaultPrevented||e.button!==0||e.metaKey||e.ctrlKey||e.shiftKey)return;var u;try{u=new URL(a.href,location.href)}catch(x){return}if(u.host!==location.host&&/(^|\\.)(maonmalchut\\.com|gmalchut\\.com|kal-gan\\.online)$/.test(u.hostname)){e.preventDefault();window.open(u.href,"_blank","noopener")}},true);</script>'

def footer():
    return FOOTER_T.replace("{year}", str(datetime.date.today().year)).replace("</div></footer>", ' · <a href="/phones">טלפונים חשובים</a> · <a href="/reviews">הורים מספרים</a> · <a href="/updates">עדכונים מהגנים</a> · <a href="/corner">פינת הבנות וההורים</a> · <a href="/jobs">הצטרפי לצוות גני מלכות</a></div></footer>') + MAILFIX

def page(c):
    FOOTER = footer()
    url = f"{BASE}/{c['slug']}"
    reg = f"/?city={c['name']}#register"
    title = f"גני ילדים לבנות {c['in']} | גני מלכות – הרשמה מקוונת"
    desc = f"גני מלכות {c['in']}: גני ילדות לבנות בגילאי 3–6 בחינוך חרדי, עם יחס אישי וקשר קבוע עם הבית. הרשמה מקוונת לשנת הלימודים – כמה דקות מהטלפון."
    others = [o for o in CITIES if o is not c]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Preschool", "@id": url + "#gan", "name": f"גני מלכות {c['name']}", "url": url, "image": BASE + "/img/room.jpg",
         "description": desc, "areaServed": {"@type": "City", "name": c["name"]},
         "parentOrganization": {"@id": BASE + "/#org"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "גני מלכות", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": f"גנים {c['in']}", "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
    maon = (f'<section><div class="note"><h2>יש במשפחה גם פעוט?</h2><p>מעונות מלכות פועלים גם {c["in"]}, לגיל 3 חודשים עד 3. ההרשמה למעון נעשית באתר המעונות.</p><a class="btn g" href="https://maonmalchut.com" target="_blank" rel="noopener">לאתר מעונות מלכות</a></div></section>'
            if c["maon"] else
            '<section><div class="note"><h2>מחפשים מעון לפעוט?</h2><p>מעונות מלכות מקבלים פעוטות מגיל 3 חודשים עד 3. ההרשמה למעון נעשית באתר המעונות.</p><a class="btn g" href="https://maonmalchut.com" target="_blank" rel="noopener">לאתר מעונות מלכות</a></div></section>')
    return f"""<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="he_IL"><meta property="og:site_name" content="גני מלכות">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/img/room.jpg">
<meta name="theme-color" content="#F4F3EE">{ICON}{FONTS}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style></head><body>
<header><div class="w"><a class="brand" href="/"><img src="/img/logo-dark.webp" alt="גני מלכות" width="96" height="40" style="display:block;height:40px;width:auto"></a><a class="back" href="/" onclick="try{{var r=document.referrer&&new URL(document.referrer);if(r&&/(^|\\.)(gmalchut\\.com|kal-gan\\.online|maonmalchut\\.com)$/.test(r.hostname)&&history.length>1){{history.back();return false}}}}catch(x){{}}">→ חזרה לאתר</a><a class="btn s" href="{reg}">להרשמה</a></div></header>
<main class="w">
<nav class="crumb" aria-label="מיקום"><a href="/">גני מלכות</a> / גנים {e(c['in'])}</nav>
<div class="hero"><h1><span>גני ילדים לבנות</span><br>{e(c['in'])}</h1><p>{e(c['intro'])}</p>
<div class="cta"><a class="btn" href="{reg}">להרשמה לגני {e(c['name'])}</a><a class="btn g" href="/#info">מידע להורים</a></div></div>
<figure class="ph"><img src="/img/corner.jpg" alt="פינת משחק עם מטבחון באחד מגני מלכות" width="1200" height="960" fetchpriority="high"></figure>
<section><h2>מה מחכה לבנות בגן</h2><ul class="vals">{''.join(f'<li><b>{e(h)}</b><span>{e(p)}</span></li>' for h, p in VALUES)}</ul></section>
<section><h2>שלוש שכבות גיל</h2><ul class="ages"><li><em>3</em>טרום טרום חובה</li><li><em>4</em>טרום חובה</li><li><em>5</em>חובה – והכנה לכיתה א׳</li></ul></section>
<section><h2>איך נרשמים לגני מלכות {e(c['in'])}</h2><ol class="steps">
<li>ממלאים באתר את פרטי הילדה ופרטי ההורים, ומצרפים צילום תעודת זהות עם ספח. אפשר מהטלפון.</li>
<li>מגיע מייל עם קישור לטופס קצר להשלמת הפרטים, ונספח ד׳ למילוי.</li>
<li>המשרד משבץ לגן המתאים בעיר, לפי השכונה.</li>
<li>אישור השיבוץ נשלח במייל, ובקישור האישי אפשר לבדוק בכל רגע איפה הבקשה עומדת.</li></ol>
<p><a class="btn" href="{reg}">למילוי טופס ההרשמה</a></p></section>
{maon}
<section><h2>שאלות נפוצות</h2>{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)}</section>
<section><h2>גני מלכות בערים נוספות</h2><ul class="cities">{''.join(f'<li><a href="/{o["slug"]}">גנים {e(o["in"])}</a></li>' for o in others)}</ul></section>
</main>
{FOOTER}{XLINK}
</body></html>
"""


SEND = '<script>window.KG_API="https://script.google.com/macros/s/AKfycbx1S1OEbhTtgp_j4PyiEPCTwTtD25FZUO8pmNYHj9z1ZbzAt_0_uW-UImWbz9hH1_UVCg/exec";\nwindow.sendSite=function(payload){return fetch(window.KG_API,{method:"POST",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify({rpc:"siteMsg",args:[payload]})}).then(function(r){return r.text()}).then(function(x){var j={};try{j=JSON.parse(x)}catch(e){throw new Error("off")}if(j.err==="unknown")throw new Error("off");if(j.err)throw new Error(j.err);return j.ok})};\nwindow.b64file=function(f){return new Promise(function(res,rej){var r=new FileReader();r.onload=function(){res(String(r.result).split(",")[1])};r.onerror=rej;r.readAsDataURL(f)})};</script>'


def shell(slug, title, desc, crumb, body, script="", noindex=False):
    url = f"{BASE}/{slug}"
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "גני מלכות", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]}
    return f"""<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="he_IL"><meta property="og:site_name" content="גני מלכות">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/img/room.jpg">
<meta name="theme-color" content="#F4F3EE">{ICON}{FONTS}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{'<meta name="robots" content="noindex,follow">' if noindex else ""}<style>{CSS}</style></head><body>
<header><div class="w"><a class="brand" href="/"><img src="/img/logo-dark.webp" alt="גני מלכות" width="96" height="40" style="display:block;height:40px;width:auto"></a><a class="back" href="/" onclick="try{{var r=document.referrer&&new URL(document.referrer);if(r&&/(^|\\.)(gmalchut\\.com|kal-gan\\.online|maonmalchut\\.com)$/.test(r.hostname)&&history.length>1){{history.back();return false}}}}catch(x){{}}">→ חזרה לאתר</a><a class="btn s" href="/#register">להרשמה</a></div></header>
<main class="w">
<nav class="crumb" aria-label="מיקום"><a href="/">גני מלכות</a> / {e(crumb)}</nav>
{body}
</main>
{footer()}{script}{XLINK}
</body></html>
"""

PHONES = [  # שם, תפקיד, [(טלפון להצגה, טלפון לחיוג, הערה)], מייל
    ("גילה מלכובסקי", "מנהלת הרשת", [("052-7631213", "0527631213", "")], "g9799009@gmail.com"),
    ("מילכה וייס", "מנהלת משרד", [("08-9790742", "089790742", "")], ""),
    ("אסתי ספטימוס", "רישום ופניות הציבור", [("08-9743041", "089743041", ""), ("08-9799552", "089799552", "")], "rishumganim27@gmail.com"),
    ("אתי אלבוים", "אחראית מיפויים, שילוב, השמה ושיח", [("052-5321174", "0525321174", "")], ""),
    ("מלכי גלינסקי", "אחראית מיפוי – בית שמש", [("050-4143950", "0504143950", "")], ""),
    ("אביגיל קלאנג", "מפקחת – בית שמש", [], "avklang@gmail.com"),
]

def phones_page():
    cards = []
    for n, role, tels, mail in PHONES:
        t = "".join(f'<div class="tl"><a class="tel" href="tel:{d}" dir="ltr">{e(v)}</a>' + (f'<small>{e(x)}</small>' if x else "") + '</div>' for v, d, x in tels)
        m = f'<div><a href="mailto:{mail}" dir="ltr">{mail}</a></div>' if mail else ""
        cards.append(f'<li><b>{e(n)}</b><div class="role">{e(role)}</div>{t}{m}</li>')
    body = f"""<div class="hero"><h1><span>טלפונים חשובים</span><br>יש עם מי לדבר</h1><p>המשרד זמין לכל שאלה: רישום, שיבוץ, הנהלת חשבונות ועוד.</p></div>
<section><ul class="cards">{''.join(cards)}</ul></section>
<section><div class="line"><span>מרכזייה</span><a href="tel:089799009" dir="ltr">08-9799009</a></div></section>
<section><div class="line"><span>קו ההודעות של הרשת</span><a href="tel:023132532" dir="ltr">02-3132532</a></div></section>"""
    return shell("phones", "טלפונים חשובים | גני מלכות", "טלפונים חשובים בגני מלכות: הנהלת הרשת, המשרד, רישום ופניות הציבור, מיפוי ופיקוח, המרכזייה וקו ההודעות.", "טלפונים חשובים", body)


def updates_page():
    body = """<div class="hero"><h1><span>עדכונים מהגנים</span><br>מה חדש אצלנו</h1><p>חגים, פעילויות ואירועים מהגנים של הרשת.</p></div>
<section><div class="tabs" id="cityTabs" role="group" aria-label="סינון לפי עיר"></div><ul class="upd" id="upd"></ul><div class="empty" id="updEmpty" hidden>בקרוב יעלו כאן עדכונים מהגנים.</div></section>"""
    script = """<script>(async function(){var e=function(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})};var P=null;try{P=(await (await fetch("https://script.google.com/macros/s/AKfycbx1S1OEbhTtgp_j4PyiEPCTwTtD25FZUO8pmNYHj9z1ZbzAt_0_uW-UImWbz9hH1_UVCg/exec",{method:"POST",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify({rpc:"sitePub",args:["ganim"]})})).json()).ok}catch(x){}var d={items:(P&&P.updates)||[]};if(!d.items.length){try{d=await (await fetch("/data/updates.json",{cache:"no-store"})).json()}catch(x){}}
var items=(d.items||[]).filter(function(i){return i&&i.title&&i.hidden!==true}).sort(function(a,b){return String(b.date).localeCompare(String(a.date))});
var cities=["הכל"].concat(items.map(function(i){return i.city}).filter(function(c,k,a){return c&&a.indexOf(c)===k}));var cur="הכל";
function fmt(s){try{return new Date(s).toLocaleDateString("he-IL",{day:"numeric",month:"long",year:"numeric"})}catch(x){return s}}
function draw(){var l=items.filter(function(i){return cur==="הכל"||i.city===cur});document.getElementById("updEmpty").hidden=l.length>0;
document.getElementById("upd").innerHTML=l.map(function(i){return '<li><div class="meta">'+e(fmt(i.date))+(i.city?" · "+e(i.city):"")+(i.garden?" · "+e(i.garden):"")+'</div><h2 style="margin:0 0 6px;font-size:21px">'+e(i.title)+'</h2>'+(i.text?'<p style="margin:0;white-space:pre-line">'+e(i.text)+'</p>':"")+(i.image?'<img src="'+e(i.image)+'" alt="'+e(i.image_alt||i.title)+'" loading="lazy">':"")+(i.link?'<p style="margin:10px 0 0"><a href="'+e(i.link)+'">לפרטים נוספים</a></p>':"")+'</li>'}).join("");
var t=document.getElementById("cityTabs");t.hidden=cities.length<3;t.innerHTML=cities.map(function(c){return '<button type="button" aria-pressed="'+(c===cur)+'" data-c="'+e(c)+'">'+e(c)+'</button>'}).join("");t.querySelectorAll("button").forEach(function(b){b.onclick=function(){cur=b.dataset.c;draw()}})}
draw()})();</script>"""
    return shell("updates", "עדכונים מהגנים | גני מלכות", "עדכונים, חגים ופעילויות מהגנים של רשת גני מלכות.", "עדכונים מהגנים", body, script, noindex=True)


def corner_page():
    body = """<div class="hero"><h1><span>פינת הבנות וההורים</span><br>שירים, דפים וקבצים</h1><p>שירי הגן, דפי צביעה ומידע שימושי, לשמוע ולהוריד בבית.</p></div>
<section><div class="tabs" id="aud" role="group" aria-label="למי"><button type="button" aria-pressed="true" data-a="girls">לבנות</button><button type="button" aria-pressed="false" data-a="parents">להורים</button></div><div id="lib"></div><div class="empty" id="libEmpty" hidden>בקרוב יעלו כאן שירים וקבצים.</div></section>"""
    script = """<script>(async function(){var e=function(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})};var P=null;try{P=(await (await fetch("https://script.google.com/macros/s/AKfycbx1S1OEbhTtgp_j4PyiEPCTwTtD25FZUO8pmNYHj9z1ZbzAt_0_uW-UImWbz9hH1_UVCg/exec",{method:"POST",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify({rpc:"sitePub",args:["ganim"]})})).json()).ok}catch(x){}var d=(P&&P.corner)||{sections:[]};if(!(d.sections||[]).some(function(s){return (s.items||[]).length})){try{d=await (await fetch("/data/corner.json",{cache:"no-store"})).json()}catch(x){}}
var aud="girls";function item(i){var f=e(i.file||i.url||"");var a=i.type==="audio"?'<audio controls preload="none" src="'+f+'"></audio>':i.type==="video"?'<a class="btn s" href="'+f+'">לצפייה</a>':i.type==="link"?'<a class="btn s" href="'+f+'" target="_blank" rel="noopener">פתיחה</a>':i.type==="image"?'<a href="'+f+'" target="_blank" rel="noopener"><img src="'+f+'" alt="'+e(i.title)+'" loading="lazy" style="width:96px;height:72px;object-fit:cover;border-radius:10px"></a>':'<a class="btn s" href="'+f+'" download>הורדה</a>';return '<li><b>'+e(i.title)+(i.note?'<br><small style="font-weight:400;color:var(--mute)">'+e(i.note)+'</small>':"")+'</b>'+a+'</li>'}
function draw(){var secs=(d.sections||[]).filter(function(s){return s&&(s.for||"girls")===aud}).map(function(s){var it=(s.items||[]).filter(function(i){return i&&i.title&&(i.file||i.url)&&i.hidden!==true});return it.length?'<h2 style="font-size:22px;margin:22px 0 10px">'+e(s.title)+'</h2><ul class="lib">'+it.map(item).join("")+'</ul>':""}).join("");
document.getElementById("lib").innerHTML=secs;document.getElementById("libEmpty").hidden=!!secs}
document.querySelectorAll("#aud button").forEach(function(b){b.onclick=function(){aud=b.dataset.a;document.querySelectorAll("#aud button").forEach(function(x){x.setAttribute("aria-pressed",x===b)});draw()}});draw()})();</script>"""
    return shell("corner", "פינת הבנות וההורים | גני מלכות", "שירי הגן, דפים להורדה ומידע להורים בגני מלכות.", "פינת הבנות וההורים", body, script, noindex=True)


def jobs_page():
    body = """<div class="hero"><h1><span>מעוניינת להצטרף לצוות המנצח שלנו?</span><br>בואי לגדול איתנו בגני מלכות</h1><p>גננת? סייעת? ממלאת מקום? נשמח להכיר אותך!<br>מלאי את הפרטים וצרפי קורות חיים.<br>כל פנייה נבדקת אישית, והמשרד יחזור אלייך בהקדם.</p></div>
<section><form class="fm" id="jobForm" novalidate>
<label>שם מלא <span class="req">*</span><input name="name" autocomplete="name" required></label>
<label>טלפון <span class="req">*</span><input name="phone" type="tel" inputmode="tel" dir="ltr" autocomplete="tel" required></label>
<label>מייל<input name="email" type="email" dir="ltr" autocomplete="email"></label>
<label>עיר מגורים <span class="req">*</span><input name="city" autocomplete="address-level2" required></label>
<label>תפקיד מבוקש <span class="req">*</span><select name="role" required><option value="">בחירה…</option><option>גננת</option><option>סייעת</option><option>סייעת שנייה</option><option>ממלאת מקום</option><option>אחר</option></select></label>
<label>אזור מועדף<select name="area"><option value="">ללא העדפה</option><option>בית שמש</option><option>מודיעין עילית</option><option>אחיסמך</option></select></label>
<label class="full">ניסיון והשכלה<textarea name="about" placeholder="מקום לימודים, תעודות, ניסיון קודם בגנים"></textarea></label>
<label class="full">קורות חיים <span class="req">*</span><input name="file" type="file" accept=".pdf,.doc,.docx,image/*" required><small style="font-weight:400;color:var(--mute)">PDF, Word או תמונה · עד 5MB</small></label>
<div class="msg" id="jobMsg" role="alert"></div>
<button class="btn" type="submit">שליחת הפרטים</button>
</form><div class="done" id="jobDone" hidden>הפרטים התקבלו – תודה! המשרד יחזור אלייך בהקדם.</div></section>"""
    script = SEND + r"""<script>(function(){var f=document.getElementById("jobForm"),m=document.getElementById("jobMsg");f.addEventListener("submit",async function(ev){ev.preventDefault();m.className="msg";var d=new FormData(f),fl=d.get("file"),err="";
if(!String(d.get("name")).trim())err="נא למלא שם מלא";else if(!/^0\d{8,9}$/.test(String(d.get("phone")).replace(/\D/g,"")))err="מספר הטלפון אינו תקין";else if(!String(d.get("city")).trim())err="נא למלא עיר מגורים";else if(!d.get("role"))err="נא לבחור תפקיד";else if(!fl||!fl.size)err="נא לצרף קורות חיים";else if(fl.size>5*1024*1024)err="הקובץ גדול מדי (עד 5MB)";
if(err){m.textContent=err;m.classList.add("bad");return}var b=f.querySelector("button");b.disabled=true;m.textContent="שולחים…";
try{await sendSite({kind:"job",name:d.get("name"),phone:d.get("phone"),email:d.get("email"),city:d.get("city"),role:d.get("role"),area:d.get("area"),about:d.get("about"),file:{name:fl.name,mime:fl.type||"application/octet-stream",b64:await b64file(fl)}});f.hidden=true;document.getElementById("jobDone").hidden=false}
catch(x){b.disabled=false;m.classList.add("bad");m.innerHTML=x.message==="off"||x.message==="Failed to fetch"?'כרגע אפשר לשלוח קורות חיים במייל: <a href="mailto:g9799009@gmail.com?subject=קורות חיים" dir="ltr">g9799009@gmail.com</a>':x.message}})})();</script>"""
    return shell("jobs", "דרושות לגני מלכות – גננות וסייעות | גני מלכות", "מחפשות עבודה בגן? גני מלכות מגייסים גננות, סייעות וממלאות מקום בבית שמש, מודיעין עילית ואחיסמך. שולחים פרטים וקורות חיים באתר.", "מחפשות עבודה", body, script)

def reviews_page():
    body = """<div class="hero"><h1><span>הורים מספרים</span><br>על גני מלכות</h1><p>מה אומרים ההורים שהבנות שלהם כבר בגנים שלנו.</p></div>
<section><ul class="quotes" id="quotes"></ul><div class="empty" id="qEmpty" hidden>חוות הדעת של ההורים יעלו כאן בקרוב.</div></section>
<section><h2>רוצים לספר גם?</h2><form class="fm" id="revForm" novalidate>
<label>שם (כפי שיופיע באתר) <span class="req">*</span><input name="name" placeholder="למשל: משפחת כהן"></label>
<label>גן / עיר<input name="place" placeholder="למשל: בית שמש"></label>
<label class="full">חוות הדעת <span class="req">*</span><textarea name="text"></textarea></label>
<label>טלפון (לא יפורסם)<input name="phone" type="tel" inputmode="tel" dir="ltr"></label>
<label>מייל (לא יפורסם)<input name="email" type="email" dir="ltr"></label>
<label class="full chk"><input type="checkbox" name="consent" value="1"> מאשרים לפרסם את חוות הדעת באתר עם השם שכתבנו</label>
<div class="msg" id="revMsg" role="alert"></div><button class="btn" type="submit">שליחה</button></form>
<div class="done" id="revDone" hidden>תודה רבה! חוות הדעת התקבלה, ותעלה לאתר אחרי אישור המשרד.</div></section>
<section><p><a class="btn" href="/#register">להרשמה לשנת הלימודים</a></p></section>"""
    script = """<script>window.KG_API="https://script.google.com/macros/s/AKfycbx1S1OEbhTtgp_j4PyiEPCTwTtD25FZUO8pmNYHj9z1ZbzAt_0_uW-UImWbz9hH1_UVCg/exec";
(function(){var ul=document.getElementById("quotes"),em=document.getElementById("qEmpty"),esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})};
fetch(window.KG_API,{method:"POST",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify({rpc:"regInfo",args:[]})}).then(function(r){return r.text()}).then(function(x){var o=JSON.parse(x).ok||{},t=((o.texts||{}).reviews||"").split(/\\n+/).map(function(l){return l.split("|").map(function(v){return v.trim()})}).filter(function(q){return q[0]});
if(!t.length){em.hidden=false;return}ul.innerHTML=t.map(function(q){return"<li><p>״"+esc(q[0])+"״</p>"+(q[1]?"<cite>"+esc(q[1])+"</cite>":"")+"</li>"}).join("")}).catch(function(){em.hidden=false})})();</script>"""
    script = SEND + script + r"""<script>(function(){var f=document.getElementById("revForm"),m=document.getElementById("revMsg");f.addEventListener("submit",async function(ev){ev.preventDefault();m.className="msg";var d=new FormData(f),err="";if(!String(d.get("name")).trim())err="נא למלא שם";else if(String(d.get("text")).trim().length<10)err="נא לכתוב כמה מילים";if(err){m.textContent=err;m.classList.add("bad");return}var b=f.querySelector("button");b.disabled=true;m.textContent="שולחים…";
try{await sendSite({kind:"review",name:d.get("name"),place:d.get("place"),text:d.get("text"),phone:d.get("phone"),email:d.get("email"),consent:!!d.get("consent")});f.hidden=true;document.getElementById("revDone").hidden=false}catch(x){b.disabled=false;m.classList.add("bad");m.innerHTML=x.message==="off"||x.message==="Failed to fetch"?'כרגע אפשר לשלוח את חוות הדעת במייל: <a href="mailto:rishumganim27@gmail.com?subject=חוות דעת" dir="ltr">rishumganim27@gmail.com</a>':x.message}})})();</script>"""
    return shell("reviews", "הורים מספרים | גני מלכות", "חוות דעת של הורים על גני מלכות – גני ילדות לבנות בחינוך חרדי בבית שמש, מודיעין עילית ואחיסמך.", "הורים מספרים", body, script)

for c in CITIES:
    open(os.path.join(ROOT, c["slug"] + ".html"), "w").write(page(c))
open(os.path.join(ROOT, "phones.html"), "w").write(phones_page())
open(os.path.join(ROOT, "reviews.html"), "w").write(reviews_page())
open(os.path.join(ROOT, "jobs.html"), "w").write(jobs_page())
open(os.path.join(ROOT, "updates.html"), "w").write(updates_page())
open(os.path.join(ROOT, "corner.html"), "w").write(corner_page())
urls = [BASE + "/"] + [f"{BASE}/{c['slug']}" for c in CITIES] + [BASE + "/phones", BASE + "/reviews", BASE + "/jobs"]
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
print("built", len(CITIES), "city pages")
