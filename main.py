import os
import json
import time
import threading
import keyboard
import tkinter.messagebox as messagebox
import customtkinter as ctk

# Configurations for the file
CONFIG_FILE = "config.json"
DEFAULT_CONFIG = {
    "appearance_mode": "Dark",
    "hotkeys": []
}

class AutoTyperApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("BGM AutoTyper")
        self.geometry("700x600")
        
        self.config_data = self.load_config()
        ctk.set_appearance_mode(self.config_data.get("appearance_mode", "Dark"))
        ctk.set_default_color_theme("green") # Neon green futuristic contrast
        
        self.hotkey_frames = []
        self.active_hooks = {} # to keep track of active keyboard registered hooks
        
        # Keep track if typing is running so we don't overlap typings aggressively (optional lock)
        self.typing_lock = threading.Lock()

        # UI Architecture
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        # Header
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, sticky="ew", padx=20, pady=10)
        
        self.title_label = ctk.CTkLabel(self.header_frame, text="B G M  A U T O T Y P E R", 
                                        font=ctk.CTkFont(family="Courier", size=24, weight="bold"))
        self.title_label.pack(side="left")
        
        self.mode_switch = ctk.CTkSwitch(self.header_frame, text="Dark Mode", command=self.toggle_mode)
        self.mode_switch.pack(side="right")
        if self.config_data.get("appearance_mode") == "Dark":
            self.mode_switch.select()
            
        # Main content area (Scrollable)
        self.scrollable_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scrollable_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)
        
        # Buttons area
        self.actions_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.actions_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=10)
        
        self.add_btn = ctk.CTkButton(self.actions_frame, text="[+] Add Hotkey Config", width=200, 
                                     command=self.add_hotkey_row, font=ctk.CTkFont(weight="bold"))
        self.add_btn.pack(side="left", padx=10)
        
        self.save_btn = ctk.CTkButton(self.actions_frame, text="[ SAVE & ACTIVATE ]", width=200, 
                                      command=self.save_and_activate, fg_color="#ff5e00", hover_color="#c44a00", 
                                      font=ctk.CTkFont(weight="bold"))
        self.save_btn.pack(side="right", padx=10)
        
        # Footer
        self.footer_label = ctk.CTkLabel(self, text="Created by Bhalaganapathy M", 
                                         font=ctk.CTkFont(size=12, slant="italic"), text_color="gray")
        self.footer_label.grid(row=3, column=0, pady=(0, 10))
        
        # Load existing UI
        self.load_ui_from_config()

    def load_config(self):
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r") as f:
                    return json.load(f)
            except:
                return DEFAULT_CONFIG.copy()
        return DEFAULT_CONFIG.copy()

    def save_config(self):
        with open(CONFIG_FILE, "w") as f:
            json.dump(self.config_data, f, indent=4)

    def toggle_mode(self):
        if self.mode_switch.get() == 1:
            ctk.set_appearance_mode("Dark")
            self.config_data["appearance_mode"] = "Dark"
        else:
            ctk.set_appearance_mode("Light")
            self.config_data["appearance_mode"] = "Light"
        self.save_config()

    def add_hotkey_row(self, hk="", delay="0.05", txt=""):
        frame = ctk.CTkFrame(self.scrollable_frame, border_width=1, border_color="#333333")
        frame.pack(fill="x", pady=5)
        
        frame.grid_columnconfigure(1, weight=1)
        
        # Row 1: Hotkey and Delay
        row1 = ctk.CTkFrame(frame, fg_color="transparent")
        row1.pack(fill="x", padx=10, pady=(10, 5))
        
        hk_label = ctk.CTkLabel(row1, text="Hotkey:")
        hk_label.pack(side="left", padx=(0, 5))
        hk_entry = ctk.CTkEntry(row1, width=150, placeholder_text="e.g., ctrl+shift+a")
        hk_entry.insert(0, hk)
        hk_entry.pack(side="left")
        
        record_btn = ctk.CTkButton(row1, text="⏺ Record", width=60, fg_color="#1d942d", hover_color="#146c20", 
                                   command=lambda e=hk_entry: self.record_hotkey(e))
        record_btn.pack(side="left", padx=(5, 10))
        
        d_label = ctk.CTkLabel(row1, text="Delay (sec):")
        d_label.pack(side="left", padx=(5, 5))
        d_entry = ctk.CTkEntry(row1, width=80)
        d_entry.insert(0, delay)
        d_entry.pack(side="left")
        
        remove_btn = ctk.CTkButton(row1, text="[ X ]", width=40, fg_color="#b82121", hover_color="#8f1818", 
                                   command=lambda f=frame: self.remove_hotkey_row(f))
        remove_btn.pack(side="right")
        
        # Row 2: Text string definition
        row2 = ctk.CTkFrame(frame, fg_color="transparent")
        row2.pack(fill="x", padx=10, pady=(0, 10))
        
        t_label = ctk.CTkLabel(row2, text="Text:")
        t_label.pack(side="left", anchor="n", padx=(0, 5))
        t_textbox = ctk.CTkTextbox(row2, height=60)
        t_textbox.insert("1.0", txt)
        t_textbox.pack(side="left", fill="x", expand=True)
        
        self.hotkey_frames.append({
            "frame": frame,
            "hk_entry": hk_entry,
            "d_entry": d_entry,
            "t_textbox": t_textbox
        })
        
    def record_hotkey(self, entry_widget):
        entry_widget.delete(0, "end")
        entry_widget.insert(0, "Press your keys...")
        entry_widget.configure(state="disabled")
        
        def capture():
            try:
                hk = keyboard.read_hotkey(suppress=False)
                self.after(10, lambda: self._update_entry(entry_widget, hk))
            except Exception:
                self.after(10, lambda: self._update_entry(entry_widget, ""))
                
        threading.Thread(target=capture, daemon=True).start()

    def _update_entry(self, entry_widget, hk):
        entry_widget.configure(state="normal")
        entry_widget.delete(0, "end")
        if hk:
            entry_widget.insert(0, hk)
        
    def remove_hotkey_row(self, frame):
        for item in self.hotkey_frames:
            if item["frame"] == frame:
                self.hotkey_frames.remove(item)
                frame.destroy()
                break

    def load_ui_from_config(self):
        for hk_item in self.config_data.get("hotkeys", []):
            self.add_hotkey_row(hk_item.get("hotkey", ""), str(hk_item.get("delay", 0.05)), hk_item.get("text", ""))

    def gather_data_and_save(self):
        hotkeys_data = []
        for item in self.hotkey_frames:
            hk = item["hk_entry"].get().strip()
            # handle case of empty entries safely
            try:
                delay = float(item["d_entry"].get().strip())
            except ValueError:
                delay = 0.05
            txt = item["t_textbox"].get("1.0", "end-1c")
            
            if hk and txt:
                hotkeys_data.append({
                    "hotkey": hk,
                    "delay": delay,
                    "text": txt
                })
        
        self.config_data["hotkeys"] = hotkeys_data
        self.save_config()
        return hotkeys_data

    def unregister_all_hooks(self):
        for hk in list(self.active_hooks.keys()):
            try:
                keyboard.remove_hotkey(hk)
            except Exception:
                pass
        self.active_hooks.clear()

    def save_and_activate(self):
        hotkeys_data = self.gather_data_and_save()
        self.unregister_all_hooks()
        
        success_count = 0
        error_msgs = []
        for hk_data in hotkeys_data:
            hk = hk_data["hotkey"]
            txt = hk_data["text"]
            delay = hk_data["delay"]
            try:
                # Constrain: validate using parse_hotkey
                keyboard.parse_hotkey(hk)
                # Add hotkey without suppressing original key to avoid breaking regular typing (e.g., single letter hotkeys)
                keyboard.add_hotkey(hk, self.trigger_type, args=(txt, delay), suppress=False)
                self.active_hooks[hk] = True
                success_count += 1
            except ValueError:
                error_msgs.append(f"Invalid hotkey format: '{hk}'")
            except Exception as e:
                error_msgs.append(f"Failed to bind '{hk}': {str(e)}")
                
        if error_msgs:
            messagebox.showerror("Hotkey Error", "\n".join(error_msgs))
                
        # Brief visual feedback on the button
        self.save_btn.configure(text=f"[ ACTIVATED: {success_count} HOTKEYS ]", fg_color="#1d942d")
        self.after(2000, lambda: self.save_btn.configure(text="[ SAVE & ACTIVATE ]", fg_color="#ff5e00"))

    def trigger_type(self, text, delay):
        # We spawn a thread to handle typing so the UI/Keyboard hook doesn't hang
        threading.Thread(target=self._type_text, args=(text, delay), daemon=True).start()

    def _type_text(self, text, delay):
        with self.typing_lock:
            # We add a small initial delay to avoid modifiers currently pressed interfering with output initially.
            time.sleep(0.1) 
            for char in text:
                # Type characters one by one with a delay
                if char == '\n':
                    keyboard.send('shift+enter')
                else:
                    keyboard.write(char)
                time.sleep(delay)

if __name__ == "__main__":
    app = AutoTyperApp()
    app.mainloop()
