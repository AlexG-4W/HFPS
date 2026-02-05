import tkinter as tk
import time
import os
import subprocess
import collections

class Monitor:
    def __init__(self):
        self.gpu_name = "NVIDIA GPU"
        self.last_t = time.perf_counter()
        self.fps = 0
        self.max_temp = 0
        
        # Скрытый запуск для nvidia-smi
        self.si = subprocess.STARTUPINFO()
        self.si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        self.si.wShowWindow = subprocess.SW_HIDE

    def get_gpu_data(self):
        try:
            # Запрашиваем данные через системную утилиту NVIDIA
            cmd = ["nvidia-smi", "--query-gpu=name,utilization.gpu,temperature.gpu,memory.used,memory.total", 
                   "--format=csv,noheader,nounits"]
            out = subprocess.check_output(cmd, startupinfo=self.si, encoding="utf-8").strip().split(", ")
            
            temp = int(out[2])
            if temp > self.max_temp: self.max_temp = temp
            
            return {
                "name": out[0],
                "load": out[1],
                "temp": temp,
                "mem_u": float(out[3]) / 1024,
                "mem_t": float(out[4]) / 1024
            }
        except: return None

class App:
    def __init__(self, root):
        self.root = root
        root.overrideredirect(True)
        root.attributes("-topmost", True)
        root.config(bg="#000000")
        root.geometry("220x140+50+50")
        
        self.mon = Monitor()
        
        # Контрастная рамка (Оранжевая)
        self.fr = tk.Frame(root, bg="#000000", highlightbackground="#FF3E00", highlightthickness=2)
        self.fr.pack(fill="both", expand=True)

        # GPU Секция (Главная)
        self.l_load = tk.Label(self.fr, text="GPU: 00%", font=("Consolas", 22, "bold"), fg="#FF3E00", bg="#000000")
        self.l_load.pack(pady=(10, 0))
        
        self.l_temp = tk.Label(self.fr, text="TEMP: 00°C (MAX: 00°C)", font=("Consolas", 10, "bold"), fg="#FF3E00", bg="#000000")
        self.l_temp.pack()

        # Разделитель
        tk.Frame(self.fr, height=2, bg="#FF3E00").pack(fill="x", padx=10, pady=10)

        # VRAM и Статус (Белый)
        self.l_vram = tk.Label(self.fr, text="VRAM: 0.0 / 0.0 GB", font=("Consolas", 10, "bold"), fg="#FFFFFF", bg="#000000")
        self.l_vram.pack()
        
        self.l_status = tk.Label(self.fr, text="FPS: N/A (Independent Flip)", font=("Consolas", 8, "bold"), fg="#00FF00", bg="#000000")
        self.l_status.pack(pady=5)

        # Перемещение и выход
        self.fr.bind("<Button-1>", self.start_move)
        self.fr.bind("<B1-Motion>", self.do_move)
        root.bind("<Button-3>", lambda e: self.root.destroy())

        self.update_loop()

    def start_move(self, event): self.x, self.y = event.x, event.y
    def do_move(self, event):
        x, y = self.root.winfo_x() + (event.x - self.x), self.root.winfo_y() + (event.y - self.y)
        self.root.geometry(f"+{x}+{y}")

    def update_loop(self):
        gpu = self.mon.get_gpu_data()
        if gpu:
            self.l_load.config(text=f"GPU: {gpu['load']}%")
            self.l_temp.config(text=f"TEMP: {gpu['temp']}°C (MAX: {self.mon.max_temp}°C)")
            self.l_vram.config(text=f"VRAM: {gpu['mem_u']:.1f} / {gpu['mem_t']:.1f} GB")
        
        self.root.after(1000, self.update_loop)

if __name__ == "__main__":
    root = tk.Tk(); app = App(root); root.mainloop()