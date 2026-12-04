# AIMCOOP ERP clickable prototype

Open `index.html` for the screen map, or `in-00-login.html` to click through from the login.

- 43 screens (IN-00 to BI-06), one HTML file each, sharing `styles.css`, `app.js` and `assets/aimcoop-logo.png`.
- Every page is responsive: 1440 px desktop, phone layout below 768 px (390 px recommended).
- Import to Figma with an HTML-to-Figma plugin (for example html.to.design): import each page once at 1440 width and once at 390 width. Page titles start with the screen code, so frames come in named.
- All values come from AIMCOOP-ERP-Shared-Dataset.xlsx. Dashboards use Org Totals and Monthly Trend; tables use the sample records.
- `_generator/` holds the Python that writes the pages. Edit `data.py` or a `screens_*.py` file and run `python3 _generator/build.py <output folder>` to rebuild.
