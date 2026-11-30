"""Argus Threat Investigator - desktop launcher.
Opens argus.html (the exact GUI you see in the browser) in a native window using
Microsoft Edge WebView2 through pywebview.   Run:  python argus.py"""
import os
import sys

import webview


def resource(name):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, name)


def main():
    webview.create_window(
        "Argus Threat Investigator",
        resource("argus.html"),
        width=1280,
        height=820,
        min_size=(760, 520),
        background_color="#05080f",
    )
    webview.start()


if __name__ == "__main__":
    main()
