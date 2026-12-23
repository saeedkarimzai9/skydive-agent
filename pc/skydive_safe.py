"""Skydive Safe - Step 1 Guide Mode
Run: python skydive_safe.py
Safety: asks Yes/No before every action. No delete/install/buy/send/publish.
"""
import subprocess, webbrowser
from tkinter import Tk, Label, Entry, Button, Text, END, BOTH, messagebox

SITES={"youtube":"https://youtube.com","roblox":"https://roblox.com","github":"https://github.com/saeedkarimzai9","google":"https://google.com"}
APPS={"notepad":"notepad.exe","calculator":"calc.exe","paint":"mspaint.exe","explorer":"explorer.exe"}

class App:
    def __init__(self,root):
        root.title("Skydive Safe - Guide Mode"); root.geometry("760x540"); root.configure(bg="#020617")
        Label(root,text="SKYDIVE SAFE",fg="#22d3ee",bg="#020617",font=("Arial",26,"bold")).pack(pady=12)
        Label(root,text="Guide mode: I tell you, you click. Drive mode asks Yes first.",fg="white",bg="#020617").pack()
        self.entry=Entry(root,font=("Arial",16)); self.entry.pack(fill="x",padx=18,pady=14)
        self.entry.insert(0,"open roblox"); self.entry.bind("<Return>",lambda e:self.run())
        Button(root,text="RUN",command=self.run,bg="#22c55e",font=("Arial",16,"bold"),padx=30,pady=10).pack()
        self.out=Text(root,font=("Consolas",12),bg="#0f172a",fg="#a5f3fc"); self.out.pack(fill=BOTH,expand=True,padx=18,pady=12)
        self.say("Salam Saeed. Try: open roblox, open youtube, guide settings, help")
    def say(self,t): self.out.insert(END,t+"\n"); self.out.see(END)
    def ask(self,a): return messagebox.askyesno("Permission",f"Skydive wants to:\n\n{a}\n\nAllow?")
    def run(self):
        c=self.entry.get().strip().lower().replace("please","").strip()
        self.say(f"\nYou: {c}")
        if c=="help": self.say("open youtube/roblox/github/google, open notepad/calculator, guide settings"); return
        if c.startswith("guide "):
            self.say(f"Guide: press Windows key, type {c[6:]}, click the top result. I did not click for you."); return
        if c.startswith("open "):
            name=c[5:].strip()
            if name in SITES:
                if self.ask(f"Open {name} website"): webbrowser.open(SITES[name]); self.say(f"Opened {name}")
                else: self.say("Cancelled")
                return
            if name in APPS:
                if self.ask(f"Open {name} app"): subprocess.Popen(APPS[name]); self.say(f"Opened {name}")
                else: self.say("Cancelled")
                return
            self.say("Not on safe list yet."); return
        self.say("Try help")
if __name__=="__main__":
    r=Tk(); App(r); r.mainloop()
