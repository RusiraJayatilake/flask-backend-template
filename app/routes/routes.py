from flask import Blueprint, render_template

api = Blueprint("api", __name__)


@api.route("/accounts", methods=["GET"])
def account_routes():
    return render_template("index.html")


@api.route("/transactions", methods=["GET"])
def transaction_routes():
    return render_template("index-2.html")
