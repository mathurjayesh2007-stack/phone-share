import os
from flask import (Flask, request, redirect, url_for, flash,
                   send_from_directory, render_template_string)
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = os.path.expanduser("~/phone_uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024 * 1024  # 2 GB limit per request
app.secret_key = os.urandom(24)  # needed for flash messages

PAGE = """
<!doctype html>
<html>
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Phone Upload</title>
  <style>
    body { font-family: sans-serif; max-width: 600px; margin: 2em auto; padding: 0 1em; }
    button { padding: 0.8em 1.5em; font-size: 1em; margin-top: 1em; }
    li { margin: 0.6em 0; }
  </style>
</head>
<body>
  <h1>Upload files</h1>
  {% with messages = get_flashed_messages() %}
    {% for m in messages %}<p><strong>{{ m }}</strong></p>{% endfor %}
  {% endwith %}
  <form method="post" action="/upload" enctype="multipart/form-data">
    <input type="file" name="file" multiple required>
    <br>
    <button type="submit">Upload</button>
  </form>

  <h2>Files on laptop</h2>
  <ul>
  {% for f in files %}
    <li><a href="{{ url_for('download', name=f) }}">{{ f }}</a></li>
  {% else %}
    <li>No files yet.</li>
  {% endfor %}
  </ul>
</body>
</html>
"""

@app.route("/")
def index():
    files = sorted(os.listdir(UPLOAD_FOLDER))
    return render_template_string(PAGE, files=files)

@app.route("/upload", methods=["POST"])
def upload():
    saved = 0
    for file in request.files.getlist("file"):
        if file.filename == "":
            continue
        name = secure_filename(file.filename)
        if not name:
            continue
        file.save(os.path.join(UPLOAD_FOLDER, name))
        saved += 1
    flash(f"Uploaded {saved} file(s).")
    return redirect(url_for("index"))

@app.route("/download/<path:name>")
def download(name):
    return send_from_directory(UPLOAD_FOLDER, name, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
