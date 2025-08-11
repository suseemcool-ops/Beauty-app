from flask import Flask, render_template

app = Flask(__name__)

products = [
    {"name": "Hydrating Serum", "brand": "GlowSkin", "price": 45.00, "rating": 4.8},
    {"name": "Vitamin C Cream", "brand": "RadiantCare", "price": 60.00, "rating": 4.5},
    {"name": "Anti-Aging Lotion", "brand": "SkinRevive", "price": 80.00, "rating": 4.2}
]

for product in products:
    product["score"] = round(product["rating"] / product["price"], 4)

@app.route('/')
def index():
    return render_template('index.html', products=products)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
