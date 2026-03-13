from flask import Flask, render_template
from urllib.parse import urlparse
from links_parser import get_links

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/links")
def links():
    sections = get_links()

    total_links = 0
    for section in sections:
        # Add domain info to each link for display
        for link in section["links"]:
            parsed = urlparse(link["url"])
            link["domain"] = parsed.netloc or "—"
        total_links += len(section["links"])

    return render_template(
        "links.html",
        sections=sections,
        total_links=total_links,
        total_categories=len(sections),
    )


if __name__ == "__main__":
    app.run(debug=True)
