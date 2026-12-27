from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
class Check(HTMLParser):
    def __init__(self): super().__init__(); self.ids=set(); self.links=[]; self.assets=[]; self.h1=0
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids, f"Duplicate id: {a['id']}"
            self.ids.add(a['id'])
        if tag=='a': self.links.append(a['href'])
        if tag=='link': self.assets.append(a['href'])
        if tag=='img': assert 'alt' in a; self.assets.append(a['src'])
        if tag=='h1': self.h1+=1
p=Check();p.feed((ROOT/'index.html').read_text())
assert p.h1==1
for href in p.links:
    if href.startswith('#'): assert href[1:] in p.ids, href
    elif not urlparse(href).scheme: assert (ROOT/href).exists(),href
    else: assert urlparse(href).scheme in ('https','mailto'),href
for href in p.assets: assert (ROOT/href).is_file(),href
assert {'main','projects','skills','experience','contact'} <= p.ids
expected={'https://github.com/Shankar373/adfit-ai','https://adfit-ai.vercel.app','https://github.com/Shankar373/sweety-blood-glucose-tracker','https://github.com/Shankar373/careertrack-local','https://github.com/Shankar373/employee-management-system','mailto:bandishankar373@gmail.com'}
assert expected <= set(p.links)
assert not any('Cobol-Java-Transformation' in x for x in p.links)
print(f'PASS: {len(p.ids)} unique IDs; {len(p.links)} valid link targets; {len(p.assets)} existing assets; four project repositories and contact links.')
