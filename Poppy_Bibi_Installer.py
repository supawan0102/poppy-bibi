import os
import shutil
from datetime import datetime
import tkinter as tk
from tkinter import filedialog, messagebox

# Drag-and-drop support (included in the packaged EXE when tkinterdnd2 is installed).
try:
    from tkinterdnd2 import DND_FILES, TkinterDnD
    DND_AVAILABLE = True
    TkBase = TkinterDnD.Tk
except ImportError:
    DND_FILES = None
    DND_AVAILABLE = False
    TkBase = tk.Tk

APP_NAME = "Poppy Bibi Layer Installer"
WINDOW_BG = "#FFF6FA"
PANEL_BG = "#FFFFFF"
PINK = "#E98EAF"
PINK_DARK = "#C85F89"
TEXT = "#4B3B43"
MUTED = "#9A8790"
BORDER = "#F2DCE5"


def get_destination_folder():
    """Resolve the fixed FiveM Textures folder for the currently signed-in Windows user."""
    local_app_data = os.environ.get("LOCALAPPDATA")
    if not local_app_data:
        local_app_data = os.path.join(os.path.expanduser("~"), "AppData", "Local")

    return os.path.join(
        local_app_data,
        "FiveM",
        "FiveM.app",
        "plugins",
        "reshade-shaders",
        "Textures",
    )


class LayerInstaller:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry("590x650")
        self.root.minsize(550, 610)
        self.root.configure(bg=WINDOW_BG)
        self.root.resizable(False, False)

        self.source_file = tk.StringVar(value="ยังไม่ได้เลือกรูปภาพ")
        # Default destination is prefilled for every customer, but remains editable.
        self.destination_folder = tk.StringVar(value=get_destination_folder())
        self.build_ui()

    def build_ui(self):
        header = tk.Frame(self.root, bg=WINDOW_BG)
        header.pack(fill="x", padx=30, pady=(25, 14))

        logo = tk.Canvas(header, width=58, height=58, bg=WINDOW_BG, highlightthickness=0)
        logo.pack(side="left")
        logo.create_oval(3, 3, 55, 55, fill="#FCE1EB", outline="")
        logo.create_text(29, 28, text="♡", fill=PINK_DARK, font=("Segoe UI", 27, "bold"))

        title_box = tk.Frame(header, bg=WINDOW_BG)
        title_box.pack(side="left", padx=13)
        tk.Label(
            title_box,
            text="Poppy Bibi",
            bg=WINDOW_BG,
            fg=PINK_DARK,
            font=("Segoe UI", 23, "bold"),
        ).pack(anchor="w")
        tk.Label(
            title_box,
            text="LAYER INSTALLER  •  FIVEM / GTA V",
            bg=WINDOW_BG,
            fg=MUTED,
            font=("Segoe UI", 8, "bold"),
        ).pack(anchor="w")

        card = tk.Frame(
            self.root,
            bg=PANEL_BG,
            highlightbackground=BORDER,
            highlightthickness=1,
            bd=0,
        )
        card.pack(fill="both", expand=True, padx=28, pady=8)

        tk.Label(
            card,
            text="ติดตั้ง Layer ของคุณ",
            bg=PANEL_BG,
            fg=TEXT,
            font=("Segoe UI", 17, "bold"),
        ).pack(anchor="w", padx=24, pady=(23, 4))
        tk.Label(
            card,
            text="เลือกรูป PNG หรือลากรูปมาวาง แล้วกดติดตั้งได้เลย",
            bg=PANEL_BG,
            fg=MUTED,
            font=("Segoe UI", 9),
        ).pack(anchor="w", padx=24, pady=(0, 17))

        self.drop_zone = tk.Frame(
            card,
            bg="#FFFBFD",
            highlightbackground="#EFC8D8",
            highlightthickness=2,
            bd=0,
            height=155,
        )
        self.drop_zone.pack(fill="x", padx=22, pady=(0, 12))
        self.drop_zone.pack_propagate(False)

        self.drop_icon = tk.Label(
            self.drop_zone,
            text="＋",
            bg="#FFFBFD",
            fg=PINK,
            font=("Segoe UI", 28, "normal"),
        )
        self.drop_icon.pack(pady=(15, 0))
        self.drop_title = tk.Label(
            self.drop_zone,
            text="ลากรูป PNG มาวางที่นี่",
            bg="#FFFBFD",
            fg=PINK_DARK,
            font=("Segoe UI", 11, "bold"),
        )
        self.drop_title.pack(pady=(0, 3))
        self.drop_subtitle = tk.Label(
            self.drop_zone,
            text="หรือกดปุ่มด้านล่างเพื่อเลือกรูปภาพ",
            bg="#FFFBFD",
            fg=MUTED,
            font=("Segoe UI", 8),
        )
        self.drop_subtitle.pack()

        if DND_AVAILABLE:
            self.drop_zone.drop_target_register(DND_FILES)
            self.drop_zone.dnd_bind("<<Drop>>", self.handle_drop)
            for widget in (self.drop_icon, self.drop_title, self.drop_subtitle):
                widget.drop_target_register(DND_FILES)
                widget.dnd_bind("<<Drop>>", self.handle_drop)
        else:
            self.drop_subtitle.configure(
                text="หากลากรูปไม่ได้ ให้กดปุ่ม ‘เลือกรูป PNG’ ด้านล่าง"
            )

        self.file_display = tk.Label(
            card,
            textvariable=self.source_file,
            bg=PANEL_BG,
            fg=TEXT,
            font=("Segoe UI", 8),
            wraplength=490,
            justify="center",
        )
        self.file_display.pack(fill="x", padx=22, pady=(0, 9))

        tk.Button(
            card,
            text="เลือกรูป PNG",
            command=self.choose_source,
            bg="#FCE1EB",
            fg=PINK_DARK,
            activebackground="#F7CEDD",
            activeforeground=PINK_DARK,
            relief="flat",
            bd=0,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
            padx=16,
            pady=9,
        ).pack(fill="x", padx=22, pady=(0, 18))

        self.section(card, "ปลายทางติดตั้ง (ตั้งค่าเริ่มต้นไว้ให้แล้ว แก้ไขได้)")
        destination_row = tk.Frame(card, bg=PANEL_BG)
        destination_row.pack(fill="x", padx=22, pady=(0, 13))
        self.destination_entry = tk.Entry(
            destination_row,
            textvariable=self.destination_folder,
            bg="#FFF8FB",
            fg=TEXT,
            insertbackground=PINK_DARK,
            relief="flat",
            highlightthickness=1,
            highlightbackground=BORDER,
            highlightcolor=PINK,
            font=("Segoe UI", 8),
        )
        self.destination_entry.pack(side="left", fill="x", expand=True, ipady=10, padx=(0, 8))
        tk.Button(
            destination_row,
            text="เปลี่ยนโฟลเดอร์",
            command=self.choose_destination,
            bg="#FCE1EB",
            fg=PINK_DARK,
            activebackground="#F7CEDD",
            activeforeground=PINK_DARK,
            relief="flat",
            bd=0,
            font=("Segoe UI", 8, "bold"),
            cursor="hand2",
            padx=10,
            pady=9,
        ).pack(side="right")

        note = tk.Frame(
            card,
            bg="#FFF2F7",
            highlightbackground="#F7D8E4",
            highlightthickness=1,
        )
        note.pack(fill="x", padx=22, pady=(0, 12))
        tk.Label(
            note,
            text="♡  สำรองไฟล์เดิมให้อัตโนมัติ",
            bg="#FFF2F7",
            fg=PINK_DARK,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w", padx=12, pady=(8, 2))
        tk.Label(
            note,
            text="หากมี Layer.png อยู่แล้ว โปรแกรมจะเก็บไฟล์เดิมเป็นไฟล์สำรองก่อนแทนที่",
            bg="#FFF2F7",
            fg=TEXT,
            font=("Segoe UI", 8),
            wraplength=470,
            justify="left",
        ).pack(anchor="w", padx=12, pady=(0, 8))

        self.install_btn = tk.Button(
            card,
            text="ติดตั้ง Layer  ♡",
            command=self.install,
            bg=PINK,
            fg="white",
            activebackground=PINK_DARK,
            activeforeground="white",
            relief="flat",
            bd=0,
            font=("Segoe UI", 11, "bold"),
            cursor="hand2",
            padx=18,
            pady=11,
        )
        self.install_btn.pack(fill="x", padx=22, pady=(0, 20))

        tk.Label(
            self.root,
            text="Poppy Bibi  •  Made with love",
            bg=WINDOW_BG,
            fg=MUTED,
            font=("Segoe UI", 8),
        ).pack(pady=(4, 12))

    def section(self, parent, title):
        row = tk.Frame(parent, bg=PANEL_BG)
        row.pack(fill="x", padx=22, pady=(0, 7))
        badge = tk.Label(
            row,
            text="♡",
            bg="#FCE1EB",
            fg=PINK_DARK,
            font=("Segoe UI", 9, "bold"),
            width=3,
            pady=3,
        )
        badge.pack(side="left")
        tk.Label(
            row,
            text=title,
            bg=PANEL_BG,
            fg=TEXT,
            font=("Segoe UI", 9, "bold"),
        ).pack(side="left", padx=9)

    def set_selected_file(self, path):
        path = path.strip().strip("{}")
        if not path:
            return
        if not os.path.isfile(path):
            messagebox.showerror("ไม่พบไฟล์", "ไม่พบไฟล์ที่เลือก กรุณาลองใหม่อีกครั้งค่ะ")
            return
        if not path.lower().endswith(".png"):
            messagebox.showerror("ไฟล์ไม่ถูกต้อง", "Poppy Bibi รองรับเฉพาะไฟล์ .PNG เท่านั้นค่ะ")
            return

        self.source_file.set(path)
        self.drop_title.configure(text="เลือกรูปภาพเรียบร้อยแล้ว ♡", fg=PINK_DARK)
        self.drop_subtitle.configure(text=os.path.basename(path))

    def handle_drop(self, event):
        try:
            files = self.root.tk.splitlist(event.data)
            if not files:
                return
            if len(files) > 1:
                messagebox.showwarning("เลือกทีละรูป", "กรุณาลากรูป PNG มาวางครั้งละ 1 รูปค่ะ")
                return
            self.set_selected_file(files[0])
        except Exception as exc:
            messagebox.showerror("อ่านไฟล์ไม่ได้", f"ไม่สามารถอ่านไฟล์ที่ลากมาได้ค่ะ\n{exc}")

    def choose_source(self):
        path = filedialog.askopenfilename(
            title="เลือกรูป Layer PNG",
            filetypes=[("PNG image", "*.png")],
        )
        if path:
            self.set_selected_file(path)

    def choose_destination(self):
        current = os.path.expandvars(os.path.expanduser(self.destination_folder.get().strip().strip('"')))
        initial = current if os.path.isdir(current) else os.path.expanduser("~")
        path = filedialog.askdirectory(
            title="เลือกโฟลเดอร์ปลายทางสำหรับ Layer.png",
            initialdir=initial,
            mustexist=True,
        )
        if path:
            self.destination_folder.set(path)

    def install(self):
        source = self.source_file.get()
        if source == "ยังไม่ได้เลือกรูปภาพ" or not os.path.isfile(source):
            messagebox.showwarning("ยังไม่ได้เลือกรูป", "กรุณาเลือกรูป PNG หรือลากรูปมาวางก่อนค่ะ")
            return
        if not source.lower().endswith(".png"):
            messagebox.showerror("ไฟล์ไม่ถูกต้อง", "รองรับเฉพาะไฟล์ .PNG เท่านั้นค่ะ")
            return

        destination = os.path.expandvars(os.path.expanduser(self.destination_folder.get().strip().strip('"')))
        if not destination:
            messagebox.showwarning("ยังไม่ได้ระบุปลายทาง", "กรุณาระบุหรือเลือกโฟลเดอร์ปลายทางก่อนค่ะ")
            return
        if not os.path.isdir(destination):
            messagebox.showerror(
                "ไม่พบโฟลเดอร์ FiveM",
                "ไม่พบโฟลเดอร์ปลายทางที่ระบุไว้\n\n"
                f"ตำแหน่งที่ตรวจสอบ:\n{destination}\n\n"
                "คุณสามารถแก้ไขตำแหน่งในช่องปลายทาง หรือกด ‘เปลี่ยนโฟลเดอร์’ เพื่อเลือกตำแหน่งใหม่ได้ค่ะ",
            )
            return

        target = os.path.join(destination, "Layer.png")
        if os.path.abspath(source) == os.path.abspath(target):
            messagebox.showinfo("ไม่ต้องติดตั้ง", "รูปที่เลือกเป็นไฟล์ปลายทางอยู่แล้วค่ะ")
            return

        if not messagebox.askyesno(
            "ยืนยันการติดตั้ง",
            "Poppy Bibi จะนำรูปที่เลือกไปติดตั้งเป็น Layer.png ในโฟลเดอร์ FiveM ที่กำหนดไว้\n\n"
            "หากมี Layer.png เดิม โปรแกรมจะสำรองไฟล์ไว้ก่อน\n\n"
            "ต้องการดำเนินการต่อหรือไม่?",
        ):
            return

        try:
            if os.path.exists(target):
                stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
                backup = os.path.join(destination, f"Layer_backup_{stamp}.png")
                shutil.copy2(target, backup)
            shutil.copy2(source, target)
            messagebox.showinfo(
                "ติดตั้งสำเร็จ ♡",
                "ติดตั้ง Layer.png เรียบร้อยแล้วค่ะ\n\n"
                f"ตำแหน่ง: {target}\n\n"
                "เปิด FiveM เพื่อใช้งานได้เลยค่ะ",
            )
        except PermissionError:
            messagebox.showerror(
                "ไม่มีสิทธิ์เข้าถึง",
                "Windows ไม่อนุญาตให้เขียนไฟล์ในโฟลเดอร์นี้\n\n"
                "ลองปิด FiveM ก่อน แล้วเปิด Poppy Bibi ด้วยสิทธิ์ Run as administrator ค่ะ",
            )
        except Exception as exc:
            messagebox.showerror("ติดตั้งไม่สำเร็จ", f"เกิดข้อผิดพลาด:\n{exc}")


if __name__ == "__main__":
    root = TkBase()
    app = LayerInstaller(root)
    root.mainloop()
