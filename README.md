# MLB Depth Chart Scraper

A Python script to scrape MLB depth charts from lineups.com and export them to an Excel file.

## Features

- Scrapes depth chart data for all MLB teams
- Exports to Excel with multiple sheets:
  - One combined sheet with all teams
  - Individual sheets for each team
- Supports multiple data fetching methods:
  - Direct HTTP requests
  - Selenium (for JavaScript-heavy sites)
  - Manual HTML file import

## Installation

### Required Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install requests beautifulsoup4 pandas openpyxl selenium lxml
```

### Optional: Chrome/Chromium for Selenium

If the website requires JavaScript rendering, you'll need Chrome/Chromium:

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install chromium-browser chromium-chromedriver
```

**macOS:**
```bash
brew install chromedriver
```

**Windows:**
Download Chrome and ChromeDriver from https://chromedriver.chromium.org/

## Usage

### Method 1: Interactive Helper (Recommended - Easiest!)

Run the interactive helper script that guides you through the entire process:

```bash
python3 run_scraper.py
```

This script will:
1. Open the MLB depth charts page in your default browser
2. Show you step-by-step instructions to save the HTML file
3. Automatically detect common save locations
4. Run the scraper and create your Excel file

This is the easiest method and works reliably every time!

### Method 2: Manual HTML File

If you prefer to do it manually:

1. Open https://www.lineups.com/mlb/depth-charts in your web browser
2. Right-click on the page and select "Save As" or "Save Page As"
3. Save the complete HTML file (e.g., `depth-charts.html`)
4. Run the script with the HTML file as an argument:

```bash
python3 mlb_depth_chart_scraper.py depth-charts.html
```

### Method 3: Fully Automatic (May not work due to bot protection)

Try fully automatic scraping:

```bash
python3 mlb_depth_chart_scraper.py
```

The script will automatically try multiple methods:
1. HTTP requests with browser headers
2. Cloudscraper (Cloudflare bypass)
3. Selenium (JavaScript rendering)

Note: The website currently blocks most automated access with 403 errors, so Methods 1 or 2 are more reliable.

## Output

The script creates an Excel file with the following structure:

### All Depth Charts Sheet
| Team | Position | Player | Depth | Role |
|------|----------|--------|-------|------|
| New York Yankees | SP | Gerrit Cole | 1 | Starter |
| New York Yankees | SP | Carlos Rodon | 2 | Backup 1 |
| ... | ... | ... | ... | ... |

### Individual Team Sheets
- One sheet per team
- Contains only that team's depth chart
- Same column structure as the combined sheet

## Troubleshooting

### 403 Forbidden Error

The website is blocking automated access. Solutions:

1. **Use Manual Method:** Save the HTML file manually (see Method 2 above)
2. **Install Selenium:** Make sure Chrome/Chromium and ChromeDriver are installed
3. **Try Later:** The website may have temporary rate limiting

### No Data Extracted

If the script runs but extracts no data:

1. The website structure may have changed
2. Check the `debug_page.html` file that gets created
3. You may need to update the parsing logic in the script

### Chrome/ChromeDriver Issues

If Selenium fails:

```bash
# Check Chrome version
google-chrome --version  # or chromium --version

# Check ChromeDriver version
chromedriver --version

# They should match major versions
```

## Customization

### Change Output Filename

Edit the `save_to_excel()` function call in `main()`:

```python
save_to_excel(data, filename='my_custom_name.xlsx')
```

### Modify Parsing Logic

If the website structure changes, update the `parse_depth_charts()` function with new CSS selectors or HTML structure.

## Data Structure

The scraped data includes:

- **Team:** MLB team name
- **Position:** Player position (SP, C, 1B, 2B, SS, 3B, OF, DH, etc.)
- **Player:** Player full name
- **Depth:** Numeric depth (1 = starter, 2 = first backup, etc.)
- **Role:** Descriptive role (Starter, Backup 1, Backup 2, etc.)

## Notes

- The script respects the website's structure and attempts multiple parsing methods
- Data accuracy depends on the source website
- Depth charts are typically updated by the website during the season
- Off-season data may be limited or outdated

## License

This script is for educational and personal use only. Respect the website's terms of service and robots.txt when scraping data.

## Support

If you encounter issues:

1. Check that all dependencies are installed
2. Verify the website is accessible in your browser
3. Try the manual HTML file method
4. Check if the website structure has changed

## Version

Version: 1.0.0
Last Updated: 2024
