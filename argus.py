"""Argus Threat Investigator - desktop launcher.
Opens argus.html (the exact GUI you see in the browser) in a native window using
Microsoft Edge WebView2 through pywebview.   Run:  python argus.py"""
import os
import sys

import webview


def resource(name):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, name)


class Api:
    """Exposed to the page as window.pywebview.api (used by Export)."""

    def save_file(self, name, text):
        try:
            win = webview.windows[0]
            dialog = getattr(getattr(webview, "FileDialog", None), "SAVE", None)
            if dialog is None:
                dialog = webview.SAVE_DIALOG
            path = win.create_file_dialog(dialog, save_filename=name)
            if not path:
                return {"ok": False, "cancelled": True}
            if isinstance(path, (list, tuple)):
                path = path[0]
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            return {"ok": True, "path": str(path)}
        except Exception as e:  # reported to the page, which falls back to a download
            return {"ok": False, "error": str(e)}


def main():
    try:
        webview.settings["ALLOW_DOWNLOADS"] = True
    except Exception:
        pass
    webview.create_window(
        "Argus Threat Investigator",
        resource("argus.html"),
        width=1280,
        height=820,
        min_size=(760, 520),
        background_color="#05080f",
        js_api=Api(),
    )
    webview.start()


if __name__ == "__main__":
    main()
