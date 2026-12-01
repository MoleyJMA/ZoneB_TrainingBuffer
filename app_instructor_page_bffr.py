from flask import Flask, render_template, send_from_directory, make_response

from config_instructor_page_bffr import SIM_CONFIG

app = Flask(__name__)


@app.route("/")
def index():
    # SIM_CONFIG is handed to the browser as JSON (see templates/index.html).
    return render_template("index_instructor_page_bffr.html", config=SIM_CONFIG)


@app.route("/sw.js")
def service_worker():
    # Served from the site root so it can control the whole app (scope "/").
    resp = make_response(send_from_directory(app.static_folder, "sw.js"))
    resp.headers["Content-Type"] = "application/javascript"
    resp.headers["Service-Worker-Allowed"] = "/"
    resp.headers["Cache-Control"] = "no-cache"
    return resp


if __name__ == "__main__":
    app.run(debug=True)
