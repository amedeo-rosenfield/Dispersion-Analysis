# 🚀 Rocket Dispersion Analysis - Club Setup Guide

## For Club Sharing: Use the Web Application (Flask)

---

## 📋 Setup Instructions (One-Time, On Your Computer)

### Step 1: Install Dependencies
```bash
pip install Flask numpy matplotlib
```

### Step 2: Start the Server
```bash
python run_web_app.py
```

You should see:
```
🚀 Rocket Dispersion Analysis Web Application
==================================================
✅ Python version: 3.11.x
✅ All packages installed successfully
✅ Directory structure ready

🌐 Starting Flask web application...
📱 The application will be available at: http://localhost:5000
🔄 Press Ctrl+C to stop the server
```

---

## 🌍 Sharing with Club Mates

### Option 1: Same Room/Network (Easiest)
If club mates are on the same WiFi/network:

1. Find your computer's IP address:
   - **Windows:** Open Command Prompt and type: `ipconfig`
   - Look for "IPv4 Address" (e.g., 192.168.1.100)

2. Share this link with club mates:
   ```
   http://YOUR-IP-ADDRESS:5000
   ```
   Example: `http://192.168.1.100:5000`

3. They open it in their browser - Done! ✅

### Option 2: Remote Access (If Not Same Network)
For club mates not on your network, use one of these:

**A) ngrok (Easiest for testing):**
```bash
# Install ngrok from: https://ngrok.com/download
ngrok http 5000
```
Share the ngrok URL (e.g., `https://abc123.ngrok.io`)

**B) Deploy to cloud (For permanent access):**
- Deploy to Heroku, Render, or PythonAnywhere
- I can help with this if needed!

---

## 🎯 What Club Mates Will See

When they open the link in their browser:
- Modern, responsive web interface
- Input fields for rocket parameters
- "Run Simulation" button
- Interactive plots
- Statistics display
- Download results as CSV

**No installation needed on their end!**

---

## 📱 Compatible Devices

The web app works on:
- ✅ Windows PCs
- ✅ Mac computers
- ✅ Linux machines
- ✅ Tablets (iPad, Android)
- ✅ Smartphones
- ✅ Any device with a modern browser

---

## 🔧 Troubleshooting

### "Can't access the link"
- Make sure you're on the same WiFi network
- Check if firewall is blocking port 5000
- Verify the IP address is correct

### "Page not loading"
- Ensure the Flask app is running on your computer
- Try using your computer's IP instead of localhost

### Want to stop the server?
- Press `Ctrl+C` in the terminal

---

## 🚀 Quick Start Commands

**Start the server:**
```bash
python run_web_app.py
```

**Access locally (on your computer):**
```
http://localhost:5000
```

**Share with club mates (same network):**
```
http://YOUR-IP-ADDRESS:5000
```

---

## 💡 Pro Tips for Club Use

1. **Keep it running:** Leave the Flask app running during club meetings
2. **Share screen:** Use Zoom/Teams to show results to everyone
3. **Save results:** Everyone can download CSV files of simulations
4. **Update easily:** Just update files on your computer, everyone gets changes
5. **Add features:** Easy to add more functionality to the web interface

---

## ⚡ Alternative: Desktop App for Personal Use

If a club mate wants to run it locally on their own computer:
```bash
# They need to:
1. Install Python
2. pip install matplotlib numpy
3. Download rocket_dispersion_gui.py
4. python rocket_dispersion_gui.py
```

**But this is harder - recommend web app instead!**

---

## 📞 Need Help?

Common issues and solutions:

| Problem | Solution |
|---------|----------|
| Port 5000 already in use | Use a different port: `python app.py --port 5001` |
| Can't find IP address | Use `ipconfig` (Windows) or `ifconfig` (Mac/Linux) |
| Club mates can't access | Check firewall and network settings |
| Want HTTPS | Use ngrok or deploy to cloud |

---

**Recommended for Club: Flask Web App** 🌐

Run once on your computer → Everyone accesses via browser → Easy sharing! ✅

