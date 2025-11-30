import os
import requests
from urllib.parse import urlencode
from pathlib import Path

# Configuration
KEY = "your_api_key_here"  # Your ScreenshotMachine API key
BASE_URL = "your_base_url_here"  # Base URL without trailing slash

# Array of paths to capture
# Examples: ["/", "/signup", "/login", "/dashboard", "/profile", "/settings"]
# Will be combined with BASE_URL to create full URLs like: BASE_URL/signup, BASE_URL/login
PATHS = [ <your_paths_here>]

# Screenshot dimension in format "WIDTHxHEIGHT"
# Common examples:
#   "375x667"   - iPhone SE
#   "390x844"   - iPhone 12/13
#   "425x796"   - Mobile
#   "768x1024"  - Tablet Portrait
#   "1024x768"  - Tablet Landscape
#   "1440x900"  - Desktop
#   "1920x1080" - Full HD Desktop
DIMENSION = "425x796"

# Zoom level as percentage (25-400)
# Examples:
#   25  - Very zoomed out (see more of page)
#   50  - Zoomed out
#   75  - Slightly zoomed out
#   100 - Normal size (default, recommended)
#   125 - Slightly zoomed in
#   150 - Zoomed in
#   200 - Very zoomed in (larger text/elements)
ZOOM = 250

# Create images directory if it doesn't exist
IMAGES_DIR = Path("images")
IMAGES_DIR.mkdir(exist_ok=True)

def capture_screenshot(path):
    """
    Capture a screenshot for a given path.
    
    Args:
        path (str): The URL path to capture
        
    Returns:
        bool: True if successful, False otherwise
    """
    # Construct full URL
    full_url = f"{BASE_URL}{path}"
    
    # Build API request parameters
    params = {
        "key": KEY,
        "url": full_url,
        "dimension": DIMENSION,
        "format": "png",
        "zoom": ZOOM
    }
    
    # Construct API URL
    api_url = f"https://api.screenshotmachine.com?{urlencode(params)}"
    
    print(f"Capturing {full_url}...")
    
    try:
        # Make request to screenshot API
        response = requests.get(api_url, timeout=30)
        response.raise_for_status()
        
        # Create a safe filename from the path
        # Replace "/" with "_" and remove leading/trailing underscores
        filename = path.replace("/", "_").strip("_") or "home"
        output_path = IMAGES_DIR / f"{filename}.png"
        
        with open(output_path, "wb") as f:
            f.write(response.content)
        
        print(f"✓ Saved to {output_path}")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Failed to capture {full_url}: {e}")
        return False

def main():
    """Main function to capture all screenshots."""
    print(f"Starting screenshot capture for {BASE_URL}")
    print(f"Dimension: {DIMENSION}, Zoom: {ZOOM}%")
    print(f"Output directory: {IMAGES_DIR.absolute()}\n")
    
    successful = 0
    failed = 0
    
    for path in PATHS:
        if capture_screenshot(path):
            successful += 1
        else:
            failed += 1
        print()  # Blank line between captures
    
    # Summary
    print("-" * 50)
    print(f"Complete! {successful} successful, {failed} failed")
    print(f"Screenshots saved to: {IMAGES_DIR.absolute()}")

if __name__ == "__main__":
    main()
