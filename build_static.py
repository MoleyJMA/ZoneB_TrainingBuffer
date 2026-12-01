"""
Builds the static website for GitHub Pages into the docs/ folder.

GitHub Pages cannot run Flask, so this script does what Flask would do once:
it renders templates/index_instructor_page_bffr.html with the settings from
config_instructor_page_bffr.py and writes plain files that any static host can serve.

Run it again whenever you edit the config, template, CSS or JS:

    python build_static.py

Then commit and push the docs/ folder.
"""
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

from config_instructor_page_bffr import SIM_CONFIG

ROOT = Path(__file__).parent
OUT = ROOT / "docs"


def url_for(endpoint, filename=""):
    # Relative URLs so the site works under https://<user>.github.io/<repo>/
    assert endpoint == "static", endpoint
    return f"static/{filename}"


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()

    env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=True)
    env.globals["url_for"] = url_for
    html = env.get_template("index_instructor_page_bffr.html").render(config=SIM_CONFIG)
    (OUT / "index.html").write_text(html, encoding="utf-8")

    shutil.copytree(ROOT / "static", OUT / "static", ignore=shutil.ignore_patterns("sw.js"))
    # The service worker sits at the site root so it controls the whole app.
    shutil.copy(ROOT / "static" / "sw.js", OUT / "sw.js")
    (OUT / ".nojekyll").write_text("")  # tell GitHub Pages not to post-process
    print(f"Built static site in {OUT}")


if __name__ == "__main__":
    main()
