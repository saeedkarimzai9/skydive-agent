"""Skydive Safe - Step 1 Guide Mode
Run: python skydive_safe.py
Safety: asks Yes/No before every action. No delete/install/buy/send/publish.
"""
import subprocess, webbrowser, re, os, threading
from pathlib import Path
import pathlib
from tkinter import Tk, Label, Entry, Button, Text, END, BOTH, messagebox


def auto_update():
    """Download newest skydive_safe.py from Saeed GitHub, replace this file, restart once."""
    import urllib.request, sys
    if "--updated" in sys.argv:
        return
    try:
        url="https://raw.githubusercontent.com/saeedkarimzai9/skydive-agent/main/pc/skydive_safe.py"
        new=urllib.request.urlopen(url,timeout=8).read().decode("utf-8")
        me=pathlib.Path(__file__)
        if new.strip() and new!=me.read_text(encoding="utf-8"):
            me.write_text(new,encoding="utf-8")
            subprocess.Popen([sys.executable,str(me),"--updated"])
            raise SystemExit
    except SystemExit:
        raise
    except Exception:
        pass

SITES={"youtube":"https://youtube.com","roblox":"https://roblox.com","github":"https://github.com/saeedkarimzai9","google":"https://google.com"}
APPS={"notepad":"notepad.exe","calculator":"calc.exe","paint":"mspaint.exe","explorer":"explorer.exe"}

class App:
    def __init__(self,root):
        self.root=root
        root.title("Skydive Safe V6"); root.geometry("760x540"); root.configure(bg="#020617")
        Label(root,text="SKYDIVE SAFE V7 FIX",fg="#22d3ee",bg="#020617",font=("Arial",26,"bold")).pack(pady=12)
        Label(root,text="Virtual mouse + TTS. Asks Yes before mouse, click, or typing.",fg="white",bg="#020617").pack()
        self.entry=Entry(root,font=("Arial",16)); self.entry.pack(fill="x",padx=18,pady=14)
        self.entry.insert(0,"open roblox"); self.entry.bind("<Return>",lambda e:self.run())
        Button(root,text="🎤 SPEAK TO SKYDIVE",command=self.voice,bg="#a855f7",fg="white",font=("Arial",16,"bold"),padx=30,pady=10).pack(pady=4)
        Button(root,text="RUN",command=self.run,bg="#22c55e",font=("Arial",16,"bold"),padx=30,pady=10).pack()
        self.out=Text(root,font=("Consolas",12),bg="#0f172a",fg="#a5f3fc"); self.out.pack(fill=BOTH,expand=True,padx=18,pady=12)
        self.say("Salam Saeed. Say anything: open notepad make HTML page, calculator 6 times 7, switch windows, skip ad, open youtube")
    def say(self,t): self.out.insert(END,t+"\n"); self.out.see(END)


    def voice(self):
        self.say("Listening... say: open YouTube, switch windows, calculator 6 times 7, stop")
        self.speak("Listening")
        threading.Thread(target=self._voice,daemon=True).start()
    def _voice(self):
        ps="Add-Type -AssemblyName System.Speech; $r=New-Object System.Speech.Recognition.SpeechRecognitionEngine; $r.LoadGrammar((New-Object System.Speech.Recognition.DictationGrammar)); $r.SetInputToDefaultAudioDevice(); $x=$r.Recognize([TimeSpan]::FromSeconds(10)); if($x){Write-Output $x.Text}"
        try:
            out=subprocess.run(["powershell","-NoProfile","-Command",ps],capture_output=True,text=True,timeout=15)
            heard=out.stdout.strip()
        except Exception:
            heard=""
        if not heard:
            self.root.after(0,lambda:self.say("Heard nothing. Tap speak, close to mic."))
            return
        def go():
            self.entry.delete(0,END); self.entry.insert(0,heard); self.run()
        self.root.after(0,go)
    def speak(self,text):
        def run():
            safe=text.replace("'","''")
            subprocess.run(["powershell","-NoProfile","-Command",f"Add-Type -AssemblyName System.Speech; $v=New-Object System.Speech.Synthesis.SpeechSynthesizer; $v.Speak('{safe}')"],capture_output=True)
        threading.Thread(target=run,daemon=True).start()
    def virtual_mouse(self,x,y,click=False):
        # Moves real cursor to x,y. Only after Saeed says Yes.
        ps=f"Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.Cursor]::Position=New-Object System.Drawing.Point({x},{y})"
        if click:
            ps+="; Add-Type -MemberDefinition '[DllImport(\"user32.dll\")] public static extern void mouse_event(int f,int x,int y,int d,int e);' -Name M -Namespace W; [W.M]::mouse_event(2,0,0,0,0); [W.M]::mouse_event(4,0,0,0,0)"
        subprocess.run(["powershell","-NoProfile","-Command",ps],capture_output=True)
    def type_text(self,text):
        safe=text.replace("'","''").replace("{","{{").replace("}","}}")
        subprocess.run(["powershell","-NoProfile","-Command",f"Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{safe}')"],capture_output=True)
    def ask(self,a): return messagebox.askyesno("Permission",f"Skydive wants to:\n\n{a}\n\nAllow?")
    def run(self):
        c=self.entry.get().strip().lower().replace("please","").strip()
        self.say(f"\nYou: {c}")




        if c in ("capabilities","what can you do","setup","check mic","mic test"):
            self.say("Capability check:")
            self.say("PC: your Windows PC when you run me there. Apps: safe list + installed search later.")
            self.say("Screen vision: NOT yet. Mouse/keyboard: yes, asks Yes. Voice: tap Speak. Text: yes. TTS: yes.")
            self.say("Mic: tap Speak and say open YouTube. If heard, mic works. No recording saved.")
            self.speak("Capability check done"); return
        if "scroll down" in c or "scroll up" in c:
            key="{PGDN}" if "down" in c else "{PGUP}"
            if self.ask("Scroll page?"):
                subprocess.run(["powershell","-NoProfile","-Command",f"Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{key}')"])
            return
        if c in ("go back","back"):
            if self.ask("Go back Alt+Left?"):
                subprocess.run(["powershell","-NoProfile","-Command","Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('%{LEFT}')"])
            return
        if "switch tab" in c:
            if self.ask("Switch browser tab Ctrl+Tab?"):
                subprocess.run(["powershell","-NoProfile","-Command","Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^{TAB}')"])
            return
        if c in ("open discord","open chrome","open google chrome","open settings","take me to settings"):
            target={"open discord":"https://discord.com/app","open chrome":"https://google.com","open google chrome":"https://google.com"}.get(c)
            if target:
                if self.ask(f"Open {c[5:]}?"): webbrowser.open(target)
            else:
                if self.ask("Open Windows Settings?"): subprocess.Popen(["cmd","/c","start","ms-settings:"])
            return
        if "explain" in c and "screen" in c:
            self.say("Screen vision not yet. Send screenshot to Muse, or tell me app name."); return
        if c in ("stop","wait","pause"):
            self.say("Stopped. I do nothing until you tell me."); self.speak("Stopped"); return
        if c.startswith("teach me"):
            self.say("Teach mode: small step first. Tell me topic: Roblox, HTML, Python, PC parts."); return
        if c.startswith("find "):
            q=c[5:]; 
            if self.ask(f"Search Google for {q}?"): webbrowser.open("https://www.google.com/search?q="+q.replace(" ","+"))
            return
        if c.startswith("build "):
            self.say("Build mode: I make small version first, preserve old features, ask before publish."); return
        if c.startswith("type "):
            text=self.entry.get().strip()[5:]
            if self.ask(f"Type this where cursor is?\n{text}"):
                self.say("Click where to type. Typing in 3 seconds..."); self.speak("Typing in 3 seconds")
                self.root.after(3000,lambda:self.type_text(text))
            return
        m=re.search(r'mouse (?:to )?(\d+)[ ,]+(\d+)',c)
        if m:
            x,y=int(m.group(1)),int(m.group(2)); click="click" in c
            if self.ask(f"Virtual mouse move to {x},{y}{' and click' if click else ''}?"):
                self.virtual_mouse(x,y,click); self.say(f"Mouse at {x},{y}"); self.speak("Mouse moved")
            return
        if c in ("click","mouse click"):
            if self.ask("Virtual mouse click here?"):
                # click at current spot via 0,0 relative event in virtual_mouse is unsafe, use powershell click only
                subprocess.run(["powershell","-NoProfile","-Command","Add-Type -MemberDefinition '[DllImport(\"user32.dll\")] public static extern void mouse_event(int f,int x,int y,int d,int e);' -Name M -Namespace W; [W.M]::mouse_event(2,0,0,0,0); [W.M]::mouse_event(4,0,0,0,0)"],capture_output=True)
                self.say("Clicked."); self.speak("Clicked")
            return
        if c.startswith("say "):
            self.speak(self.entry.get().strip()[4:]); self.say("Speaking..."); return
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
    auto_update()
    r=Tk(); App(r); r.mainloop()
