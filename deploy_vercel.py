import base64, json, os, sys, time, urllib.request, urllib.error

TOKEN = open('/home/sandbox/.vault/vercel-68edc7/password').read().strip()
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site')
NAME = 'aurelia-university'

def api(path, method='GET', body=None):
    url = 'https://api.vercel.com' + path
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        'Authorization': 'Bearer ' + TOKEN, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        print('HTTP', e.code, e.read().decode()[:600]); raise

files = []
for dirpath, _, filenames in os.walk(ROOT):
    for fn in filenames:
        full = os.path.join(dirpath, fn)
        rel = os.path.relpath(full, ROOT).replace(os.sep, '/')
        with open(full, 'rb') as f:
            files.append({'file': rel, 'data': base64.b64encode(f.read()).decode(), 'encoding': 'base64'})
print('files', len(files))

body = {'name': NAME, 'files': files, 'target': 'production',
        'projectSettings': {'framework': None, 'buildCommand': None, 'outputDirectory': None, 'installCommand': None}}
dep = api('/v13/deployments?forceNew=1&skipAutoDetectionConfirmation=1', 'POST', body)
did = dep['id']
print('deployment', did, dep.get('url'))

for i in range(55):
    d = api('/v13/deployments/' + did)
    state = d.get('readyState')
    if state in ('READY', 'ERROR', 'CANCELED'):
        print('state', state); break
    time.sleep(2)
print('url', d.get('url'), 'aliases', d.get('alias'))
print(json.dumps({'id': did, 'url': 'https://' + (d.get('url') or ''), 'state': d.get('readyState')}))
