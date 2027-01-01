from pathlib import Path
from html.parser import HTMLParser
import base64, hashlib, re

class Audit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.policy = None
        self.referrer = None
        self.script = None
        self.inline = []
        self.remote = []
        self.events = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'meta':
            if a.get('http-equiv', '').lower() == 'content-security-policy':
                self.policy = a.get('content')
            if a.get('name', '').lower() == 'referrer':
                self.referrer = a.get('content')
        if tag == 'script':
            src = a.get('src', '')
            if src.startswith(('https://', 'http://', '//')):
                self.remote.append((src, a.get('integrity'), a.get('crossorigin')))
            if not src and a.get('type', '').lower() not in ('application/ld+json', 'application/json'):
                self.script = []
        for k, v in attrs:
            if k.startswith('on') and len(k) > 2:
                self.events.append(k)
    def handle_data(self, data):
        if self.script is not None:
            self.script.append(data)
    def handle_endtag(self, tag):
        if tag == 'script' and self.script is not None:
            self.inline.append(''.join(self.script))
            self.script = None

paths = ["_includes/head-custom.html"]
for name in paths:
    p = Path(name)
    audit = Audit()
    audit.feed(p.read_text(encoding='utf-8'))
    assert audit.policy and "base-uri 'self'" in audit.policy and "object-src 'none'" in audit.policy and "script-src " in audit.policy, name
    assert audit.referrer == 'strict-origin-when-cross-origin', name
    assert "'unsafe-inline'" not in audit.policy and "'unsafe-eval'" not in audit.policy, name
    assert not audit.events, (name, audit.events)
    for script in audit.inline:
        digest = base64.b64encode(hashlib.sha256(script.encode('utf-8')).digest()).decode()
        assert "'sha256-" + digest + "'" in audit.policy, (name, 'Unapproved inline script')
    for src, integrity, cross in audit.remote:
        assert src.startswith('https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/') and integrity and cross == 'anonymous', (name, src)
print(f'Validated {len(paths)} website source(s).')
