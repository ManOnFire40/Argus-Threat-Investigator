"""Argus Threat Investigator. Load a JSON file (.txt/.json/.jsonl), pick properties, group by any property.
Standard library only (tkinter). Run:  python json_explorer.py [file]"""
import csv, io, json, sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

MAX_ROWS = 20000

# Midnight blue and black palette
BG, DEEP = "#05080f", "#02040a"
PANEL, PANEL2, ALT, LINE = "#0a1224", "#0f1e3d", "#070d1a", "#1b3463"
FG, MUTED, ACCENT, ON_ACCENT = "#dbe6f7", "#7f93b3", "#3da5ff", "#030814"

# Argus logo (embedded so the window icon works inside the .exe)
ICON_B64 = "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"
LOGO_B64 = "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"


def flatten(o, p, out):
    """Flatten nested JSON into {dot.path: value}."""
    if o is None or not isinstance(o, (dict, list)):
        out[p or "value"] = o
    elif isinstance(o, list):
        if all(x is None or not isinstance(x, (dict, list)) for x in o):
            out[p or "value"] = ", ".join("" if x is None else str(x) for x in o)
        else:
            for i, x in enumerate(o):
                flatten(x, f"{p or 'item'}[{i}]", out)
    elif not o:
        out[p or "value"] = ""
    else:
        for k, v in o.items():
            flatten(v, f"{p}.{k}" if p else k, out)


def parse_text(t):
    """Accepts an array, an object holding an array, or one JSON object per line."""
    t = t.lstrip("\ufeff").strip()
    if not t:
        raise ValueError("The file is empty.")
    try:
        d = json.loads(t)
    except json.JSONDecodeError as e:
        try:
            d = [json.loads(l) for l in t.splitlines() if l.strip()]
        except json.JSONDecodeError:
            raise ValueError(f"Not valid JSON: {e}")
    if isinstance(d, list):
        return d
    if isinstance(d, dict):
        best = None
        for k, v in d.items():
            if isinstance(v, list) and v and isinstance(v[0], dict) and (best is None or len(v) > len(d[best])):
                best = k
        return d[best] if best is not None else [d]
    return [d]


def sort_key(c):
    def k(r):
        v = r.get(c)
        if v is None or v == "":
            return (2, "")
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            return (0, v)
        return (1, str(v).lower())
    return k


def text(v):
    return "" if v is None else str(v)


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Argus Threat Investigator")
        self.geometry("1150x700")
        self.rows, self.cols, self.shown = [], [], set()
        self.sort_col, self.sort_rev = None, False
        self.group_var, self.search_var, self.pfilter = tk.StringVar(), tk.StringVar(), tk.StringVar()
        self.status = tk.StringVar(value="Open a file to begin.")
        self.visible_props = []
        self.theme()
        self._icon = tk.PhotoImage(data=ICON_B64)
        self._logo = tk.PhotoImage(data=LOGO_B64)
        self.iconphoto(True, self._icon)
        self.build()
        if len(sys.argv) > 1:
            self.load_path(sys.argv[1])

    def build(self):
        ban = ttk.Frame(self, style="Banner.TFrame", padding=(16, 10))
        ban.pack(fill="x")
        tk.Label(ban, image=self._logo, bg=DEEP).pack(side="left")
        tk.Label(ban, text="Argus Threat Investigator", bg=DEEP, fg=ACCENT, font=("Segoe UI", 18, "bold")).pack(side="left", padx=12)
        tk.Label(ban, text="Kaspersky EDR raw log analysis", bg=DEEP, fg=MUTED, font=("Segoe UI", 9)).pack(side="right")
        bar = ttk.Frame(self, padding=6)
        bar.pack(fill="x")
        ttk.Button(bar, text="Open file", command=self.open_file).pack(side="left")
        ttk.Label(bar, text="  Group by").pack(side="left")
        self.group_cb = ttk.Combobox(bar, textvariable=self.group_var, state="readonly", width=32, values=[""])
        self.group_cb.pack(side="left", padx=4)
        self.group_cb.bind("<<ComboboxSelected>>", lambda e: self.refresh())
        ttk.Label(bar, text="  Search").pack(side="left")
        e = ttk.Entry(bar, textvariable=self.search_var, width=26)
        e.pack(side="left", padx=4)
        self.search_var.trace_add("write", lambda *a: self.refresh())
        ttk.Button(bar, text="Copy CSV", command=self.copy_csv).pack(side="right")
        ttk.Button(bar, text="Export CSV", command=self.export_csv).pack(side="right", padx=4)

        body = ttk.PanedWindow(self, orient="horizontal")
        body.pack(fill="both", expand=True, padx=6)
        left = ttk.Frame(body)
        body.add(left, weight=0)
        ttk.Label(left, text="Properties (select to show)").pack(anchor="w")
        pe = ttk.Entry(left, textvariable=self.pfilter)
        pe.pack(fill="x", pady=3)
        self.pfilter.trace_add("write", lambda *a: self.fill_props())
        row = ttk.Frame(left)
        row.pack(fill="x")
        ttk.Button(row, text="All", width=6, command=lambda: self.select_all(True)).pack(side="left")
        ttk.Button(row, text="None", width=6, command=lambda: self.select_all(False)).pack(side="left", padx=3)
        ttk.Button(row, text="Group", width=7, command=self.group_selected_hint).pack(side="left")
        lf = ttk.Frame(left)
        lf.pack(fill="both", expand=True, pady=3)
        self.plist = tk.Listbox(lf, selectmode="multiple", exportselection=False, width=34, bg=PANEL, fg=FG,
                                selectbackground=ACCENT, selectforeground=ON_ACCENT, relief="flat",
                                highlightthickness=1, highlightbackground=LINE, highlightcolor=ACCENT,
                                activestyle="none", font=("Segoe UI", 10))
        sb = ttk.Scrollbar(lf, command=self.plist.yview)
        self.plist.config(yscrollcommand=sb.set)
        self.plist.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        self.plist.bind("<<ListboxSelect>>", self.on_select)
        self.plist.bind("<Double-Button-1>", self.on_double)

        right = ttk.Frame(body)
        body.add(right, weight=1)
        self.tree = ttk.Treeview(right, show="headings")
        self.tree.tag_configure("odd", background=PANEL)
        self.tree.tag_configure("even", background=ALT)
        self.tree.tag_configure("grp", background="#0f2547", foreground=ACCENT, font=("Segoe UI", 10, "bold"))
        vs = ttk.Scrollbar(right, command=self.tree.yview)
        hs = ttk.Scrollbar(right, orient="horizontal", command=self.tree.xview)
        self.tree.config(yscrollcommand=vs.set, xscrollcommand=hs.set)
        vs.pack(side="right", fill="y")
        hs.pack(side="bottom", fill="x")
        self.tree.pack(fill="both", expand=True)
        ttk.Label(self, textvariable=self.status, style="Status.TLabel", padding=8).pack(fill="x")

    def theme(self):
        self.configure(bg=BG)
        s = ttk.Style(self)
        s.theme_use("clam")
        s.configure(".", background=BG, foreground=FG, fieldbackground=PANEL, bordercolor=LINE,
                    lightcolor=PANEL, darkcolor=PANEL, troughcolor=BG, font=("Segoe UI", 10))
        s.configure("TFrame", background=BG)
        s.configure("Banner.TFrame", background=DEEP)
        s.configure("TLabel", background=BG, foreground=FG)
        s.configure("Status.TLabel", background=DEEP, foreground=MUTED)
        s.configure("TButton", background=PANEL2, foreground=FG, padding=(10, 5), borderwidth=0, focusthickness=0)
        s.map("TButton", background=[("active", ACCENT)], foreground=[("active", ON_ACCENT)])
        s.configure("TEntry", fieldbackground=PANEL, foreground=FG, insertcolor=FG, bordercolor=LINE)
        s.configure("TCombobox", fieldbackground=PANEL, background=PANEL2, foreground=FG, arrowcolor=ACCENT,
                    selectbackground=PANEL, selectforeground=FG)
        s.map("TCombobox", fieldbackground=[("readonly", PANEL)], foreground=[("readonly", FG)])
        s.configure("Treeview", background=PANEL, fieldbackground=PANEL, foreground=FG, rowheight=24, borderwidth=0)
        s.map("Treeview", background=[("selected", ACCENT)], foreground=[("selected", ON_ACCENT)])
        s.configure("Treeview.Heading", background=PANEL2, foreground=ACCENT, relief="flat",
                    padding=(8, 5), font=("Segoe UI", 10, "bold"))
        s.map("Treeview.Heading", background=[("active", LINE)])
        s.configure("TScrollbar", background=PANEL2, troughcolor=BG, arrowcolor=MUTED, bordercolor=BG)
        self.option_add("*TCombobox*Listbox.background", PANEL)
        self.option_add("*TCombobox*Listbox.foreground", FG)
        self.option_add("*TCombobox*Listbox.selectBackground", ACCENT)
        self.option_add("*TCombobox*Listbox.selectForeground", ON_ACCENT)

    # ---- loading
    def open_file(self):
        p = filedialog.askopenfilename(title="Open JSON file", filetypes=[
            ("JSON in text files", "*.txt *.json *.jsonl *.ndjson *.log"), ("All files", "*.*")])
        if p:
            self.load_path(p)

    def load_path(self, path):
        try:
            with open(path, encoding="utf-8-sig", errors="replace") as f:
                recs = parse_text(f.read())
        except (OSError, ValueError) as e:
            messagebox.showerror("Could not load file", str(e))
            return
        self.rows = []
        for r in recs:
            o = {}
            flatten(r, "", o)
            self.rows.append(o)
        seen = {}
        for r in self.rows:
            for k in r:
                seen.setdefault(k, None)
        self.cols = list(seen)
        self.shown = set(self.cols[:10])
        self.sort_col = None
        self.group_var.set("")
        self.group_cb["values"] = [""] + self.cols
        self.pfilter.set("")
        self.fill_props()
        self.title(f"Argus Threat Investigator - {path}")
        self.refresh()

    # ---- property list
    def fill_props(self):
        f = self.pfilter.get().lower()
        self.visible_props = [c for c in self.cols if f in c.lower()]
        self.plist.delete(0, "end")
        for i, c in enumerate(self.visible_props):
            self.plist.insert("end", c)
            if c in self.shown:
                self.plist.selection_set(i)

    def on_select(self, _):
        sel = set(self.plist.curselection())
        for i, c in enumerate(self.visible_props):
            (self.shown.add if i in sel else self.shown.discard)(c)
        self.refresh()

    def select_all(self, on):
        for c in self.visible_props:
            (self.shown.add if on else self.shown.discard)(c)
        self.fill_props()
        self.refresh()

    def on_double(self, _):
        i = self.plist.nearest(self.plist.winfo_pointery() - self.plist.winfo_rooty())
        if 0 <= i < len(self.visible_props):
            self.group_var.set(self.visible_props[i])
            self.refresh()

    def group_selected_hint(self):
        messagebox.showinfo("Group by", "Pick a property in the Group by list, or double-click a property to group by it.")

    # ---- view
    def filtered(self):
        q = self.search_var.get().lower()
        out = self.rows
        if q:
            out = [r for r in out if any(q in text(v).lower() for v in r.values())]
        if self.sort_col:
            out = sorted(out, key=sort_key(self.sort_col), reverse=self.sort_rev)
        return out

    def sort(self, c):
        self.sort_rev = (not self.sort_rev) if self.sort_col == c else False
        self.sort_col = c
        self.refresh()

    def refresh(self):
        t = self.tree
        t.delete(*t.get_children())
        vc = [c for c in self.cols if c in self.shown]
        g = self.group_var.get()
        t["columns"] = vc
        t["show"] = ("tree", "headings") if g else "headings"
        t.heading("#0", text=g)
        t.column("#0", width=230 if g else 0, stretch=False)
        for c in vc:
            arrow = (" ▼" if self.sort_rev else " ▲") if c == self.sort_col else ""
            t.heading(c, text=c + arrow, command=lambda c=c: self.sort(c))
            t.column(c, width=150, anchor="w")
        lst = self.filtered()
        shown_rows = lst[:MAX_ROWS]
        if g:
            groups = {}
            for r in shown_rows:
                groups.setdefault(text(r.get(g)) or "(empty)", []).append(r)
            for k, rs in sorted(groups.items(), key=lambda kv: -len(kv[1])):
                pid = t.insert("", "end", text=f"{k}  ({len(rs)})", open=False, tags=("grp",))
                for i, r in enumerate(rs):
                    t.insert(pid, "end", values=[text(r.get(c)) for c in vc], tags=(("odd", "even")[i % 2],))
            msg = f", {len(groups)} groups in {g}"
        else:
            for i, r in enumerate(shown_rows):
                t.insert("", "end", values=[text(r.get(c)) for c in vc], tags=(("odd", "even")[i % 2],))
            msg = ""
        cap = f" (showing first {MAX_ROWS})" if len(lst) > MAX_ROWS else ""
        self.status.set(f"{len(lst)} of {len(self.rows)} records, {len(self.cols)} properties{msg}{cap}")

    # ---- export
    def csv_text(self):
        vc = [c for c in self.cols if c in self.shown]
        buf = io.StringIO()
        w = csv.writer(buf, lineterminator="\n")
        w.writerow(vc)
        for r in self.filtered():
            w.writerow([text(r.get(c)) for c in vc])
        return buf.getvalue()

    def copy_csv(self):
        if self.rows:
            self.clipboard_clear()
            self.clipboard_append(self.csv_text())
            self.status.set("CSV copied to clipboard.")

    def export_csv(self):
        if not self.rows:
            return
        p = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV", "*.csv")])
        if p:
            with open(p, "w", newline="", encoding="utf-8-sig") as f:
                f.write(self.csv_text())
            self.status.set(f"Saved {p}")


if __name__ == "__main__":
    App().mainloop()
