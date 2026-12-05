import os
import threading
import http.server
import socketserver
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.clock import Clock

PORT = 8555

def start_local_server():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("127.0.0.1", PORT), handler) as httpd:
        httpd.serve_forever()

class WebViewWidget(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Clock.schedule_once(self.create_webview, 0.5)

    def create_webview(self, *args):
        try:
            from jnius import autoclass
            from android.runnable import run_on_ui_thread

            WebView = autoclass('android.webkit.WebView')
            WebViewClient = autoclass('android.webkit.WebViewClient')
            activity = autoclass('org.kivy.android.PythonActivity').mActivity

            @run_on_ui_thread
            def init_view():
                webview = WebView(activity)
                settings = webview.getSettings()
                settings.setJavaScriptEnabled(True)
                settings.setDomStorageEnabled(True)
                settings.setAllowFileAccess(True)
                settings.setMediaPlaybackRequiresUserGesture(False)
                webview.setWebViewClient(WebViewClient())
                activity.setContentView(webview)
                webview.loadUrl(f"http://127.0.0.1:{PORT}/index.html")

            init_view()
        except Exception as e:
            print("Desktop/Fallback mode:", e)

class GTAScannerApp(App):
    def build(self):
        threading.Thread(target=start_local_server, daemon=True).start()
        return WebViewWidget()

if __name__ == '__main__':
    GTAScannerApp().run()
