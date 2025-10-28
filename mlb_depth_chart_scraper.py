#!/usr/bin/env python3
"""
MLB Depth Chart Scraper
Scrapes depth chart data from lineups.com and exports to Excel
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import time

def fetch_with_cloudscraper(url):
    """
    Try fetching with cloudscraper to bypass Cloudflare

    Args:
        url: URL to fetch

    Returns:
        BeautifulSoup object or None
    """
    try:
        import cloudscraper

        print(f"Trying cloudscraper (Cloudflare bypass)...")
        scraper = cloudscraper.create_scraper(
            browser={
                'browser': 'chrome',
                'platform': 'windows',
                'desktop': True
            }
        )

        response = scraper.get(url, timeout=30)

        if response.status_code == 200:
            print(f"Successfully fetched page with cloudscraper")
            # Save a copy
            with open('depth-charts.html', 'w', encoding='utf-8') as f:
                f.write(response.text)
            print(f"Saved backup to depth-charts.html")
            return BeautifulSoup(response.content, 'html.parser')
        else:
            print(f"Cloudscraper failed: HTTP {response.status_code}")
            return None

    except ImportError:
        print("Cloudscraper not installed (pip install cloudscraper)")
        return None
    except Exception as e:
        print(f"Cloudscraper error: {e}")
        return None

def fetch_depth_charts(use_selenium=False):
    """
    Fetch MLB depth charts from lineups.com

    Args:
        use_selenium: If True, uses Selenium for scraping (handles JavaScript)

    Returns:
        BeautifulSoup object or None if failed
    """
    url = "https://www.lineups.com/mlb/depth-charts"

    if not use_selenium:
        # Try with requests first
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Cache-Control': 'max-age=0',
        }

        try:
            print(f"Fetching data from {url}...")
            response = requests.get(url, headers=headers, timeout=30)
            response.raise_for_status()
            print(f"Successfully fetched page (status: {response.status_code})")
            return BeautifulSoup(response.content, 'html.parser')
        except requests.exceptions.RequestException as e:
            print(f"Failed to fetch with requests: {e}")
            print("Try running with use_selenium=True parameter")
            return None
    else:
        # Use Selenium for JavaScript-heavy sites
        try:
            from selenium import webdriver
            from selenium.webdriver.chrome.options import Options
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC

            chrome_options = Options()
            chrome_options.add_argument('--headless')
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
            chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

            print("Starting Selenium WebDriver...")
            driver = webdriver.Chrome(options=chrome_options)
            driver.get(url)

            # Wait for content to load
            print("Waiting for page to load...")
            time.sleep(5)

            page_source = driver.page_source
            driver.quit()

            print("Successfully fetched page with Selenium")
            return BeautifulSoup(page_source, 'html.parser')
        except ImportError:
            print("Selenium not installed. Install with: pip install selenium")
            return None
        except Exception as e:
            print(f"Selenium error: {e}")
            return None


def parse_depth_charts(soup):
    """
    Parse depth chart data from the BeautifulSoup object

    Args:
        soup: BeautifulSoup object containing the page HTML

    Returns:
        List of dictionaries containing depth chart data
    """
    depth_chart_data = []

    # Find all team sections
    # Note: The exact selectors will depend on the website structure
    # This is a general approach that may need adjustment

    teams = soup.find_all('div', class_=lambda x: x and 'team' in x.lower())

    if not teams:
        # Try alternative selectors
        teams = soup.find_all('section', class_=lambda x: x and 'team' in x.lower())

    if not teams:
        # Try finding by common patterns
        teams = soup.find_all(['div', 'section'], attrs={'data-team': True})

    print(f"Found {len(teams)} team sections")

    for team_section in teams:
        # Extract team name
        team_name_elem = team_section.find(['h2', 'h3', 'h4', 'span'], class_=lambda x: x and ('team' in str(x).lower() or 'name' in str(x).lower()))
        team_name = team_name_elem.text.strip() if team_name_elem else "Unknown Team"

        # Find all positions
        positions = team_section.find_all(['div', 'li'], class_=lambda x: x and 'position' in str(x).lower())

        for position_elem in positions:
            # Extract position name
            position_name_elem = position_elem.find(['span', 'div', 'h5'], class_=lambda x: x and 'position' in str(x).lower())
            position_name = position_name_elem.text.strip() if position_name_elem else "Unknown Position"

            # Extract players at this position
            players = position_elem.find_all(['a', 'span', 'div'], class_=lambda x: x and 'player' in str(x).lower())

            for idx, player_elem in enumerate(players):
                player_name = player_elem.text.strip()
                depth = idx + 1  # 1 = starter, 2 = backup, etc.

                depth_chart_data.append({
                    'Team': team_name,
                    'Position': position_name,
                    'Player': player_name,
                    'Depth': depth,
                    'Role': 'Starter' if depth == 1 else f'Backup {depth - 1}'
                })

    # If the above parsing didn't work, try a more generic approach
    if not depth_chart_data:
        print("Trying alternative parsing method...")
        # Look for all links that might be player names
        all_links = soup.find_all('a', href=lambda x: x and '/player/' in str(x).lower())

        if all_links:
            print(f"Found {len(all_links)} player links, attempting to extract data...")
            # This is a fallback - structure data as best we can
            for link in all_links:
                player_name = link.text.strip()
                if player_name:
                    # Try to find parent containers for context
                    parent = link.find_parent(['div', 'li', 'tr'])

                    depth_chart_data.append({
                        'Team': 'TBD',
                        'Position': 'TBD',
                        'Player': player_name,
                        'Depth': 1,
                        'Role': 'TBD'
                    })

    return depth_chart_data


def save_to_excel(data, filename=None):
    """
    Save depth chart data to Excel file

    Args:
        data: List of dictionaries containing depth chart data
        filename: Output filename (default: mlb_depth_charts_YYYYMMDD.xlsx)
    """
    if not data:
        print("No data to save!")
        return

    if filename is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'mlb_depth_charts_{timestamp}.xlsx'

    # Convert to DataFrame
    df = pd.DataFrame(data)

    # Sort by Team, Position, and Depth
    df = df.sort_values(['Team', 'Position', 'Depth'])

    # Create Excel writer
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        # Write main sheet with all data
        df.to_excel(writer, sheet_name='All Depth Charts', index=False)

        # Create a sheet for each team
        teams = df['Team'].unique()
        for team in teams:
            team_df = df[df['Team'] == team]
            # Clean team name for sheet name (Excel has restrictions)
            sheet_name = team[:31].replace('/', '-').replace('\\', '-').replace('*', '').replace('?', '').replace('[', '').replace(']', '')
            team_df.to_excel(writer, sheet_name=sheet_name, index=False)

    print(f"✓ Data saved to {filename}")
    print(f"  Total entries: {len(df)}")
    print(f"  Teams: {len(teams)}")
    print(f"  Sheets created: {len(teams) + 1} (1 combined + {len(teams)} team sheets)")


def load_from_html_file(filepath):
    """
    Load depth chart data from a saved HTML file

    Args:
        filepath: Path to HTML file

    Returns:
        BeautifulSoup object or None
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            html_content = f.read()
        print(f"Loaded HTML from {filepath}")
        return BeautifulSoup(html_content, 'html.parser')
    except Exception as e:
        print(f"Error loading HTML file: {e}")
        return None


def main(html_file=None):
    """
    Main function to run the scraper

    Args:
        html_file: Optional path to a saved HTML file to parse instead of fetching
    """
    print("=" * 60)
    print("MLB Depth Chart Scraper")
    print("=" * 60)
    print()

    url = "https://www.lineups.com/mlb/depth-charts"

    if html_file:
        # Load from saved HTML file
        soup = load_from_html_file(html_file)
    else:
        # First try with requests
        soup = fetch_depth_charts(use_selenium=False)

        # If requests failed, try cloudscraper
        if soup is None:
            print("\nRetrying with cloudscraper...")
            soup = fetch_with_cloudscraper(url)

        # If cloudscraper failed, try Selenium
        if soup is None:
            print("\nRetrying with Selenium...")
            soup = fetch_depth_charts(use_selenium=True)

    if soup is None:
        print("\n❌ Failed to fetch depth charts")
        print("\n" + "=" * 60)
        print("MANUAL WORKAROUND:")
        print("=" * 60)
        print("1. Open https://www.lineups.com/mlb/depth-charts in your browser")
        print("2. Right-click on the page and select 'Save As' or 'Save Page As'")
        print("3. Save the complete HTML file (e.g., 'depth-charts.html')")
        print("4. Run this script with the HTML file:")
        print("   python3 mlb_depth_chart_scraper.py depth-charts.html")
        print("\nAlternatively, install Chrome/Chromium for Selenium support")
        print("=" * 60)
        return

    print("\nParsing depth chart data...")
    data = parse_depth_charts(soup)

    if not data:
        print("\n⚠ No data extracted. The website structure may have changed.")
        print("Saving HTML for debugging...")
        with open('debug_page.html', 'w', encoding='utf-8') as f:
            f.write(str(soup))
        print("Page saved to debug_page.html for manual inspection")
        return

    print(f"\nExtracted {len(data)} depth chart entries")

    # Save to Excel
    print("\nSaving to Excel...")
    save_to_excel(data)

    print("\n✓ Done!")


if __name__ == "__main__":
    import sys

    # Check if HTML file provided as argument
    html_file_arg = sys.argv[1] if len(sys.argv) > 1 else None
    main(html_file=html_file_arg)
