# -*- coding: utf-8 -*-
"""
Bundle web/index.html, styles.css, data/kit_data.js, spotlights.js, and app.js
into a single self-contained downloadable HTML file:
  iGEM_Distribution_Kit_Interactive_Atlas.html
"""
import os

ROOT = os.path.dirname(os.path.dirname(__file__))
WEB = os.path.join(ROOT, "web")
OUT_HTML = os.path.join(ROOT, "GEMS_Gene_Bank.html")

def read_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()

def main():
    html = read_text(os.path.join(WEB, "index.html"))
    css = read_text(os.path.join(WEB, "styles.css"))
    data_js = read_text(os.path.join(WEB, "data", "kit_data.js"))
    spot_js = read_text(os.path.join(WEB, "spotlights.js"))
    app_js = read_text(os.path.join(WEB, "app.js"))

    # Inline CSS and JS safely (escape </script> if any)
    data_js = data_js.replace("</script>", "<\\/script>")
    spot_js = spot_js.replace("</script>", "<\\/script>")
    app_js = app_js.replace("</script>", "<\\/script>")

    html = html.replace('<link rel="stylesheet" href="styles.css" />', f"<style>\n{css}\n</style>")
    html = html.replace('<script src="data/kit_data.js"></script>', f"<script>\n{data_js}\n</script>")
    html = html.replace('<script src="spotlights.js"></script>', f"<script>\n{spot_js}\n</script>")
    html = html.replace('<script src="app.js"></script>', f"<script>\n{app_js}\n</script>")

    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Bundled standalone HTML: {OUT_HTML} ({os.path.getsize(OUT_HTML)/1024:.1f} KB)")

if __name__ == "__main__":
    main()
