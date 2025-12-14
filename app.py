import os
from werkzeug.security import check_password_hash
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "abc123"

MAT_KHAU_DUNG = "123456"


@app.route("/", methods=["GET", "POST"])
def name():
    if request.method == "POST":
        session["ten"] = request.form["ten"]
        return redirect(url_for("password"))
    return render_template("name.html")


@app.route("/password", methods=["GET", "POST"])
def password():
    if request.method == "POST":
        if request.form["password"] == MAT_KHAU_DUNG:
            return redirect(url_for("hello"))
        else:
            return render_template("password.html", error="Sai mật khẩu!")
    return render_template("password.html")


@app.route("/hello")
def hello():
    ten = session.get("ten")
    if not ten:
        return redirect(url_for("name"))
    return render_template("hello.html", ten=ten)



if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
