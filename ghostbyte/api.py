"""Local-only authenticated API for bounded, non-file utilities."""
import json
import secrets
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from hmac import compare_digest
from .engine import Engine

ALLOWED = frozenset({"ghostcrypt","ghostrecon","ghostphish","ghostintel","ghostaudit"})
def handler(token):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def reply(self,status,data):
            body=json.dumps(data).encode()
            self.send_response(status)
            self.send_header("Content-Type","application/json")
            self.send_header("Cache-Control","no-store")
            self.send_header("Content-Length",str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        def do_POST(self):
            if not compare_digest(self.headers.get("Authorization","").encode(),("Bearer "+token).encode()):
                return self.reply(401,{"error":"Unauthorized"})
            if self.path != "/assess": return self.reply(404,{"error":"Not found"})
            try:
                n=int(self.headers.get("Content-Length","0"))
                if not 0<n<=16384: return self.reply(413,{"error":"Invalid body size"})
                data=json.loads(self.rfile.read(n))
                if not isinstance(data,dict) or data.get("module") not in ALLOWED:
                    return self.reply(400,{"error":"Unsupported module"})
                result=Engine().execute(data["module"],data.get("value",""))
                return self.reply(200,result)
            except (ValueError,TypeError,OSError):
                return self.reply(400,{"error":"Invalid input"})
    return Handler

def main():
    token=os.environ.get("GHOSTBYTE_API_TOKEN","")
    if len(token)<32: raise SystemExit("Set GHOSTBYTE_API_TOKEN to a random token of at least 32 characters")
    server=ThreadingHTTPServer(("127.0.0.1",8765),handler(token))
    print("Local API listening on 127.0.0.1:8765")
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()

if __name__=="__main__": main()
