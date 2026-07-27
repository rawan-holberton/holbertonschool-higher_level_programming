#!/usr/bin/python3
"""
Flask application that displays products from JSON, CSV or SQLite database.
"""

from flask import Flask, render_template, request
import json
import csv
import sqlite3


app = Flask(__name__)


def read_json():
    """
    Reads products from products.json file.
    """
    try:
        with open("products.json", "r") as file:
            return json.load(file)
    except Exception:
        return []


def read_csv():
    """
    Reads products from products.csv file.
    """
    products = []

    try:
        with open("products.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["id"] = int(row["id"])
                row["price"] = float(row["price"])
                products.append(row)

    except Exception:
        return []

    return products


def read_sql():
    """
    Reads products from SQLite database.
    """
    products = []

    try:
        conn = sqlite3.connect("products.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id, name, category, price FROM Products"
        )

        rows = cursor.fetchall()

        for row in rows:
            products.append({
                "id": row[0],
                "name": row[1],
                "category": row[2],
                "price": row[3]
            })

        conn.close()

    except Exception:
        return []

    return products


@app.route("/products")
def products():
    """
    Displays products depending on the selected data source.
    """

    source = request.args.get("source")
    product_id = request.args.get("id")

    error = None
    products_list = []

    if source == "json":
        products_list = read_json()

    elif source == "csv":
        products_list = read_csv()

    elif source == "sql":
        products_list = read_sql()

    else:
        error = "Wrong source"

    if product_id and not error:
        try:
            product_id = int(product_id)

            filtered = [
                product for product in products_list
                if product["id"] == product_id
            ]

            if filtered:
                products_list = filtered
            else:
                products_list = []
                error = "Product not found"

        except ValueError:
            error = "Product not found"
            products_list = []

    return render_template(
        "product_display.html",
        products=products_list,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)
