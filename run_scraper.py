#!/usr/bin/env python3
"""
MLB Depth Chart Scraper - Interactive Helper
Opens browser and guides user through the process
"""

import webbrowser
import os
import time
import subprocess
import sys

def main():
    print("=" * 70)
    print("MLB DEPTH CHART SCRAPER - Interactive Helper")
    print("=" * 70)
    print()

    url = "https://www.lineups.com/mlb/depth-charts"

    print("This script will help you scrape MLB depth charts to Excel.")
    print()
    print("Since the website blocks automated access, we need to:")
    print("1. Open the page in your browser")
    print("2. Save the HTML file manually")
    print("3. Process it into Excel")
    print()

    input("Press ENTER to open the MLB depth charts page in your browser...")

    # Open the URL in default browser
    print()
    print("Opening browser...")
    try:
        webbrowser.open(url)
        print(f"✓ Opened: {url}")
    except Exception as e:
        print(f"✗ Could not open browser: {e}")
        print(f"Please manually open: {url}")

    print()
    print("=" * 70)
    print("INSTRUCTIONS:")
    print("=" * 70)
    print()
    print("1. Wait for the page to fully load in your browser")
    print("2. Right-click anywhere on the page")
    print("3. Select 'Save As...' or 'Save Page As...'")
    print("4. Choose location and filename (default is fine)")
    print("5. Make sure to select 'Webpage, Complete' or 'HTML Only'")
    print("6. Click 'Save'")
    print()
    print("Common save locations:")
    print("  - Windows: Downloads folder (C:\\Users\\YourName\\Downloads)")
    print("  - Mac: Downloads folder (/Users/YourName/Downloads)")
    print("  - Linux: ~/Downloads")
    print()
    print("=" * 70)
    print()

    # Wait for user to save the file
    input("After saving the HTML file, press ENTER to continue...")

    print()
    print("Now, please provide the path to the HTML file you saved.")
    print()

    # Suggest common filenames/locations
    possible_files = [
        "depth-charts.html",
        os.path.expanduser("~/Downloads/depth-charts.html"),
        os.path.expanduser("~/Downloads/MLB Depth Charts - Lineups.com.html"),
        "MLB Depth Charts - Lineups.com.html",
    ]

    found_file = None
    for filepath in possible_files:
        if os.path.isfile(filepath):
            found_file = filepath
            print(f"✓ Found: {filepath}")
            use_it = input(f"Use this file? (y/n) [y]: ").strip().lower()
            if use_it in ['', 'y', 'yes']:
                break
            else:
                found_file = None

    if not found_file:
        while True:
            filepath = input("Enter the full path to the HTML file: ").strip()

            # Remove quotes if user pasted a path with quotes
            filepath = filepath.strip('"').strip("'")

            # Expand user home directory
            filepath = os.path.expanduser(filepath)

            if os.path.isfile(filepath):
                found_file = filepath
                break
            else:
                print(f"✗ File not found: {filepath}")
                print("Please check the path and try again.")
                retry = input("Try again? (y/n) [y]: ").strip().lower()
                if retry in ['n', 'no']:
                    print("Exiting...")
                    return

    print()
    print("=" * 70)
    print("PROCESSING HTML FILE")
    print("=" * 70)
    print()

    # Run the scraper
    scraper_script = os.path.join(os.path.dirname(__file__), 'mlb_depth_chart_scraper.py')

    if not os.path.isfile(scraper_script):
        scraper_script = 'mlb_depth_chart_scraper.py'

    print(f"Running: python3 {scraper_script} {found_file}")
    print()

    try:
        result = subprocess.run(
            [sys.executable, scraper_script, found_file],
            check=False
        )

        if result.returncode == 0:
            print()
            print("=" * 70)
            print("✓ SUCCESS!")
            print("=" * 70)
            print()
            print("Your Excel file has been created.")
            print("Look for a file named: mlb_depth_charts_YYYYMMDD_HHMMSS.xlsx")
            print()
        else:
            print()
            print("⚠ The scraper encountered an issue.")
            print("Check the output above for details.")

    except Exception as e:
        print(f"✗ Error running scraper: {e}")
        print()
        print("You can try running the scraper manually:")
        print(f"python3 mlb_depth_chart_scraper.py \"{found_file}\"")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nCancelled by user.")
    except Exception as e:
        print(f"\n\n✗ Unexpected error: {e}")
