from flask import Flask, render_template, request
import re

app = Flask(__name__)

# Regex tìm số điện thoại VN (10-11 số, bắt đầu 0)
PHONE_REGEX = re.compile(r"(0[35789]\d{8,9})")

@app.route("/", methods=["GET", "POST"])
def index():
    extracted_numbers = []
    input_text = ""

    if request.method == "POST":
        input_text = request.form.get("content", "")
        extracted_numbers = PHONE_REGEX.findall(input_text)

    return render_template("index.html", numbers=extracted_numbers, text=input_text)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
