# How to Run the Web Interface?

## Quick Start

### 1. Start the Web Server

```bash
cd "C:\USER\Project"
python web_app.py
```

### 2. Open in Browser

After the server starts, open this address in your browser:

```
http://localhost:5000
```

### 3. Log In

**Default User:**
- Username: `admin`
- Password: `admin123`

## Features

### 🎮 Main Dashboard
- **Statistics**: Total block count, blockchain status, satellite status
- **Command Center**: Send commands to satellite
- **Blockchain Viewer**: View all blocks in real-time
- **Satellite Status**: Monitor executed commands

### 🚀 Send Commands
1. Enter a command in the left panel or select a quick command
2. Click the "Send Command" button
3. Command automatically:
  - Gets encrypted (AES-256)
  - Added to blockchain
  - Verified by satellite
  - Executed

### ⛓️ View Blockchain
- See all blocks in the right panel
- For each block:
  - Block number
  - Timestamp
  - Command
  - User
  - Hash value
- Refresh with "Refresh" button
- Check integrity with "Verify Blockchain Integrity"

### 📊 Real-Time Updates
- Statistics auto-update every 5 seconds
- All panels update instantly when you send a command

## Example Commands

```
ROTATE_ANTENNA_45_DEGREES
CAPTURE_IMAGE_SECTOR_A
TRANSMIT_DATA_PACKAGE_1
ADJUST_ORBIT_ALTITUDE_500KM
ACTIVATE_SOLAR_PANELS
CALIBRATE_SENSORS
```

## How to Present

### Scenario 1: Basic Demo
1. Start the web application
2. Log in (admin/admin123)
3. Send a command
4. Show the block created in blockchain
5. Verify blockchain integrity

### Scenario 2: Detailed Presentation
1. **Login Screen**: Explain security features
2. **Dashboard**: Show statistics
3. **Send Commands**: Send 3-4 different commands
4. **Blockchain**: Show how blocks are linked
5. **Verification**: Test blockchain integrity
6. **Satellite Status**: Show executed commands

## Important Notes

- Keep the terminal window open while the web server is running
- Stop the server with `Ctrl+C` in the terminal
- You can access from multiple browser tabs
- Each user has their own session

## Troubleshooting

### "Address already in use" error
Port 5000 is in use. Change the port in `web_app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # 5001 or another port
```

### Page won't open
- Make sure the server is running
- Check `http://localhost:5000` address
- Check firewall settings

### Command not sending
- Make sure you're logged in
- Check browser console (F12)
- Check server terminal for error messages

## Terminal vs Web Interface

### Terminal Version
```bash
python main.py
```
- Simple, fast
- Black screen
- Text-based

### Web Interface (RECOMMENDED)
```bash
python web_app.py
```
- Modern, visual
- Colorful, animated
- More impressive presentation
- Real-time updates

## Screenshot Tips

For presentation:
1. Go fullscreen (F11)
2. Adjust zoom level (Ctrl + or Ctrl -)
3. Send a few commands
4. Show blockchain
5. Run verification

---

**Good luck with your presentation! 🚀**

