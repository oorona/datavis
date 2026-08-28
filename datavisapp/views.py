from flask import Flask, render_template, request, send_from_directory, url_for

from . import app


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about/")
def about():
    return render_template("about.html")
