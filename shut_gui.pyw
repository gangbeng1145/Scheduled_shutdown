# -*- coding: utf-8 -*-
"""
定时关机工具 · Scheduled Shutdown
纯 Windows 工具，基于 shutdown 命令实现定时关机 / 取消关机。
仅支持 Windows（不支持 Linux / macOS）。
"""
import os
import sys
import tkinter as tk
from tkinter import ttk, messagebox

APP_NAME = "定时关机"
APP_EN   = "Scheduled Shutdown"
VERSION  = "1.0.0"


def is_windows():
    return os.name == "nt"


def run_shutdown(seconds):
    """执行定时关机（秒）"""
    os.system(f'shutdown /s /t {int(seconds)} /f')


def run_cancel():
    """取消关机"""
    os.system('shutdown /a')


class ShutApp:
    def __init__(self, root):
        self.root = root
        self.dark = False
        self._setup_window()
        self._setup_style()
        self._build_ui()

    # ---------- 窗口 ----------
    def _setup_window(self):
        self.root.title(f"{APP_NAME} · {APP_EN}")
        self.root.geometry("400x520")
        self.root.minsize(360, 480)
        self.root.configure(bg="#f5f6fa")
        self.root.resizable(True, True)
        # 居中
        self.root.update_idletasks()
        w = self.root.winfo_width(); h = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() - w) // 2
        y = (self.root.winfo_screenheight() - h) // 3
        self.root.geometry(f"+{x}+{y}")

    # ---------- 样式 ----------
    def _setup_style(self):
        self.colors = {
            "bg":        "#f5f6fa",
            "card":      "#ffffff",
            "text":      "#1f2430",
            "sub":       "#6b7280",
            "accent":    "#3b82f6",
            "accent_dk": "#2563eb",
            "danger":    "#ef4444",
            "danger_dk": "#dc2626",
            "ok":        "#22c55e",
            "field":     "#f0f2f7",
            "border":    "#e5e7eb",
        }
        # 浅色
        self._apply_theme(False)

    def _apply_theme(self, dark):
        c = {
            "bg":        "#0f172a" if dark else "#f5f6fa",
            "card":      "#1e293b" if dark else "#ffffff",
            "text":      "#e2e8f0" if dark else "#1f2430",
            "sub":       "#94a3b8" if dark else "#6b7280",
            "accent":    "#38bdf8" if dark else "#3b82f6",
            "accent_dk": "#0ea5e9" if dark else "#2563eb",
            "danger":    "#f87171" if dark else "#ef4444",
            "danger_dk": "#ef4444" if dark else "#dc2626",
            "ok":        "#4ade80" if dark else "#22c55e",
            "field":     "#0b1526" if dark else "#f0f2f7",
            "border":    "#334155" if dark else "#e5e7eb",
        }
        self.colors = c
        self.root.configure(bg=c["bg"])
        if hasattr(self, "card"):
            self.card.configure(bg=c["card"])
            self.title_lbl.configure(bg=c["card"], fg=c["text"])
            self.sub_lbl.configure(bg=c["card"], fg=c["sub"])
            self.time_lbl.configure(bg=c["card"], fg=c["text"])
            self.unit_lbl.configure(bg=c["card"], fg=c["sub"])
            self.entry.configure(bg=c["field"], fg=c["text"],
                                 insertbackground=c["text"],
                                 highlightbackground=c["border"])
            self.entry_lbl.configure(bg=c["card"], fg=c["sub"])
            self.status.configure(bg=c["card"])
            self.foot.configure(bg=c["bg"], fg=c["sub"])

    # ---------- UI ----------
    def _build_ui(self):
        c = self.colors
        # 主卡片
        self.card = tk.Frame(self.root, bg=c["card"], bd=0,
                             highlightthickness=1, highlightbackground=c["border"])
        self.card.pack(fill="both", expand=True, padx=20, pady=20)

        # 顶部：图标 + 标题 + 主题切换
        head = tk.Frame(self.card, bg=c["card"])
        head.pack(fill="x", padx=20, pady=(20, 4))
        self.title_lbl = tk.Label(head, text="⏻  定时关机", font=("Segoe UI", 20, "bold"),
                                  bg=c["card"], fg=c["text"])
        self.title_lbl.pack(side="left")
        self.theme_btn = tk.Label(head, text="🌙", font=("Segoe UI", 16),
                                  bg=c["card"], fg=c["sub"], cursor="hand2")
        self.theme_btn.pack(side="right")
        self.theme_btn.bind("<Button-1>", lambda e: self.toggle_theme())

        self.sub_lbl = tk.Label(self.card, text=APP_EN, font=("Segoe UI", 10),
                                bg=c["card"], fg=c["sub"])
        self.sub_lbl.pack(anchor="w", padx=20)

        # 分割线
        tk.Frame(self.card, bg=c["border"], height=1).pack(fill="x", padx=20, pady=14)

        # 输入区
        self.time_lbl = tk.Label(self.card, text="⏱  关机倒计时", font=("Segoe UI", 11, "bold"),
                                 bg=c["card"], fg=c["text"])
        self.time_lbl.pack(anchor="w", padx=20, pady=(0, 6))

        row = tk.Frame(self.card, bg=c["card"])
        row.pack(fill="x", padx=20)
        self.entry = tk.Entry(row, font=("Segoe UI", 16), width=10, justify="center",
                              bg=c["field"], fg=c["text"], relief="flat",
                              insertbackground=c["text"], highlightthickness=1,
                              highlightbackground=c["border"], highlightcolor=c["accent"])
        self.entry.pack(side="left", ipady=8)
        self.entry.insert(0, "30")
        self.unit_lbl = tk.Label(row, text="分钟", font=("Segoe UI", 12),
                                 bg=c["card"], fg=c["sub"])
        self.unit_lbl.pack(side="left", padx=8)

        # 快捷按钮
        self.quick_lbl = tk.Label(self.card, text="快捷设置", font=("Segoe UI", 10),
                                  bg=c["card"], fg=c["sub"])
        self.quick_lbl.pack(anchor="w", padx=20, pady=(12, 4))
        qrow = tk.Frame(self.card, bg=c["card"])
        qrow.pack(fill="x", padx=20)
        for label, mins in [("10 分钟", 10), ("30 分钟", 30), ("1 小时", 60), ("2 小时", 120)]:
            b = tk.Label(qrow, text=label, font=("Segoe UI", 9), bg=c["field"],
                         fg=c["text"], padx=12, pady=6, cursor="hand2")
            b.pack(side="left", padx=(0, 6))
            b.bind("<Button-1>", lambda e, m=mins: self.entry.delete(0, tk.END) or self.entry.insert(0, str(m)))

        # 状态栏
        self.status = tk.Label(self.card, text="● 待机中", font=("Segoe UI", 10),
                               bg=c["card"], fg=c["sub"])
        self.status.pack(fill="x", padx=20, pady=(14, 4))

        # 按钮区
        btnrow = tk.Frame(self.card, bg=c["card"])
        btnrow.pack(fill="x", padx=20, pady=(8, 16))

        self.start_btn = tk.Button(btnrow, text="✅  开始定时", font=("Segoe UI", 13, "bold"),
                                   bg=c["accent"], fg="#ffffff", relief="flat",
                                   activebackground=c["accent_dk"], activeforeground="#ffffff",
                                   cursor="hand2", command=self.do_schedule,
                                   bd=0, highlightthickness=0)
        self.start_btn.pack(fill="x", ipady=12)

        self.cancel_btn = tk.Button(btnrow, text="✖  取消关机", font=("Segoe UI", 12),
                                    bg=c["danger"], fg="#ffffff", relief="flat",
                                    activebackground=c["danger_dk"], activeforeground="#ffffff",
                                    cursor="hand2", command=self.do_cancel,
                                    bd=0, highlightthickness=0)
        self.cancel_btn.pack(fill="x", ipady=10, pady=(10, 0))

        # 页脚
        self.foot = tk.Label(self.root, text=f"{APP_NAME} v{VERSION} · 仅支持 Windows",
                             font=("Segoe UI", 9), bg=c["bg"], fg=c["sub"])
        self.foot.pack(pady=(0, 10))

    # ---------- 交互 ----------
    def toggle_theme(self):
        self.dark = not self.dark
        self.theme_btn.configure(text="☀️" if self.dark else "🌙")
        self._apply_theme(self.dark)
        # 按钮颜色跟随主题
        c = self.colors
        self.start_btn.configure(bg=c["accent"], activebackground=c["accent_dk"])
        self.cancel_btn.configure(bg=c["danger"], activebackground=c["danger_dk"])

    def _set_status(self, text, color=None):
        self.status.configure(text=text, fg=color or self.colors["sub"])

    def do_schedule(self):
        if not is_windows():
            messagebox.showerror(APP_NAME, "仅支持 Windows 系统，不支持 Linux / macOS。")
            return
        raw = self.entry.get().strip()
        try:
            mins = float(raw)
        except ValueError:
            messagebox.showwarning(APP_NAME, "请输入有效的数字（分钟），例如 30")
            return
        if mins <= 0:
            messagebox.showwarning(APP_NAME, "时间必须大于 0")
            return
        sec = int(mins * 60)
        run_shutdown(sec)
        self._set_status(f"✔ 已设定 {mins:g} 分钟后关机（{sec} 秒）", self.colors["ok"])
        messagebox.showinfo(APP_NAME, f"已设定 {mins:g} 分钟后自动关机。\n如需取消，点击「取消关机」。")

    def do_cancel(self):
        if not is_windows():
            messagebox.showerror(APP_NAME, "仅支持 Windows 系统。")
            return
        run_cancel()
        self._set_status("✔ 已取消关机", self.colors["ok"])
        messagebox.showinfo(APP_NAME, "已取消定时关机。")


def main():
    if not is_windows():
        # 非 Windows 直接提示后退出
        try:
            import tkinter.messagebox as mb
            r = tk.Tk(); r.withdraw()
            mb.showerror(APP_NAME, "本工具仅支持 Windows，不支持 Linux / macOS。")
            r.destroy()
        except Exception:
            print("本工具仅支持 Windows，不支持 Linux / macOS。")
        sys.exit(1)
    root = tk.Tk()
    ShutApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
