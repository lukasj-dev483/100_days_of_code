from flask import Flask, render_template
from post import Post
import requests

app = Flask(__name__)

blogs = requests.get("https://api.npoint.io/c790b4d5cab58020d391").json()
object_list = []
@app.route('/')
def home():
    for blog in blogs:
        id = blog["id"]
        title = blog["title"]
        subtitle = blog["subtitle"]
        body = blog["body"]
        post = Post(id,title,subtitle,body)
        if len(object_list) != 3:
            object_list.append(post)
    return render_template("index.html",posts = object_list)


@app.route("/post/<int:num>")
def redirect_to_post(num):
    requested_post = None
    for post in object_list:
        if post.id == num:
            requested_post = post
    return render_template("post.html",post=requested_post)




if __name__ == "__main__":
    app.run(debug=True)
