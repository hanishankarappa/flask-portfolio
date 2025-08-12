from flask import Flask, render_template, request

app = Flask("hani")

@app.route("/")
def home():
    return render_template("index.html", name="hani", role="Python Developer")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]
        print(f"Message from {name} ({email}): {message}")
        return render_template("thankyou.html", name=name)
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)
