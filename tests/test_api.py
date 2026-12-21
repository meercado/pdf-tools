import base64
import json
import threading
import unittest
from io import BytesIO
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from pypdf import PdfReader, PdfWriter
from app import Handler, ThreadingHTTPServer

class APITest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server=ThreadingHTTPServer(("127.0.0.1",0),Handler)
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True)
        cls.thread.start()
        cls.url=f"http://127.0.0.1:{cls.server.server_port}"
        writer=PdfWriter();writer.add_blank_page(1000,600)
        b=BytesIO();writer.write(b)
        cls.data=base64.b64encode(b.getvalue()).decode()
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown();cls.server.server_close();cls.thread.join()
    def post(self, op, files, origin=None):
        req=Request(self.url+"/api/transform",data=json.dumps({"operation":op,"files":files}).encode(),headers={"Content-Type":"application/json","Origin":origin or self.url})
        return urlopen(req)
    def test_assets(self):
        for path in ("/","/styles.css","/app.js"):
            with urlopen(self.url+path) as resp:
                self.assertEqual(resp.status,200)
                self.assertGreater(len(resp.read()),0)
    def test_operations(self):
        for op,n,files in (("split",2,[self.data]),("merge",2,[self.data,self.data]),("resize",1,[self.data]),("extract",1,[self.data])):
            with self.post(op,files) as resp:
                self.assertEqual(resp.headers.get("X-Page-Count"),str(n))
                self.assertEqual(len(PdfReader(BytesIO(resp.read())).pages),n)
    def test_cross_origin_rejected(self):
        with self.assertRaises(HTTPError) as ctx:
            self.post("resize",[self.data],origin="https://example.com")
        self.assertEqual(ctx.exception.code,403)
