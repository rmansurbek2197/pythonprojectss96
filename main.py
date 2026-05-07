from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)

@app.route("/users", methods=["GET", "POST"])
def handle_users():
    if request.method == "GET":
        users = User.query.all()
        return jsonify([user.name for user in users])
    elif request.method == "POST":
        new_user = User(name=request.json["name"], email=request.json["email"])
        db.session.add(new_user)
        db.session.commit()
        return jsonify({"message": "User added"})

@app.route("/products", methods=["GET", "POST"])
def handle_products():
    if request.method == "GET":
        products = Product.query.all()
        return jsonify([product.name for product in products])
    elif request.method == "POST":
        new_product = Product(name=request.json["name"], price=request.json["price"])
        db.session.add(new_product)
        db.session.commit()
        return jsonify({"message": "Product added"})

@app.route("/users/<int:user_id>", methods=["GET", "PUT", "DELETE"])
def handle_user(user_id):
    user = User.query.get(user_id)
    if user is None:
        return jsonify({"message": "User not found"})
    if request.method == "GET":
        return jsonify({"name": user.name, "email": user.email})
    elif request.method == "PUT":
        user.name = request.json["name"]
        user.email = request.json["email"]
        db.session.commit()
        return jsonify({"message": "User updated"})
    elif request.method == "DELETE":
        db.session.delete(user)
        db.session.commit()
        return jsonify({"message": "User deleted"})

@app.route("/products/<int:product_id>", methods=["GET", "PUT", "DELETE"])
def handle_product(product_id):
    product = Product.query.get(product_id)
    if product is None:
        return jsonify({"message": "Product not found"})
    if request.method == "GET":
        return jsonify({"name": product.name, "price": product.price})
    elif request.method == "PUT":
        product.name = request.json["name"]
        product.price = request.json["price"]
        db.session.commit()
        return jsonify({"message": "Product updated"})
    elif request.method == "DELETE":
        db.session.delete(product)
        db.session.commit()
        return jsonify({"message": "Product deleted"})

if __name__ == "__main__":
    db.create_all()
    app.run(debug=True)