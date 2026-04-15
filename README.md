# 🚀 BGM AutoTyper

Welcome to **BGM AutoTyper**, a futuristic, sleek, and highly customizable hotkey typing assistant. Built entirely in Python using `customtkinter`, this app saves you from repetitive typing by binding multi-line text snippets to any keyboard shortcut.

Whether you're managing customer support, dropping repetitive programming snippets, or just chatting rapidly online, BGM AutoTyper lets you type complex messages lightning fast—without accidentally submitting them prematurely.

---

## ✨ Features

- **🦾 Futuristic UI Design:** Crafted with a dark-mode first, neon-green color theme leveraging Modern UI aesthetics via `customtkinter`.
- **⌨️ Live Keystroke Recording:** Forget struggling with complex shortcut syntax! Click the **"⏺ Record"** button, physically press your shortcut (e.g., `Ctrl` + `Shift` + `H`), and the app flawlessly registers the hotkey sequence.
- **⚡ Smart Multi-line Support:** BGM AutoTyper is "chat-friendly". It intelligently converts raw 'Enter' strokes (`\n`) into `Shift+Enter` combos while typing, preventing accidental early sends in apps like WhatsApp Web, Discord, and Slack.
- **⏱️ Precise Delay Controls:** Want it to type human-like? Adjust the artificial keystroke-delay down to the millisecond so that platforms don't mistake your tool for a malicious script.
- **💾 Auto-Saved Profiles:** Keep all of your data locally secured. Your configured hotkey arrays are silently saved via a `config.json` background file and persistently loaded whenever you open the app.
- **🏃 Standalone Ready:** Compiled down to a tiny, single `.exe` file using PyInstaller. You can run it seamlessly on Windows without ever installing Python!

---

## 🛠️ How to Use

1. Launch the Application (`main.exe`).
2. Click **`[+] Add Hotkey Config`**.
3. Hit the **`⏺ Record`** button and physically press the combination you'd like to use.
4. Set the exact message in the text block, and set your ideal delay (try `0.05` to start).
5. Press **`[ SAVE & ACTIVATE ]`**. 
6. Switch to any app... press your keys, and let the magic happen!

---

## 💻 Tech Stack & Developer Setup 

BGM AutoTyper can be set up via **[uv](https://github.com/astral-sh/uv)** (recommended for speed) or traditional **pip**.

### Option 1: Running locally with `uv` (Recommended)
1. Clone the repository and navigate into the folder:
   ```bash
   git clone https://github.com/your-username/bgm-autotyper.git
   cd bgm-autotyper
   ```
2. Initialize and install dependencies using `uv`:
   ```bash
   uv init
   uv add keyboard customtkinter pyinstaller
   ```
3. Run the script!
   ```bash
   uv run main.py
   ```

### Option 2: Running locally with standard `pip`
1. Clone the repository and navigate into the folder.
2. (Optional but recommended) Create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the script!
   ```bash
   python main.py
   ```

### Building the Executable:
If you want to compile your own `.exe` from the source script:
**Using uv:**
```bash
uv run pyinstaller --noconsole --onefile main.py
```
**Using pip:**
```bash
pyinstaller --noconsole --onefile main.py
```
The resulting executable will gracefully appear in the `/dist` directory.

---

## 📝 License & Credits

Created with passion by **Bhalaganapathy M**.  
Feel free to fork, expand, or borrow concepts for your own projects. Contributions and pull requests are always welcome!
