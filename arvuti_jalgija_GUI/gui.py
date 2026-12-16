import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import time
import math
from datetime import date
import json
import arvuti_jalgija as core
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import pandas as pd

class Rakendus:
    def __init__(self, root):
        self.root = root
        root.title('Arvuti kasutaja jälgija')
        root.geometry('850x650')
        root.minsize(650, 540)
        self.andmed = core.lae_andmed()
        self.eesmark = 120
        if core.SEADEFAIL.exists():
            self.eesmark = core.lae_eesmark()
        self.kuulajad = []
        self.aktiivne = False
        self.viimane = float('-inf')
        self.salvestus = time.monotonic()
        self.hoiatatud = None
        self.paev = date.today().isoformat()
        self.joonistatud = None
        style = ttk.Style(root)
        style.configure('Big.TLabel', font=('Segoe UI', 30, 'bold'))
        frame = ttk.Frame(root, padding=22)
        frame.pack(fill='both', expand=True)
        ttk.Label(frame, text='Arvuti kasutaja jälgija', font=('Segoe UI', 18, 'bold')).pack(anchor='w')
        self.olek = ttk.Label(frame, text='Jälgimine peatatud')
        self.olek.pack(anchor='w', pady=8)
        self.aeg = ttk.Label(frame, style='Big.TLabel')
        self.aeg.pack(anchor='w')
        self.info = ttk.Label(frame)
        self.info.pack(anchor='w')
        self.riba = ttk.Progressbar(frame, maximum=100)
        self.riba.pack(fill='x', pady=12)
        buttons = ttk.Frame(frame)
        buttons.pack(fill='x')
        self.start = ttk.Button(buttons, text='Alusta jälgimist', command=self.alusta)
        self.start.pack(side='left', padx=(0,8))
        self.stop = ttk.Button(buttons, text='Peata', command=self.peata, state='disabled')
        self.stop.pack(side='left', padx=8)
        ttk.Button(buttons, text='Muuda eesmärki', command=self.muuda).pack(side='left', padx=8)
        self.kokku = ttk.Label(frame)
        self.kokku.pack(anchor='w', pady=12)
        self.fig = Figure(figsize=(7,3), dpi=100)
        self.ax, self.ax2 = self.fig.subplots(1,2)
        self.canvas = FigureCanvasTkAgg(self.fig, master=frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        ttk.Button(frame, text='Salvesta graafik', command=self.ekspordi).pack(anchor='e', pady=5)
        root.protocol('WM_DELETE_WINDOW', self.sulge)
        self.uuenda()
        if not core.SEADEFAIL.exists():
            root.after(100, self.muuda)

    def muuda(self):
        value = simpledialog.askstring('Päevane eesmärk', 'Mitu tundi päevas? (nt 2 või 1,5)', initialvalue=str(self.eesmark/60), parent=self.root)
        if value is None:
            return
        try:
            hours = float(value.replace(',', '.'))
            if not math.isfinite(hours) or not 1/60 <= hours <= 24:
                raise ValueError
            self.eesmark = round(hours*60)
            core.salvesta_eesmark(self.eesmark)
            self.joonistatud = None
        except ValueError:
            messagebox.showerror('Viga', 'Sisesta aeg vahemikus 1 minut kuni 24 tundi.')

    def markeeri(self, *_):
        self.viimane = time.monotonic()

    def alusta(self):
        if self.aktiivne:
            return
        try:
            from pynput import keyboard, mouse
            self.kuulajad = [mouse.Listener(on_move=self.markeeri, on_click=self.markeeri, on_scroll=self.markeeri), keyboard.Listener(on_press=self.markeeri)]
            self.viimane = float('-inf')
            for k in self.kuulajad:
                k.start()
        except Exception as e:
            self.peata()
            messagebox.showerror('Viga', str(e))
            return
        self.aktiivne = True
        self.start.config(state='disabled')
        self.stop.config(state='normal')

    def peata(self):
        self.aktiivne = False
        for k in self.kuulajad:
            k.stop()
        self.kuulajad = []
        self.start.config(state='normal')
        self.stop.config(state='disabled')
        self.salvesta()

    def salvesta(self):
        core.salvesta_andmed(self.andmed)
        self.salvestus = time.monotonic()

    def uuenda(self):
        paev = date.today().isoformat()
        now = time.monotonic()
        aktiivne = self.aktiivne and now-self.viimane <= core.TUHIKU_PIIR
        if aktiivne:
            self.andmed[paev] = self.andmed.get(paev, 0)+1
        sek = self.andmed.get(paev, 0)
        limit = self.eesmark*60
        self.aeg.config(text=f'{sek//3600:02d}:{sek//60%60:02d}:{sek%60:02d}')
        self.info.config(text=f'Eesmärk: {core.vorminda(limit)}  |  {sek/limit:.0%}')
        self.riba['value'] = min(100, sek/limit*100)
        self.olek.config(text='Aktiivne' if aktiivne else 'Ootab tegevust' if self.aktiivne else 'Jälgimine peatatud')
        if self.aktiivne and sek >= limit and self.hoiatatud != paev:
            self.hoiatatud = paev
            self.root.bell()
            self.olek.config(text='Päevane eesmärk saavutatud!')
            messagebox.showinfo('Eesmärk', 'Päevane eesmärk on saavutatud!', parent=self.root)
        if self.aktiivne and now-self.salvestus >= core.SALVESTUSVAHE:
            self.salvesta()
        key = (paev, self.eesmark, tuple(sorted((k,v//60) for k,v in self.andmed.items())))
        if key != self.joonistatud:
            self.joonista()
            self.joonistatud = key
        self.root.after(1000, self.uuenda)

    def joonista(self):
        days = core.viimased_paevad(self.andmed)
        self.kokku.config(text=f'7 päeva kokku: {core.vorminda(days.sum())}   |   Keskmine: {core.vorminda(days.mean())}')
        goal = self.eesmark/60
        weeks = pd.date_range(end=pd.Timestamp(date.today()) + pd.Timedelta(days=6-date.today().weekday()), periods=4, freq='W-SUN')
        totals = [sum(self.andmed.get((w-pd.Timedelta(days=i)).date().isoformat(),0) for i in range(7))/3600 for w in weeks]
        for ax, labels, vals, target, title in [(self.ax,days.index.strftime('%d.%m'),days.values/3600,goal,'Viimased 7 päeva'),(self.ax2,weeks.strftime('%d.%m'),totals,goal*7,'Viimased 4 nädalat')]:
            ax.clear()
            ax.bar(labels, vals, color=['#c45b54' if v>target else '#427aa1' for v in vals])
            ax.axhline(target, linestyle='--', color='#555555', label='Eesmärk')
            ax.set_title(title)
            ax.set_ylabel('Tunde')
            ax.tick_params(axis='x', labelrotation=45)
            ax.legend(fontsize=8)
        self.fig.tight_layout()
        self.canvas.draw_idle()

    def ekspordi(self):
        self.joonista()
        self.fig.savefig(core.GRAAFIKUFAIL, dpi=120)
        messagebox.showinfo('Graafik', f'Salvestatud: {core.GRAAFIKUFAIL}')

    def sulge(self):
        self.peata()
        self.root.destroy()

def main():
    root = tk.Tk()
    Rakendus(root)
    root.mainloop()

if __name__ == '__main__':
    main()
