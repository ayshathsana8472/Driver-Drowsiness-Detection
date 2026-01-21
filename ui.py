from tkinter import *
from PIL import Image, ImageTk
import cv2
from detector import detect_drowsiness


# ================= THEME =================
SIDEBAR_BG = "#0f172a"
PRIMARY = "#1e40af"
SUCCESS = "#22c55e"
WARNING = "#f59e0b"
DANGER = "#ef4444"
TEXT_LIGHT = "#e5e7eb"
TEXT_DARK = "#334155"
CARD_BG = "#ffffff"
MAIN_BG = "#f1f5f9"


class DrowsinessUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Driver Drowsiness Monitoring System")
        self.root.geometry("1050x620")
        self.root.resizable(False, False)
        self.root.configure(bg=SIDEBAR_BG)

        self.cap = cv2.VideoCapture(0)
        self.running = False

        # ================= SIDEBAR =================
        sidebar = Frame(root, bg=SIDEBAR_BG, width=220)
        sidebar.pack(side=LEFT, fill=Y)

        Label(
            sidebar,
            text="DRIVER\nMONITOR",
            bg=SIDEBAR_BG,
            fg=TEXT_LIGHT,
            font=("Segoe UI Semibold", 18),
            justify=LEFT
        ).pack(pady=35)

        def sidebar_btn(text, color, cmd):
            Button(
                sidebar,
                text=text,
                bg=color,
                fg="white",
                font=("Segoe UI", 11, "bold"),
                relief=FLAT,
                height=2,
                cursor="hand2",
                command=cmd
            ).pack(fill="x", padx=20, pady=10)

        sidebar_btn("Start Monitoring", PRIMARY, self.start)
        sidebar_btn("Stop Monitoring", WARNING, self.stop)
        sidebar_btn("Exit", "#475569", self.close)

        # ================= MAIN =================
        main = Frame(root, bg=MAIN_BG)
        main.pack(side=RIGHT, fill=BOTH, expand=True)

        # Header
        header = Frame(main, bg=PRIMARY, height=70)
        header.pack(fill=X)

        Label(
            header,
            text="Driver Drowsiness Monitoring Dashboard",
            bg=PRIMARY,
            fg="white",
            font=("Segoe UI Semibold", 18)
        ).pack(pady=18)

        # Content
        content = Frame(main, bg=MAIN_BG)
        content.pack(fill=BOTH, expand=True, padx=25, pady=25)
        content.columnconfigure(0, weight=2)
        content.columnconfigure(1, weight=1)

        # ================= CAMERA CARD =================
        cam_card = Frame(content, bg=CARD_BG)
        cam_card.grid(row=0, column=0, padx=15, pady=10, sticky="nsew")

        Label(
            cam_card,
            text="Live Camera Feed",
            bg=CARD_BG,
            fg=PRIMARY,
            font=("Segoe UI", 15, "bold")
        ).pack(pady=12)

        self.cam_label = Label(cam_card, bg="black")
        self.cam_label.pack(padx=12, pady=12)

        # ================= STATUS CARD =================
        status_card = Frame(content, bg=CARD_BG)
        status_card.grid(row=0, column=1, padx=15, pady=10, sticky="n")

        Label(
            status_card,
            text="Driver Status",
            bg=CARD_BG,
            fg=PRIMARY,
            font=("Segoe UI", 15, "bold")
        ).pack(pady=18)

        self.status_label = Label(
            status_card,
            text="READY",
            bg=CARD_BG,
            fg=TEXT_DARK,
            font=("Segoe UI Semibold", 28)
        )
        self.status_label.pack(pady=15)

        self.ear_label = Label(
            status_card,
            text="EAR: --",
            bg=CARD_BG,
            fg=PRIMARY,
            font=("Segoe UI", 14)
        )
        self.ear_label.pack(pady=8)

        # Footer
        footer = Frame(main, bg="#e5e7eb", height=30)
        footer.pack(fill=X, side=BOTTOM)

        Label(
            footer,
            text="AI-Based Driver Safety System | OpenCV • MediaPipe • Python",
            bg="#e5e7eb",
            fg="#475569",
            font=("Segoe UI", 9)
        ).pack(pady=6)

        self.root.protocol("WM_DELETE_WINDOW", self.close)

    # ================= LOGIC =================
    def start(self):
        self.running = True
        self.update_frame()

    def stop(self):
        self.running = False
        self.status_label.config(text="STOPPED", fg=WARNING)

    def update_frame(self):
        if not self.running:
            return

        ret, frame = self.cap.read()
        if ret:
            status, color, ear = detect_drowsiness(frame)

            self.status_label.config(
                text=status,
                fg=self.bgr_to_hex(color)
            )
            self.ear_label.config(text=f"EAR: {ear:.2f}")

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = ImageTk.PhotoImage(Image.fromarray(rgb))
            self.cam_label.configure(image=img)
            self.cam_label.image = img

        self.root.after(20, self.update_frame)

    def bgr_to_hex(self, bgr):
        return f"#{bgr[2]:02x}{bgr[1]:02x}{bgr[0]:02x}"

    def close(self):
        self.cap.release()
        self.root.destroy()


# ================= RUN =================
if __name__ == "__main__":
    root = Tk()
    app = DrowsinessUI(root)
    root.mainloop()
 