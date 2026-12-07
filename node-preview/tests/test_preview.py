import copy, json, pathlib, sys, tempfile, unittest, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit,parse_qs
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import ctb_node as n

class PreviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.blocks=json.loads((ROOT/'tests/blocks-0-131.json').read_text())
        cls.state=n.c.replay(cls.blocks)
        cls.info=dict(n.c.status(cls.state),asset_release=n.RELEASE,asset_activation=900)
        cls.bad=False;cls.limit=131;cls.wrong_release=False
        class Handler(BaseHTTPRequestHandler):
            def log_message(self,*args):pass
            def do_GET(self):
                p=urlsplit(self.path)
                if p.path=='/health':
                    s=n.c.replay(cls.blocks[:cls.limit+1]);out=dict(n.c.status(s),asset_release='bad' if cls.wrong_release else n.RELEASE,asset_activation=900)
                else:
                    q=parse_qs(p.query);i=int(q['start'][0]);limit=int(q['limit'][0]);rows=copy.deepcopy(cls.blocks[i:min(i+limit,cls.limit+1)])
                    if cls.bad and i<=100<i+len(rows):rows[100-i]['reward']+=1
                    out={'start':i,'blocks':rows}
                raw=n.c.canonical(out);self.send_response(200);self.send_header('Content-Length',str(len(raw)));self.end_headers();self.wfile.write(raw)
        cls.server=HTTPServer(('127.0.0.1',0),Handler);cls.peer='http://127.0.0.1:'+str(cls.server.server_port);cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True);cls.thread.start()
    @classmethod
    def tearDownClass(cls):cls.server.shutdown();cls.server.server_close();cls.thread.join()
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.db=pathlib.Path(self.tmp.name)/'chain.sqlite3';n.Store(self.db);type(self).bad=False;type(self).limit=131;type(self).wrong_release=False
    def tearDown(self):self.tmp.cleanup()
    def test_release(self):n.check_release();self.assertEqual(n.RELEASE,'d6a90a0423596441db04da9a5ab8b14df81dce13cf5f8e72be631f176340589a')
    def test_independent_sync_and_extension(self):
        type(self).limit=100;h=n.sync(self.db,[self.peer]);self.assertEqual(h['height'],100)
        type(self).limit=131;h=n.sync(self.db,[self.peer]);self.assertEqual(h,n.c.status(self.state));self.assertEqual(n.health(self.db)['public_mining'],False)
    def test_reject_tampered_block(self):
        type(self).bad=True
        with self.assertRaises(RuntimeError):n.sync(self.db,[self.peer])
        self.assertEqual(n.Store(self.db).health()['height'],0)
    def test_reject_wrong_release(self):
        type(self).wrong_release=True
        with self.assertRaises(RuntimeError):n.sync(self.db,[self.peer])
        self.assertEqual(n.Store(self.db).health()['height'],0)
if __name__=='__main__':unittest.main()
