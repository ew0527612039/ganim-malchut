# Generates the city pages, sitemap and robots for ganim.gmalchut.com. Run: python3 _src/build.py
import json, datetime, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://ganim.gmalchut.com"
TODAY = datetime.date.today().isoformat()
CITIES = [
  {"slug": "beit-shemesh", "name": "בית שמש", "in": "בבית שמש",
   "intro": "גני מלכות בבית שמש הם גני ילדות לבנות בחינוך תורני. הבנות לומדות בקבוצות קטנות, עם גננת שמכירה כל אחת מהן, וסדר יום שמתחיל בתפילה ובברכות. ההרשמה לגני הרשת בבית שמש נעשית כאן באתר, ותשובה מגיעה למייל.",
   "maon": False},
  {"slug": "modiin-illit", "name": "מודיעין עילית", "in": "במודיעין עילית",
   "intro": "במודיעין עילית פועלים גני מלכות לבנות בגילאי 3 עד 6, בחינוך תורני ועם יחס אישי. כל משפחה נרשמת באתר, מקבלת קישור אישי לבדיקת מצב הבקשה, והמשרד משבץ לגן המתאים לפי השכונה.",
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
VALUES = [("יראת שמיים", "תפילה, ברכות ופרשת השבוע – כל יום, בשפה של ילדות."),
          ("יחס אישי", "בכל גן מספר בנות מוגבל, והגננת מכירה כל אחת."),
          ("קשר עם הבית", "עדכון קבוע להורים, וטלפון שעונים לו.")]
CSS = """:root{--ink:#0A1322;--mute:#55627A;--paper:#F4F3EE;--berry:#C92A62;--berryL:#FBE4EC;--line:rgba(10,19,34,.10)}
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
@media (max-width:720px){.vals,.ages{grid-template-columns:1fr}.ph{aspect-ratio:4/3;border-radius:20px}}"""
CROWN = '<svg viewBox="0 0 32 24" aria-hidden="true"><path d="M4 18 2.5 6l7.5 6L16 3l6 9 7.5-6L28 18z" fill="currentColor"/></svg>'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rubik:wght@700;800&family=Heebo:wght@400;700&display=swap">'
ICON = '<link rel="icon" type="image/png" href="/img/favicon.png"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png">'
e = html.escape

def page(c):
    url = f"{BASE}/{c['slug']}"
    reg = f"/?city={c['name']}#register"
    title = f"גני ילדים לבנות {c['in']} | גני מלכות – הרשמה מקוונת"
    desc = f"גני מלכות {c['in']}: גני ילדות לבנות בגילאי 3–6 בחינוך תורני, עם יחס אישי וקשר קבוע עם הבית. הרשמה מקוונת לשנת הלימודים – כמה דקות מהטלפון."
    others = [o for o in CITIES if o is not c]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Preschool", "@id": url + "#gan", "name": f"גני מלכות {c['name']}", "url": url, "image": BASE + "/img/room.jpg",
         "description": desc, "areaServed": {"@type": "City", "name": c["name"]},
         "parentOrganization": {"@id": BASE + "/#org"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "גני מלכות", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": f"גנים {c['in']}", "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
    maon = (f'<section><div class="note"><h2>יש לכם גם פעוט?</h2><p>מעונות מלכות פועלים גם {c["in"]}, לגיל 3 חודשים עד 3. ההרשמה למעון נעשית באתר המעונות.</p><a class="btn g" href="https://maonmalchut.com" rel="noopener">לאתר מעונות מלכות</a></div></section>'
            if c["maon"] else
            '<section><div class="note"><h2>מחפשים מעון לפעוט?</h2><p>מעונות מלכות מקבלים פעוטות מגיל 3 חודשים עד 3. ההרשמה למעון נעשית באתר המעונות.</p><a class="btn g" href="https://maonmalchut.com" rel="noopener">לאתר מעונות מלכות</a></div></section>')
    return f"""<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="he_IL"><meta property="og:site_name" content="גני מלכות">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/img/room.jpg">
<meta name="theme-color" content="#F4F3EE">{ICON}{FONTS}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style></head><body>
<header><div class="w"><a class="brand" href="/"><img src="/img/logo-dark.webp" alt="גני מלכות" width="96" height="40" style="display:block;height:40px;width:auto"></a><a class="btn s" href="{reg}">להרשמה</a></div></header>
<main class="w">
<nav class="crumb" aria-label="מיקום"><a href="/">גני מלכות</a> / גנים {e(c['in'])}</nav>
<div class="hero"><h1><span>גני ילדים לבנות</span><br>{e(c['in'])}</h1><p>{e(c['intro'])}</p>
<div class="cta"><a class="btn" href="{reg}">להרשמה לגני {e(c['name'])}</a><a class="btn g" href="/#info">מידע להורים</a></div></div>
<figure class="ph"><img src="/img/corner.jpg" alt="פינת משחק עם מטבחון באחד מגני מלכות" width="1200" height="960" fetchpriority="high"></figure>
<section><h2>מה מחכה לבנות בגן</h2><ul class="vals">{''.join(f'<li><b>{e(h)}</b><span>{e(p)}</span></li>' for h, p in VALUES)}</ul></section>
<section><h2>שלוש שכבות גיל</h2><ul class="ages"><li><em>3</em>טרום טרום חובה</li><li><em>4</em>טרום חובה</li><li><em>5</em>חובה – והכנה לכיתה א׳</li></ul></section>
<section><h2>איך נרשמים לגני מלכות {e(c['in'])}</h2><ol class="steps">
<li>ממלאים באתר את פרטי הילדה, שמות ההורים וטלפון. אפשר מהטלפון.</li>
<li>מגיע מייל עם קישור להשלמת הפרטים: צילום ת.ז. עם ספח, ונספח ד׳ למילוי.</li>
<li>המשרד משבץ לגן המתאים בעיר, לפי השכונה.</li>
<li>אישור השיבוץ נשלח במייל, ובקישור האישי אפשר לבדוק בכל רגע איפה הבקשה עומדת.</li></ol>
<p><a class="btn" href="{reg}">למילוי טופס ההרשמה</a></p></section>
{maon}
<section><h2>שאלות נפוצות</h2>{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)}</section>
<section><h2>גני מלכות בערים נוספות</h2><ul class="cities">{''.join(f'<li><a href="/{o["slug"]}">גנים {e(o["in"])}</a></li>' for o in others)}</ul></section>
</main>
<footer><div class="w">© {datetime.date.today().year} גני מלכות · <a href="https://gmalchut.com">רשת מלכות</a> · <a href="https://maonmalchut.com">מעונות מלכות</a><br>מופעלת על ידי קהילה חינוכית קצות החושן (ע״ר), מס׳ עמותה 580428266 · רח׳ קצות החושן 7, מודיעין עילית · <a href="tel:08-9799009" dir="ltr">08-9799009</a> · <a href="mailto:rishumganim27@gmail.com" dir="ltr">rishumganim27@gmail.com</a></div></footer>
</body></html>
"""

for c in CITIES:
    open(os.path.join(ROOT, c["slug"] + ".html"), "w").write(page(c))
urls = [BASE + "/"] + [f"{BASE}/{c['slug']}" for c in CITIES]
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
print("built", len(CITIES), "city pages")
