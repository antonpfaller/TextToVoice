# Stimmklon - Text in Audio mit geklonter Stimme (offline, Chatterbox Multilingual)
import os, re, sys, threading, datetime
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

BASIS = Path(__file__).resolve().parent
REFERENZ = BASIS / "stimme" / "referenz.wav"
AUSGABE = BASIS / "ausgabe"
AUSGABE.mkdir(exist_ok=True)

modell = None


def text_aufteilen(text, max_len=220):
    """Teilt langen Text in Saetze/Stuecke, damit das Modell nicht abbricht (ca. 40 s pro Stueck)."""
    text = " ".join(text.split())
    saetze = re.split(r"(?<=[.!?…])\s+", text)
    stuecke = []
    for s in saetze:
        while len(s) > max_len:
            schnitt = max(s.rfind(",", 0, max_len), s.rfind(";", 0, max_len), s.rfind(" ", 0, max_len))
            if schnitt <= 0:
                schnitt = max_len
            stuecke.append(s[: schnitt + 1].strip())
            s = s[schnitt + 1 :].strip()
        if s:
            stuecke.append(s)
    return stuecke


class App:
    def __init__(self, root):
        self.root = root
        root.title("Stimmklon - Text zu Sprache  |  by Anton Pfaller")
        root.geometry("720x520")

        ttk.Label(root, text="Text eingeben:").pack(anchor="w", padx=10, pady=(10, 0))
        self.textfeld = tk.Text(root, wrap="word", height=14, font=("Segoe UI", 11))
        self.textfeld.pack(fill="both", expand=True, padx=10, pady=5)

        regler = ttk.Frame(root)
        regler.pack(fill="x", padx=10)
        self.ausdruck = tk.DoubleVar(value=0.5)
        self.tempo = tk.DoubleVar(value=0.5)
        ttk.Label(regler, text="Ausdruck/Emotion").grid(row=0, column=0, sticky="w")
        ttk.Scale(regler, from_=0.25, to=1.5, variable=self.ausdruck, length=220).grid(row=0, column=1, padx=5)
        ttk.Label(regler, text="Nähe zur Referenz (cfg)").grid(row=1, column=0, sticky="w")
        ttk.Scale(regler, from_=0.0, to=1.0, variable=self.tempo, length=220).grid(row=1, column=1, padx=5)
        ttk.Label(regler, text="Standard 0,5 / 0,5. Klingt es gehetzt: cfg runter.").grid(row=0, column=2, rowspan=2, padx=10, sticky="w")

        knoepfe = ttk.Frame(root)
        knoepfe.pack(fill="x", padx=10, pady=8)
        self.btn = ttk.Button(knoepfe, text="Audio erzeugen", command=self.start, state="disabled")
        self.btn.pack(side="left")
        ttk.Button(knoepfe, text="Andere Referenzstimme…", command=self.referenz_waehlen).pack(side="left", padx=8)
        ttk.Button(knoepfe, text="Ausgabeordner öffnen", command=lambda: os.startfile(AUSGABE)).pack(side="left")

        self.status = tk.StringVar(value="Lade Modell … (beim ersten Start wird es heruntergeladen, ca. 3 GB)")
        fuss = ttk.Frame(root)
        fuss.pack(fill="x", padx=10, pady=(0, 10))
        ttk.Label(fuss, textvariable=self.status, foreground="#555").pack(side="left")
        ttk.Label(fuss, text="© Anton Pfaller", foreground="#888").pack(side="right")

        self.referenz = REFERENZ
        threading.Thread(target=self.modell_laden, daemon=True).start()

    def set_status(self, txt):
        self.root.after(0, self.status.set, txt)

    def modell_laden(self):
        global modell
        try:
            from chatterbox.mtl_tts import ChatterboxMultilingualTTS
            modell = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
            self.set_status(f"Bereit. Referenz: {self.referenz.name}")
            self.root.after(0, lambda: self.btn.config(state="normal"))
        except Exception as e:
            self.set_status("Fehler beim Laden des Modells.")
            self.root.after(0, lambda: messagebox.showerror("Fehler", str(e)))

    def referenz_waehlen(self):
        pfad = filedialog.askopenfilename(title="Referenz-Audio wählen",
                                          filetypes=[("Audio", "*.wav *.mp3 *.flac *.m4a"), ("Alle", "*.*")])
        if pfad:
            self.referenz = Path(pfad)
            self.status.set(f"Referenz: {self.referenz.name}")

    def start(self):
        text = self.textfeld.get("1.0", "end").strip()
        if not text:
            messagebox.showinfo("Hinweis", "Bitte zuerst Text eingeben.")
            return
        self.btn.config(state="disabled")
        threading.Thread(target=self.erzeugen, args=(text,), daemon=True).start()

    def erzeugen(self, text):
        import torch, torchaudio
        try:
            stuecke = text_aufteilen(text)
            pause = torch.zeros(1, int(modell.sr * 0.3))
            teile = []
            for i, s in enumerate(stuecke, 1):
                self.set_status(f"Erzeuge Teil {i} von {len(stuecke)} …")
                wav = modell.generate(s, language_id="de", audio_prompt_path=str(self.referenz),
                                      exaggeration=self.ausdruck.get(), cfg_weight=self.tempo.get())
                teile += [wav.cpu(), pause]
            audio = torch.cat(teile[:-1], dim=1)
            name = AUSGABE / f"sprache_{datetime.datetime.now():%Y-%m-%d_%H-%M-%S}.wav"
            torchaudio.save(str(name), audio, modell.sr)
            self.set_status(f"Fertig: {name.name}")
            os.startfile(name)
        except Exception as e:
            self.set_status("Fehler bei der Erzeugung.")
            self.root.after(0, lambda: messagebox.showerror("Fehler", str(e)))
        finally:
            self.root.after(0, lambda: self.btn.config(state="normal"))


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
