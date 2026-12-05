"""Build fresh/straight-stairlifts.html from fresh/index.html (styles, header, trust, contact, footer) + product_body.html."""
import re, sys, pathlib
D = pathlib.Path(sys.argv[1])
idx = (D / 'fresh/index.html').read_text()
body = (D / 'build/product_body.html').read_text()

style = idx[idx.index('<style>') + 7: idx.index('</style>')]
header = idx[idx.index('<header>'): idx.index('</header>') + 9]
ti = idx.index('<div class="trust">'); trust = idx[ti: idx.index('\n</div></div>', ti) + 13]
contact = idx[idx.index('<section class="band contact-band"'): idx.index('<footer>')]
footer = idx[idx.index('<footer>'): idx.index('</footer>') + 9]
ri = idx.index('<section class="band revs"'); revsec = idx[ri: idx.index('</div></section>', ri) + 16].replace(' id="about"', '')
rvjs = idx[idx.index("const rvs=document.getElementById('rvs');"): idx.index("const tel=document.getElementById('tel')")]
callbar = re.search(r'<div class="callbar">.*?</div>', idx).group(0)

def homelinks(s):
    # on the product page, section anchors that live on the homepage point back to it
    return re.sub(r'href="#(?!contact\b)', 'href="./#', s)

header = homelinks(header).replace('href="./#top"', 'href="./"')
footer = homelinks(footer).replace('href="./#top"', 'href="./"')
i = body.index('<div class="trust">'); j = body.index('<section class="band" id="models">')
body = body[:i] + trust + '\n\n' + body[j:]
ri = body.index('<section class="band revs">'); rj = body.index('</div></section>', ri) + 16
body = body[:ri] + revsec + body[rj:]

contact = contact.replace('<h2>Book your free home survey</h2>', '<h2>Book your free stairlift survey</h2>')
contact = contact.replace('<option>A new or reconditioned stairlift</option>', '<option selected>A new or reconditioned stairlift</option>')

css = r'''
/* product page */
.crumbs{padding-block:14px 0;font-size:14px;color:var(--soft)}
.crumbs .wrap{display:flex;flex-wrap:wrap;gap:6px 8px}
.crumbs a{color:var(--gd);text-decoration:none;font-weight:600}.crumbs a:hover{text-decoration:underline}
.crumbs b{color:var(--ink);font-weight:600}
.phero{padding-top:28px}
.phero .wrap{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:48px;align-items:center}
.kick{font-weight:700;color:var(--gd);font-size:15px;letter-spacing:.04em;text-transform:uppercase;margin-bottom:12px}
.phero h1{font-size:clamp(34px,4vw,54px)}
.phero .lead{margin:18px 0 24px}
.pbox{display:grid;grid-template-columns:1fr 1fr;gap:4px 24px;background:var(--tint);border:1px solid var(--line);border-radius:16px;padding:18px 22px;margin-bottom:24px;max-width:520px}
.pbox div{display:flex;flex-direction:column}
.pbox span{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--soft)}
.pbox b{font-size:34px;font-weight:800;color:var(--gd);line-height:1.1;white-space:nowrap;letter-spacing:-.02em}
.pbox b small{font-size:14px;font-weight:600;color:var(--soft);margin-right:5px;letter-spacing:0}
.pbox em{font-style:normal;font-size:13px;color:var(--soft)}
.pbox p{grid-column:1/-1;font-size:14px;color:var(--soft);border-top:1px solid var(--line);padding-top:10px;margin-top:10px}
.phph{margin:0;position:relative}
.phph .gp{aspect-ratio:4/5;max-height:640px;width:100%}
.models{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:36px}
.model{border:1px solid var(--line);border-radius:18px;overflow:hidden;display:flex;flex-direction:column;background:#fff}
.model .gp{border-radius:0;aspect-ratio:4/4.2}
.model .mb{padding:22px;display:flex;flex-direction:column;gap:10px;flex:1}
.model p{color:var(--soft);font-size:16px}
.model .btn{margin-top:auto;min-height:46px;font-size:15px}
.ticks{list-style:none;padding:0;margin:4px 0 10px;display:grid;gap:8px;font-size:15.5px}
.ticks li{display:flex;gap:10px;line-height:1.4}
.ticks li::before{content:"";flex:none;width:20px;height:20px;margin-top:1px;border-radius:50%;background:var(--tint) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 18 18'%3E%3Cpath d='M5 9.5l2.6 2.5L13 6.5' fill='none' stroke='%230b7f41' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/20px no-repeat}
.tintband{background:var(--tint)}
.tintband .ticks li::before{background-color:#fff}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:32px}
.ccol{background:#fff;border:1px solid var(--line);border-radius:18px;padding:26px}
.cp{font-size:34px;font-weight:800;color:var(--gd);margin:8px 0 12px;letter-spacing:-.02em;line-height:1.1}
.cp small{font-size:14px;font-weight:600;color:var(--soft);margin-right:5px;letter-spacing:0}
.cp em{font-style:normal;font-size:14px;font-weight:600;color:var(--soft);letter-spacing:0}
.cnote{margin-top:18px;color:var(--soft)}
.tintband .vatbox{background:#fff}
.gal.g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.after{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,520px);gap:48px;align-items:center}
.after .more{display:inline-block;margin-top:18px}
.minip{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.minip div{border:1px solid var(--line);border-radius:14px;padding:18px;display:flex;flex-direction:column;gap:2px}
.minip div.best{border:2px solid var(--g)}
.minip span{font-weight:700}
.minip b{font-size:32px;font-weight:800;letter-spacing:-.02em;line-height:1.1}
.minip small{font-size:13px;color:var(--soft)}
.rv.rv2{grid-template-columns:repeat(2,minmax(0,1fr))}
.faqwrap{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:48px;align-items:start}
.faqs{display:grid;gap:10px}
.faqs details{border:1px solid var(--line);border-radius:14px;padding:0 20px;background:#fff}
.faqs summary{cursor:pointer;font-weight:700;font-size:18px;padding:18px 0;list-style:none;display:flex;justify-content:space-between;gap:16px}
.faqs summary::-webkit-details-marker{display:none}
.faqs summary::after{content:"+";font-size:24px;line-height:1;color:var(--g);flex:none}
.faqs details[open] summary::after{content:"–"}
.faqs details p{padding:0 0 18px;color:var(--soft)}
@media(max-width:900px){
.phero .wrap,.after,.faqwrap{grid-template-columns:minmax(0,1fr);gap:28px}
.phph{order:-1}.phph .gp{aspect-ratio:4/3}
.models{grid-template-columns:minmax(0,1fr)}
.model{flex-direction:row}.model .gp{width:42%;flex:none;aspect-ratio:auto;min-height:100%}
.gal.g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.rv.rv2{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){
.cmp{grid-template-columns:minmax(0,1fr)}
.model{flex-direction:column}.model .gp{width:100%;aspect-ratio:4/3;min-height:0}
.pbox b,.cp{font-size:28px}.pbox{padding:16px}
.gal.g3{grid-template-columns:repeat(2,minmax(0,1fr))}.gal.g3 figure:last-child{display:none}
.minip b{font-size:24px}.minip div{padding:14px}
.faqs summary{font-size:17px}}
'''

js = r'''<script>
{
const bg=document.getElementById('bg'),mob=document.getElementById('mob');
bg.onclick=()=>{const o=mob.classList.toggle('open');bg.setAttribute('aria-expanded',o);};
const hd=document.querySelector('header'),setH=()=>document.documentElement.style.setProperty('--hh',hd.offsetHeight+'px');setH();new ResizeObserver(setH).observe(hd);
mob.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{mob.classList.remove('open');bg.setAttribute('aria-expanded','false');setH();}));
'''+rvjs+r'''const tel=document.getElementById('tel'),em=document.getElementById('em'),pref=document.getElementById('pref'),emL=em.closest('label'),telL=tel.closest('label');
const syncPref=()=>{const byEmail=pref.value==='email';em.required=byEmail;tel.required=!byEmail;emL.dataset.req=byEmail;telL.dataset.req=!byEmail;};pref.addEventListener('change',syncPref);syncPref();
const ms=document.getElementById('ms');
document.querySelectorAll('[data-model]').forEach(a=>a.addEventListener('click',()=>{ms.value='I’m interested in the '+a.dataset.model+'.';}));
document.getElementById('f').addEventListener('submit',e=>{e.preventDefault();document.getElementById('ok').hidden=false;});
}
</script>'''

out = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Straight Stairlifts</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{style}{css}</style>
</head>
<body>
{header}

{body}
{contact}{footer}

{callbar}
{js}
</body>
</html>
'''
(D / 'fresh/straight-stairlifts.html').write_text(out)
print(len(out))
