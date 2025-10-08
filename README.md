# 🚀 Rocket Dispersion Analysis - Web Application

A Flask-based web application for analyzing rocket trajectory dispersion patterns. Run it once on your computer and share with your entire rocket club via browser!

## ✨ Features

- **🌐 Web-Based Interface**: Modern, responsive design accessible from any browser
- **📊 Real-time Analysis**: Interactive trajectory dispersion visualization
- **📈 Statistical Analysis**: Mean, standard deviation, and range calculations
- **💾 Data Export**: Download simulation results as CSV files
- **📱 Multi-Device Support**: Works on desktop, tablet, and mobile
- **🎨 Modern UI**: Bootstrap 5 with gradient styling and smooth animations

## 🎯 Perfect for Rocket Clubs

- **Easy Sharing**: One person runs it, everyone accesses via link
- **No Installation for Users**: Club mates just need a browser
- **Cross-Platform**: Works on Windows, Mac, Linux, iOS, Android
- **Collaborative**: Everyone sees the same tool and results

## 📋 Requirements

- Python 3.7 or higher
- Flask
- NumPy
- Matplotlib

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python run_web_app.py
```

Or manually:
```bash
python app.py
```

### 3. Open in Browser
Navigate to: **`http://localhost:5000`**

## 🌍 Sharing with Club Mates

### Same Network (WiFi)
1. Find your IP address:
   - **Windows**: `ipconfig` → Look for IPv4 Address
   - **Mac/Linux**: `ifconfig` → Look for inet address

2. Share the link with club mates:
   ```
   http://YOUR-IP-ADDRESS:5000
   ```
   Example: `http://192.168.1.100:5000`

3. They open it in their browser - Done! ✅

### Remote Access (Different Networks)
Use **ngrok** for easy sharing:
```bash
ngrok http 5000
```
Share the generated ngrok URL (e.g., `https://abc123.ngrok.io`)

## 📊 Input Parameters

- **Rocket Mass**: Mass of the rocket (0.1 - 100 kg)
- **Launch Angle**: Launch angle (0 - 90 degrees)
- **Thrust**: Thrust force (1 - 1000 N)
- **Wind Speed**: Wind speed (0 - 50 m/s)
- **Number of Simulations**: Monte Carlo simulation runs (10 - 10,000)

## 🎨 User Interface

The web application features:
- Clean, gradient-styled interface
- Real-time form validation
- Interactive matplotlib plots
- Downloadable CSV results
- Loading animations during simulation
- Responsive design for all screen sizes

## 🔧 Current Implementation

The application includes:
- Complete Flask backend with RESTful API
- Modern HTML/CSS/JavaScript frontend
- Placeholder simulation function (ready for actual rocket physics)
- Matplotlib integration for web plotting
- Input validation and error handling
- CSV data export functionality

## 🚀 Future Development

The `simulate_rocket_dispersion()` function in `app.py` is a placeholder. Replace it with actual rocket physics including:
- Realistic ballistic trajectory calculations
- Atmospheric drag effects
- Wind influence modeling
- Monte Carlo uncertainty propagation
- 6-DOF dynamics (optional)

## 📁 Project Structure

```
Rocket Dispersion GUI/
├── app.py                  # Flask backend (main application)
├── run_web_app.py         # Easy startup script
├── templates/
│   └── index.html         # Web interface
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── CLUB_SETUP_GUIDE.md   # Detailed sharing guide
```

## 🛠️ Development

### Running in Debug Mode
```bash
python app.py
```
The app runs with `debug=True` for development.

### API Endpoints
- `GET /` - Main application page
- `POST /run_simulation` - Run simulation with parameters
- `GET /download_data` - Download last simulation as CSV

### Modifying the Simulation
Edit the `simulate_rocket_dispersion()` function in `app.py` to implement your rocket physics model.

## 📞 Troubleshooting

| Issue | Solution |
|-------|----------|
| Port 5000 already in use | Change port in `app.py`: `app.run(port=5001)` |
| Can't access from other devices | Check firewall settings, ensure same network |
| Matplotlib errors | Reinstall: `pip install --upgrade matplotlib` |
| ModuleNotFoundError | Run: `pip install -r requirements.txt` |

## 🎓 For Rocket Clubs

This tool is designed for rocket club use:
1. **During Design Reviews**: Analyze different rocket configurations
2. **Pre-Launch Planning**: Predict landing dispersion zones
3. **Post-Flight Analysis**: Compare predictions with actual results
4. **Educational**: Teach trajectory analysis and Monte Carlo methods

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

To add features or improve the simulation:
1. Fork the repository
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## 📚 Resources

- Flask Documentation: https://flask.palletsprojects.com/
- Matplotlib Documentation: https://matplotlib.org/
- NumPy Documentation: https://numpy.org/doc/

---

**Built for Rocket Clubs** 🚀 | **Easy to Share** 🌐 | **Professional Results** 📊
