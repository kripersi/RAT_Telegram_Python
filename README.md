# Telegram RAT Bot

![Preview](https://github.com/kripersi/RAT_Telegram_Python/blob/main/screenshoots/main.jpeg)

This bot allows remote control of a computer via Telegram. It supports commands for gathering information, executing scripts, controlling input, downloading files, and much more.

---------------------------
🔧 Installation
---------------------------

## 1. Install Python 3.12
Download and install Python from the [official website](https://www.python.org/downloads/).  
**Important:** during installation, check the `Add Python to PATH` checkbox.

## 2. Download the script
Method 1:
```bash
git clone https://github.com/kripersi/RAT_Telegram_Python.git
cd RAT_Telegram_Python
```
Method 2:
```bash
curl -O https://github.com/kripersi/RAT_Telegram_Python/archive/refs/heads/main.zip
cd RAT_Telegram_Python
```

## 3. Install dependencies
```bash
pip install -r requirements.txt
```

## 4. Configure the bot
Open config.py and specify your details:
```bash
   token = 'YOUR_BOT_TOKEN'
   known_ids = ['YOUR_CHAT_ID']
```

## 5. Build the exe file
```bash
pyinstaller --onefile --noconsole --icon=edgebrowser.ico --name=MicrosoftEdge main.py
```

## 6. Then simply install this exe on ~~any PC~~ and run it, preferably do not leave the exe file in a conspicuous place

## 🚀 Auto-install from a USB drive (Plug & Play)
The bot supports automatic installation from a USB drive.

## How it works:
1. Copy the `.exe` to the USB drive
2. Insert the USB drive into the target computer
3. Run the `.exe` from the USB drive
4. The bot **automatically**:
   - Copies itself to `%APPDATA%\SYSTEM`
   - Adds itself to Windows startup
   - Launches the copy from the system
   - Terminates the process on the USB drive

> 💡 **After installation, the USB drive can be removed** - the bot will continue working from the system and will start on every boot

---------------------------
📋 Command list
---------------------------

🤖 **Bot main menu**


## 📌 Basic commands
- `/start` — Show command list
- `/ping` — Check bot activity

---

## 📷 Images and video
- `/capture_pc` — Take a screenshot of the screen
- `/video_pc` — Record screen video
- `/capture_webcam` — Take a photo from webcam
- `/webcam_record` — Record webcam video
- `/click_image` — Click on the location shown in the photo
- `/wallpaper` — Set desktop wallpaper

---

## 🎤 Microphone
- `/mic_record` — Record audio from microphone

---

## 📋 Clipboard
- `/clipboard_get` — Get text from clipboard
- `/clipboard_set` — Set text to clipboard

---

## 🔄 Processes
- `/processes` — Show process list with PID
- `/kill` — Kill process by PID

---

## 🔍 System information
- `/ip_info` — Show IP and geolocation
- `/pc_info` — Show system information
- `/ls` — Show folder contents
- `/drives` — Show drive list
- `/beep` — Play a beep sound

---

## 💻 System control
- `/shutdown` — Shut down computer
- `/reboot` — Reboot computer
- `/hot_keys` — Hotkeys (keyboard)
- `/close_tabs` — Close all open windows
- `/cmd_exec` — Execute command via CMD
- `/open_browser` — Open browser/link
- `/python_exec` — Execute Python expression or script

---

## 🔐 Logs and data
- `/keylogs` — Show key logs (keylogger)
- `/user_log` — Show user logs
- `/chrome_log` — Extract Chrome history
- `/edge_log` — Extract Edge history

---

## 📥 File operations
- `/download` — Download file from infected PC
- `/download_file` — Save file to infected PC (bot will request the file)
- `/create_more_folders` — Create folders with txt files on desktop
- `/run` — Run file

---

## 🖱️ Mouse control
- `/move_mouse_coord` — Move cursor to coordinates
- `/move_mouse` — Shift cursor (left/right/up/down)
- `/click_left_mouse` — Left click mouse
- `/click_right_mouse` — Right click mouse
- `/double_click` — Double left mouse click

---

## 📢 User interaction
- `/msg_box` — Show message on screen
- `/message_write` — Type text into active field

---

## ⚠️ Dangerous commands
- `/self_destruct` — Request bot deletion
- `/destroy` — Complete bot removal (after confirmation)

## 📁 Folders

logs/ — key and action logs
scripts/ — uploaded scripts
screenshots/ — screen screenshots
webcam/ — webcam photos

---------------------------
⚠️ IMPORTANT!
---------------------------

- This tool is intended for use only on authorized systems. Use this script for educational purposes only! Any unauthorized use of this tool without explicit permission is illegal. By downloading the script, you acknowledge that you are aware that it is also possible for others to connect to you. When using the script, you take responsibility upon yourself

---------------------------
👨‍💻 Author
---------------------------

tg: @Marpexiz
https://github.com/kripersi



![Preview](https://github.com/kripersi/RAT_Telegram_Python/blob/main/screenshoots/img.png)
![Preview](https://github.com/kripersi/RAT_Telegram_Python/blob/main/screenshoots/img_1.png)
![Preview](https://github.com/kripersi/RAT_Telegram_Python/blob/main/screenshoots/img_2.png)
![Preview](https://github.com/kripersi/RAT_Telegram_Python/blob/main/screenshoots/img_3.png)
![Preview](https://github.com/kripersi/RAT_Telegram_Python/blob/main/screenshoots/img_4.png)
![Preview](https://github.com/kripersi/RAT_Telegram_Python/blob/main/screenshoots/img_5.png)
