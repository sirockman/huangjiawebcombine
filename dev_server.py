#!/usr/bin/env python3
import http.server
import os

os.chdir('/Users/max/Documents/酒商城_副本/网站整合/静态网页整合/huangjia-final_副本-codex')

class RouteHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.path = '/index.html'
        elif not self.path.endswith('.html') and not self.path.endswith('/') and '.' not in self.path:
            self.path += '.html'
        return http.server.SimpleHTTPRequestHandler.do_GET(self)

http.server.HTTPServer(('', 8003), RouteHandler).serve_forever()