"""Skydive Safe - Step 1 Guide Mode
Run: python skydive_safe.py
Safety: asks Yes/No before every action. No delete/install/buy/send/publish.
"""
import subprocess, webbrowser, re, os
from pathlib import Path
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
        self.say("Salam Saeed. Say anything: open notepad make HTML page, calculator 6 times 7, switch windows, skip ad, open youtube")
    def say(self,t): self.out.insert(END,t+"\n"); self.out.see(END)
    def ask(self,a): return messagebox.askyesno("Permission",f"Skydive wants to:\n\n{a}\n\nAllow?")
    def run(self):
        c=self.entry.get().strip().lower().replace("please","").strip()
        self.say(f"\nYou: {c}")

        # Calculator: "calculator 6 times 7" / "what is 6 x 7"
        m=re.search(r'(-?\d+(?:\.\d+)?)\s*(times|x|\*|plus|\+|minus|-|divided by|/)\s*(-?\d+(?:\.\d+)?)',c)
        if m and any(w in c for w in ("calculator","what is","calculate","times","plus","minus")):
            a=float(m.group(1)); op=m.group(2); b=float(m.group(3))
            ans=a*b if op in ("times","x","*") else a+b if op in ("plus","+") else a-b if op in ("minus","-") else (a/b if b else 0)
            self.say(f"{a:g} {op} {b:g} = {ans:g}")
            if self.ask("Open Calculator app too?"): subprocess.Popen("calc.exe")
            return
        if "switch window" in c or c=="switch windows":
            if self.ask("Switch window with Alt+Tab?"):
                subprocess.run(["powershell","-NoProfile","-Command","Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('%{TAB}')"])
                self.say("Switched window.")
            return
        if "skip" in c and "ad" in c:
            self.say("Guide: click Skip Ad button bottom-right of YouTube video. I cannot click inside YouTube safely yet.")
            if self.ask("Try Tab + Enter to skip ad?"):
                subprocess.run(["powershell","-NoProfile","-Command","Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{TAB}{TAB}{ENTER}')"])
            return
        if "notepad" in c and ("html" in c or "page" in c):
            html="<!doctype html>\n<title>Saeed Page</title>\n<h1 style='color:cyan;background:#020617'>Salam, I am Saeed</h1>\n<p>My Skydive Agent made this.</p>\n"
            path=Path.home()/"Desktop"/"saeed-page.html"
            if self.ask(f"Make HTML page on Desktop and open Notepad?\n{path}"):
                path.write_text(html,encoding="utf-8")
                subprocess.Popen(["notepad.exe",str(path)])
                self.say(f"Made {path}. Double-click it to see page.")
            return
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
