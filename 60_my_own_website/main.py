from flask import Flask,render_template
import requests

app = Flask(__name__)



@app.route("/")
def show_homepage():
    npoint_api = requests.get("https://api.npoint.io/674f5423f73deab1e9a7").json()
    return render_template("index.html",api=npoint_api)
    

@app.route("/contact")
def show_contact():
    return render_template("contact.html")

@app.route("/about")
def show_about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug = True)
    json = requests.get("https://www.npoint.io/docs/040bebb704b98a8c4030").json()
    print(json)