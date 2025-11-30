# Website Screenshot Batch Capture

A Python script that automatically captures screenshots of multiple pages from a website using the ScreenshotMachine API.

## Features

- 📸 Batch capture screenshots of multiple URL paths
- 📱 Configurable viewport dimensions (mobile, tablet, desktop)
- 🔍 Adjustable zoom levels (25% - 400%)
- 💾 Automatic file saving with smart naming
- ✅ Progress tracking and error handling
- 📊 Summary report of successful/failed captures

## Prerequisites

- Python 3.6 or higher
- ScreenshotMachine API key ([Get one here](https://screenshotmachine.com/))

## Installation

1. **Clone or download this repository**

2. **Install required dependencies:**
   ```bash
   pip install requests
   ```
   
   Or if using Python 3:
   ```bash
   pip3 install requests
   ```

## Configuration

Open `screenshot_capture.py` and update the following variables:

```python
# Your ScreenshotMachine API key
KEY = "your_api_key_here"

# Base URL of your website (without trailing slash)
BASE_URL = "https://your-website.com"

# Array of paths to capture
PATHS = [
    "/",
    "/signup",
    "/login",
    "/dashboard",
    "/profile"
]

# Screenshot dimensions (WIDTHxHEIGHT)
DIMENSION = "425x796"  # Mobile by default

# Zoom level (25-400)
ZOOM = 250  # 250% zoom
```

### Dimension Examples

| Dimension | Device Type |
|-----------|-------------|
| `375x667` | iPhone SE |
| `390x844` | iPhone 12/13 |
| `425x796` | Mobile |
| `768x1024` | Tablet Portrait |
| `1024x768` | Tablet Landscape |
| `1440x900` | Desktop |
| `1920x1080` | Full HD Desktop |

### Zoom Level Guide

| Zoom | Description |
|------|-------------|
| 25-50 | Very zoomed out (see more content) |
| 75 | Slightly zoomed out |
| 100 | Normal size (default) |
| 125-150 | Slightly zoomed in |
| 200-300 | Very zoomed in (larger text/elements) |
| 350-400 | Maximum zoom |

## Usage

Run the script from your terminal:

```bash
python screenshot_capture.py
```

Or with Python 3:

```bash
python3 screenshot_capture.py
```

## Output

Screenshots are saved in an `images/` folder in the same directory as the script.

### Filename Convention

Filenames are generated from the URL paths:

| Path | Filename |
|------|----------|
| `/` | `home.png` |
| `/signup` | `signup.png` |
| `/login` | `login.png` |
| `/login/verify` | `login_verify.png` |
| `/dashboard/settings` | `dashboard_settings.png` |

## Example Output

```
Starting screenshot capture for https://your-website.com
Dimension: 425x796, Zoom: 250%
Output directory: /path/to/images

Capturing https://your-website.com/
✓ Saved to images/home.png

Capturing https://your-website.com/signup
✓ Saved to images/signup.png

Capturing https://your-website.com/login
✓ Saved to images/login.png

--------------------------------------------------
Complete! 3 successful, 0 failed
Screenshots saved to: /path/to/images
```

## Troubleshooting

### ModuleNotFoundError: No module named 'requests'

Install the requests module:
```bash
pip install requests
```

### Permission errors when installing

Try:
```bash
pip install --user requests
```

Or on Mac/Linux:
```bash
sudo pip install requests
```

### API key not working

- Verify your API key is correct
- Check if you have API credits remaining at [ScreenshotMachine](https://screenshotmachine.com/)
- Make sure there are no extra spaces in the KEY variable

### Timeout errors

Increase the timeout value in the script:
```python
response = requests.get(api_url, timeout=60)  # Increased to 60 seconds
```

## Advanced Usage

### Using a Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install requests

# Run the script
python screenshot_capture.py

# Deactivate when done
deactivate
```

### Customizing for Different Projects

You can create multiple configuration files:

```python
# config_mobile.py
DIMENSION = "425x796"
ZOOM = 100
PATHS = ["/", "/products", "/cart"]

# config_desktop.py
DIMENSION = "1920x1080"
ZOOM = 100
PATHS = ["/", "/about", "/contact"]
```

## License

MIT License - feel free to use and modify as needed.

## Support

For issues with:
- **This script**: Open an issue in this repository
- **ScreenshotMachine API**: Visit [ScreenshotMachine Support](https://screenshotmachine.com/support)

## Contributing

Contributions are welcome! Feel free to submit pull requests or open issues for bugs and feature requests.
