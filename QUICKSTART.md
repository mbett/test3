# Quick Start Guide

## Get MLB Depth Charts in Excel - 3 Easy Steps!

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the Interactive Helper

```bash
python3 run_scraper.py
```

### Step 3: Follow the Instructions

The script will:
- ✓ Open your browser to the MLB depth charts page
- ✓ Show you exactly how to save the HTML file
- ✓ Automatically process it into Excel

**That's it!** You'll have an Excel file with all MLB depth charts organized by team.

---

## What You Get

An Excel file (`mlb_depth_charts_YYYYMMDD_HHMMSS.xlsx`) with:

- **All Depth Charts** sheet - Combined data for all teams
- **Individual team sheets** - One sheet per MLB team

Each sheet contains:
- Team name
- Position (SP, C, 1B, 2B, SS, 3B, OF, DH, etc.)
- Player names
- Depth ranking (1 = starter, 2 = backup, etc.)

---

## Troubleshooting

**Q: The browser didn't open automatically**
- Manually visit: https://www.lineups.com/mlb/depth-charts
- Continue with the save instructions

**Q: I can't find the saved HTML file**
- Check your Downloads folder
- Common filename: `depth-charts.html` or `MLB Depth Charts - Lineups.com.html`

**Q: The script says "file not found"**
- Copy the full path to your HTML file
- Paste it when the script asks for the file location

**Q: Can I run this automatically without saving HTML?**
- Try: `python3 mlb_depth_chart_scraper.py`
- Note: Website often blocks automated access, so manual method is more reliable

---

## Files in This Project

- `run_scraper.py` - Interactive helper (recommended!)
- `mlb_depth_chart_scraper.py` - Main scraper script
- `requirements.txt` - Python dependencies
- `README.md` - Full documentation
- `QUICKSTART.md` - This file

---

Need help? Check the full README.md for detailed documentation.
