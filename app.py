from flask import Flask, request, send_file, render_template_string
import pandas as pd
from datetime import datetime
import os

app = Flask(__name__)

LOG_FILE = "phish_log.xlsx"

# إنشاء الملف لو لم يكن موجود
if not os.path.exists(LOG_FILE):
    df = pd.DataFrame(columns=["Timestamp", "Email"])
    df.to_excel(LOG_FILE, index=False)

HTML = '''
<!DOCTYPE html>
<html lang="ar">
<head>
<meta charset="UTF-8">
<title>سجل معنا وفوز!</title>
</head>
<body>
<h1>سجل معنا وفوز بالقهوة والدونات!</h1>
{% if email %}
    <p>شكراً لتسجيلك: {{ email }}</p>
{% else %}
    <form method="post">
        Email: <input type="email" name="email" required><br>
        <input type="submit" value="سجل الآن">
    </form>
{% endif %}
</body>
</html>
'''

@app.route("/", methods=["GET", "POST"])
def home():
    email = None
    if request.method == "POST":
        email = request.form.get("email")
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        df = pd.read_excel(LOG_FILE)
        df = pd.concat([df, pd.DataFrame([[timestamp, email]], columns=df.columns)], ignore_index=True)
        df.to_excel(LOG_FILE, index=False)
    return render_template_string(HTML, email=email)

@app.route("/download-log")
def download_log():
    if os.path.exists(LOG_FILE):
        return send_file(LOG_FILE, as_attachment=True)
    else:
        return "File not found!", 404

if __name__ == "__main__":
    app.run(debug=True)
