from flask import Flask, render_template, redirect, request

app = Flask(__name__)

# 🔹 Product Data
products = [
    {"id": 1, "name": "T-shirt", "price": 500, "category": "clothing"},
    {"id": 2, "name": "Jeans", "price": 1200, "category": "clothing"},
    {"id": 3, "name": "Shoes", "price": 1500, "category": "footwear"},
    {"id": 4, "name": "Sneakers", "price": 2000, "category": "footwear"},
    {"id": 5, "name": "Watch", "price": 2000, "category": "accessories"},
    {"id": 6, "name": "Backpack", "price": 1000, "category": "accessories"},
    {"id": 7, "name": "Headphones", "price": 2500, "category": "electronics"},
    {"id": 8, "name": "Mobile Cover", "price": 300, "category": "electronics"}
]

# 🔹 Cart Storage
cart = []

# 🔹 Home Page
@app.route('/')
def home():
    return render_template('index.html', products=products)

# 🔹 Add to Cart
@app.route('/add/<int:id>')
def add_to_cart(id):
    for p in products:
        if p["id"] == id:
            cart.append(p)
    return redirect('/cart')

# 🔹 View Cart
@app.route('/cart')
def view_cart():
    return render_template('cart.html', cart=cart)

# 🔹 AI Chatbot
@app.route('/ai', methods=['GET', 'POST'])
def ai_shopper():
    chat = []

    if request.method == 'POST':
        budget = int(request.form['budget'])
        category = request.form['category']
        occasion = request.form['occasion']

        # User message
        user_msg = f"Budget: {budget}, Category: {category}, Occasion: {occasion}"
        chat.append({"type": "user", "text": user_msg})

        # Filter products
        filtered = [
            p for p in products
            if p['price'] <= budget and p['category'].lower() == category.lower()
        ]

        # Bot response
        if filtered:
            for p in filtered:
                msg = f"For a {occasion} occasion, I recommend {p['name']} (₹{p['price']})"
                chat.append({"type": "bot", "text": msg})
        else:
            chat.append({"type": "bot", "text": "No products found. Try different inputs."})

        return render_template('ai.html', chat=chat)

    return render_template('ai.html', chat=[])
# 🔹 Run App
if __name__ == '__main__':
    app.run(debug=True)