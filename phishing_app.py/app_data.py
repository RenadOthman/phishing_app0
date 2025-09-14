from flask import Flask, request, send_file
import pandas as pd
from datetime import datetime
import os

# إنشاء التطبيق
app = Flask(__name__)

# اسم ملف حفظ البيانات
LOG_FILE = "phish_log.xlsx"

# إنشاء الملف لو لم يكن موجود
if not os.path.exists(LOG_FILE):
    df = pd.DataFrame(columns=["Timestamp", "Name", "Email"])
    df.to_excel(LOG_FILE, index=False)

# الصفحة الرئيسية لإدخال البيانات
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # إضافة البيانات إلى الملف
        df = pd.read_excel(LOG_FILE)
        df = pd.concat([df, pd.DataFrame([[timestamp, name, email]], columns=df.columns)], ignore_index=True)
        df.to_excel(LOG_FILE, index=False)
        
        return "Data shd ubmitted successfully!"
    
    return '''
        <h2>Enter your data</h2>
        <form method="post">
            Name: <input name="name"><br>
            Email: <input name="email"><br>
            <input type="submit" value="Submit">
        </form>
    '''

# رابط تنزيل البيانات
@app.route("/download-log")
def download_log():
    if os.path.exists(LOG_FILE):
        return send_file(LOG_FILE, as_attachment=True)
    else:
        return "File not found!", 404

# تشغيل التطبيق
if __name__ == "__main__":
    app.run(debug=True)
