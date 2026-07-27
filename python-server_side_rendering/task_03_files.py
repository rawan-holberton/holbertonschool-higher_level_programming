#!/usr/bin/python3
"""
Flask application displaying products from JSON or CSV files.
"""

from flask import Flask, render_template, request
import json
import csv

app = Flask(__name__)


def read_json():
    """
    Read products from a JSON file.

    Returns:
        list: List of products.
    """
    with open("products.json", "r") as file:
        return json.load(file)


def read_csv():
    """
    Read products from a CSV file.

    Returns:
        list: List of products.
    """
    products = []

    with open("products.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["id"] = int(row["id"])
            row["price"] = float(row["price"])
            products.append(row)

    return products


@app.route("/products")
def products():
    """
    Display products depending on the selected source.
    """

    source = request.args.get("source")
    product_id = request.args.get("id")

    products_list = []
    error = None

    if source == "json":
        products_list = read_json()

    elif source == "csv":
        products_list = read_csv()

    else:
        error = "Wrong source"

    if error is None and product_id:
        found = False

        for product in products_list:
            if str(product["id"]) == product_id:
                products_list = [product]
                found = True
                break

        if not found:
            products_list = []
            error = "Product not found"

    return render_template(
        "product_display.html",
        products=products_list,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)
