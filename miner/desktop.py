"""Optional Tk desktop dashboard. Nothing starts automatically."""
import tkinter as tk
from tkinter import ttk, messagebox
from threading import Thread, Event
from queue import Queue, Empty
from .engine import run, MODES


def main():
    root = tk.Tk()
    root.title("CTB TITAN Miner | Local development")
    root.geometry("520x440")
    root.configure(bg="#090f0b")
    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure("TFrame", background="#090f0b")
    style.configure("TLabel", background="#090f0b", foreground="#dce8df")
    panel = ttk.Frame(root, padding=20)
    panel.pack(fill="both", expand=True)
    ttk.Label(panel, text="CTB TITAN MINER", font=("TkDefaultFont", 23, "bold"), foreground="#44e879").pack(pady=10)
    ttk.Label(panel, text="LOCAL DEVELOPMENT • NO REAL CTB", foreground="#f1bf58").pack()
    mode = tk.StringVar(value="eco")
    ttk.Label(panel, text="Single-worker duty-cycle mode").pack(pady=(20, 4))
    chooser = ttk.Combobox(panel, textvariable=mode, values=tuple(MODES), state="readonly")
    chooser.pack()
    display = tk.StringVar(value="0 H/s\n0 local blocks\n0 experimental units")
    ttk.Label(panel, textvariable=display, font=("TkDefaultFont", 17), justify="center").pack(pady=25)
    status = tk.StringVar(value="Ready — manual start required")
    ttk.Label(panel, textvariable=status).pack(pady=5)
    events = Queue()
    stop = Event()
    worker = None

    def work(selected):
        try:
            run(stop, selected, 60, 100, lambda s: events.put(("stats", s)))
        except Exception as exc:
            events.put(("error", str(exc)))
        finally:
            events.put(("done", None))

    def start():
        nonlocal worker
        if worker is not None and worker.is_alive():
            return
        if not messagebox.askyesno("CPU usage", "Start local CPU hashing for at most 60 seconds? It may increase power use and heat. No real CTB is earned."):
            return
        stop.clear()
        start_button.configure(state="disabled")
        stop_button.configure(state="normal")
        chooser.configure(state="disabled")
        status.set("Mining local test blocks")
        worker = Thread(target=work, args=(mode.get(),), daemon=True)
        worker.start()

    def cancel():
        stop.set()
        status.set("Stopping…")

    buttons = ttk.Frame(panel)
    buttons.pack(pady=12)
    start_button = ttk.Button(buttons, text="START MINING", command=start)
    start_button.pack(side="left", padx=5)
    stop_button = ttk.Button(buttons, text="STOP", command=cancel, state="disabled")
    stop_button.pack(side="left", padx=5)

    def poll():
        try:
            while True:
                kind, value = events.get_nowait()
                if kind == "stats":
                    display.set(f"{value.hashrate:.1f} H/s\n{value.blocks} local blocks\n{value.issued_units / 100_000_000:.8f} experimental units")
                    status.set(value.reason)
                elif kind == "error":
                    status.set("Error: " + value)
                elif kind == "done":
                    start_button.configure(state="normal")
                    stop_button.configure(state="disabled")
                    chooser.configure(state="readonly")
        except Empty:
            pass
        root.after(100, poll)

    def close():
        stop.set()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", close)
    root.after(100, poll)
    root.mainloop()


if __name__ == "__main__":
    main()
