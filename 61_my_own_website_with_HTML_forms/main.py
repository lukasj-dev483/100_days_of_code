from flask import Flask,render_template,request
import requests
import smtplib
import os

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

@app.route("/get_email",methods=["POST"])
def send_email():
    sender = request.form["email"]
    receiver = os.environ.get("receiver")
    name = request.form["name"]
    message = request.form["message"]
    password = os.environ.get("password")
    with smtplib.SMTP('smtp.gmail.com',587) as connection:
        connection.starttls()
        connection.login(user = sender,password = password)
        connection.sendmail(from_addr=sender,to_addrs=receiver,msg = f'Subject: Message from {name} \n\n{message}')
    return render_template("file.html")

if __name__ == "__main__":
    app.run(debug = True)
    json = requests.get("https://www.npoint.io/docs/040bebb704b98a8c4030").json()
    print(json)