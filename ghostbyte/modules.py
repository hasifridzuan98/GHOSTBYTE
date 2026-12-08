import hashlib, ipaddress, json, math, os, platform, re, socket, ssl, shutil
from pathlib import Path
from urllib.parse import urlsplit
from collections import Counter

def crypt(text):
    return {'sha256': hashlib.sha256(text.encode()).hexdigest()}

def trace(path):
    p = Path(path)
    with p.open('rb') as f:
        digest = hashlib.file_digest(f, 'sha256').hexdigest()
    return {'size': p.stat().st_size, 'sha256': digest}

def password(text):
    return {'length': len(text), 'unique_characters': len(set(text)), 'short': len(text)<15, 'note':'Length and diversity are heuristics, not a guarantee.'}

def phish(text):
    u = urlsplit(text)
    return {'hostname':u.hostname, 'flags':[label for condition,label in [(u.scheme!='https','not HTTPS'),(bool(u.username),'userinfo present'),('xn--' in (u.hostname or ''),'punycode'),(len(text)>150,'long URL')] if condition], 'note':'Heuristic only; no network request made.'}

def recon(text):
    ip = ipaddress.ip_address(text)
    return {'address':str(ip),'private':ip.is_private,'global':ip.is_global,'loopback':ip.is_loopback}

def scan(text):
    port=int(text)
    if not 1<=port<=65535: raise ValueError('Invalid port')
    with socket.socket() as s:
        s.settimeout(1)
        return {'host':'127.0.0.1','port':port,'open':s.connect_ex(('127.0.0.1',port))==0}

def web(path):
    headers={line.split(':',1)[0].strip().lower() for line in Path(path).read_text().splitlines() if ':' in line}
    return {'missing_headers':sorted({'content-security-policy','x-content-type-options','strict-transport-security','referrer-policy'}-headers),'note':'Offline header review; applicability depends on context.'}

def net(path):
    # Analyze a user-exported text file of IP addresses, not live traffic.
    counts=Counter(str(ipaddress.ip_address(x.strip())) for x in Path(path).read_text().splitlines() if x.strip())
    return {'address_counts':dict(counts)}

def intel(text):
    return {'indicator':text,'note':'Offline indicator classification only; no reputation service configured','type':'ip' if _is_ip(text) else 'other'}

def _is_ip(text):
    try: ipaddress.ip_address(text); return True
    except ValueError: return False

def guard(path):
    usage=shutil.disk_usage(path or '.')
    return {'free_bytes':usage.free,'total_bytes':usage.total}

def audit(_):
    return {'os':platform.system(),'release':platform.release(),'python':platform.python_version(),'openssl':ssl.OPENSSL_VERSION}

def report(path):
    data=json.loads(Path(path).read_text())
    return {'report_version':1,'findings':data}

MODULES=dict(zip(('ghostcrypt','ghosttrace','ghostpass','ghostphish','ghostrecon','ghostscan','ghostweb','ghostnet','ghostintel','ghostguard','ghostaudit','ghostreport'),(crypt,trace,password,phish,recon,scan,web,net,intel,guard,audit,report)))
