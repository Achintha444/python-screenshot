import os
import requests
from urllib.parse import urlencode
from pathlib import Path

# Configuration
KEY = "f10c30"  # Your ScreenshotMachine API key
BASE_URL = "https://9000-firebase-studio-1764098159606.cluster-oe5pskshnfducslpwllk6difqk.cloudworkstations.dev"  # Base URL without trailing slash

# Array of paths to capture
# Examples: ["/", "/signup", "/login", "/dashboard", "/profile", "/settings"]
# Will be combined with BASE_URL to create full URLs like: BASE_URL/signup, BASE_URL/login
PATHS = [
  "/",
  "/login",
  "/login/otp",
  "/signup",
  "/signup/otp",
  "/dashboard",
  "/shifts",
  "/shifts/scan",
  "/earnings",
  "/checklist",
  "/checklist/account",
  "/checklist/bank-account",
  "/checklist/roles",
  "/checklist/verification/certification",
  "/checklist/verification/equipment",
  "/checklist/verification/uniform",
  "/checklist/verification/wages-forms",
  "/checklist/work/area",
  "/checklist/work/schedule",
  "/profile",
  "/profile/account",
  "/profile/account/address",
  "/profile/account/email",
  "/profile/account/emergency-contact",
  "/profile/account/emergency-contact/edit/[id]",
  "/profile/account/full-name",
  "/profile/account/inclusive",
  "/profile/account/mobility",
  "/profile/account/phone-number",
  "/profile/bank-account",
  "/profile/bank-account/account-details",
  "/profile/bank-account/billing-address",
  "/profile/benefits",
  "/profile/benefits/[benefitType]",
  "/profile/benefits/new-request",
  "/profile/help",
  "/profile/help/contact",
  "/profile/help/faq",
  "/profile/help/terms",
  "/profile/roles",
  "/profile/roles/edit/[id]",
  "/profile/verification",
  "/profile/verification/certification",
  "/profile/verification/certification/upload/[id]",
  "/profile/verification/equipment",
  "/profile/verification/equipment/[role]",
  "/profile/verification/equipment/upload/[id]",
  "/profile/verification/live-photo",
  "/profile/verification/uniform",
  "/profile/verification/uniform/[role]",
  "/profile/verification/uniform/upload/[id]",
  "/profile/verification/wages-forms",
  "/profile/verification/wages-forms/edd",
  "/profile/verification/wages-forms/i9",
  "/profile/verification/wages-forms/offer-letter",
  "/profile/verification/wages-forms/w4",
  "/profile/work",
  "/profile/work/area",
  "/profile/work/schedule"
]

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
