from flask import Flask, request, render_template_string

app = Flask(__name__)

menu_items = [
    {'name': 'Pizza', 'price': 10},
    {'name': 'Burger', 'price': 8},
    {'name': 'Pasta', 'price': 12},
    {'name': 'Salad', 'price': 7},
    {'name': 'Sandwich', 'price': 6}
]

@app.route('/')
def home():
    menu_options = ''.join([f"<option value='{item['name']}'>{item['name']} - ${item['price']}</option>" for item in menu_items])
    
    html = f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Food Delivery App</title>
        <style>
            body {{ font-family: Arial, sans-serif; max-width: 600px; margin: 50px auto; }}
            .container {{ background-color: #f5f5f5; padding: 30px; border-radius: 10px; }}
            h1 {{ color: #333; }}
            form {{ padding: 20px 0; }}
            select, input[type="number"], input[type="submit"] {{ padding: 10px; margin: 10px 0; font-size: 16px; }}
            input[type="submit"] {{ background-color: #4CAF50; color: white; border: none; cursor: pointer; border-radius: 5px; }}
            input[type="submit"]:hover {{ background-color: #45a049; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Welcome to Food Delivery</h1>
            <form method="post" action="/order">
                <label for="food">Select Food Item:</label><br>
                <select id="food" name="food" required>
                    <option value="">-- Choose an item --</option>
                    {menu_options}
                </select><br>
                
                <label for="quantity">Quantity:</label><br>
                <input type="number" id="quantity" name="quantity" min="1" value="1" required><br>
                
                <label for="address">Delivery Address:</label><br>
                <input type="text" id="address" name="address" placeholder="Enter your address" required><br>
                
                <input type="submit" value="Place Order">
            </form>
        </div>
    </body>
    </html>
    '''
    return html

@app.route('/order', methods=['POST'])
def order():
    food = request.form['food']
    quantity = int(request.form['quantity'])
    address = request.form['address']
    
    price = next((item['price'] for item in menu_items if item['name'] == food), 0)
    total = price * quantity
    
    html = f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Order Confirmation</title>
        <style>
            body {{ font-family: Arial, sans-serif; max-width: 600px; margin: 50px auto; }}
            .container {{ background-color: #e8f5e9; padding: 30px; border-radius: 10px; }}
            h1 {{ color: #2e7d32; }}
            .order-details {{ background-color: white; padding: 20px; border-radius: 5px; margin: 20px 0; }}
            a {{ display: inline-block; margin-top: 20px; padding: 10px 20px; background-color: #4CAF50; color: white; text-decoration: none; border-radius: 5px; }}
            a:hover {{ background-color: #45a049; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>✓ Order Confirmed!</h1>
            <div class="order-details">
                <p><strong>Item:</strong> {food}</p>
                <p><strong>Quantity:</strong> {quantity}</p>
                <p><strong>Price per item:</strong> ${price}</p>
                <p><strong>Total:</strong> ${total}</p>
                <p><strong>Delivery Address:</strong> {address}</p>
            </div>
            <p>Your food will be delivered soon. Thank you for your order!</p>
            <a href="/">Place Another Order</a>
        </div>
    </body>
    </html>
    '''
    return html

@app.route('/motivate')
def motivate():
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Unstoppable - Motivational Design</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                background: linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 50%, #2d1b0a 100%);
                font-family: 'Arial', sans-serif;
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                color: #fff;
                overflow: hidden;
            }
            
            .container {
                max-width: 900px;
                text-align: center;
                position: relative;
                z-index: 1;
            }
            
            .background-glow {
                position: fixed;
                top: 50%;
                left: 50%;
                width: 800px;
                height: 800px;
                background: radial-gradient(circle, rgba(218, 165, 32, 0.3) 0%, transparent 70%);
                border-radius: 50%;
                transform: translate(-50%, -50%);
                filter: blur(80px);
                z-index: 0;
            }
            
            .quotes {
                font-size: 4rem;
                font-weight: bold;
                line-height: 1.2;
                margin-bottom: 30px;
                text-shadow: 
                    0 0 50px rgba(218, 165, 32, 0.8),
                    0 0 100px rgba(218, 165, 32, 0.5),
                    0 4px 20px rgba(0, 0, 0, 0.8);
                letter-spacing: 2px;
            }
            
            .gold-text {
                background: linear-gradient(135deg, #ffd700, #ffed4e, #daa520);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
                filter: drop-shadow(0 0 30px rgba(218, 165, 32, 0.7));
            }
            
            .subtitle {
                font-size: 1.5rem;
                color: #b8860b;
                margin-top: 40px;
                text-shadow: 0 0 20px rgba(218, 165, 32, 0.6);
                font-style: italic;
            }
            
            .power-line {
                width: 200px;
                height: 3px;
                background: linear-gradient(90deg, transparent, #daa520, transparent);
                margin: 40px auto;
                box-shadow: 0 0 30px rgba(218, 165, 32, 0.8);
            }
            
            .spark {
                position: absolute;
                pointer-events: none;
            }
            
            @keyframes sparkle {
                0% {
                    opacity: 0;
                    transform: translateY(0) scale(1);
                }
                50% {
                    opacity: 1;
                }
                100% {
                    opacity: 0;
                    transform: translateY(-30px) scale(0);
                }
            }
            
            @keyframes glow-pulse {
                0%, 100% {
                    opacity: 0.6;
                    filter: drop-shadow(0 0 20px rgba(218, 165, 32, 0.6));
                }
                50% {
                    opacity: 1;
                    filter: drop-shadow(0 0 40px rgba(218, 165, 32, 0.9));
                }
            }
            
            @keyframes wave {
                0%, 100% {
                    transform: scaleX(1) scaleY(1);
                    opacity: 0.3;
                }
                50% {
                    transform: scaleX(1.2) scaleY(1.1);
                    opacity: 0.1;
                }
            }
            
            .energy-wave {
                position: absolute;
                border: 2px solid rgba(218, 165, 32, 0.4);
                border-radius: 50%;
                left: 50%;
                top: 50%;
                transform: translate(-50%, -50%);
                animation: wave 3s ease-out infinite;
            }
            
            .wave-1 { width: 300px; height: 300px; animation-delay: 0s; }
            .wave-2 { width: 450px; height: 450px; animation-delay: 1s; }
            .wave-3 { width: 600px; height: 600px; animation-delay: 2s; }
            
            .glow-container {
                animation: glow-pulse 2s ease-in-out infinite;
            }
            
            .ember {
                position: fixed;
                pointer-events: none;
            }
            
            @keyframes rise {
                0% {
                    opacity: 1;
                    transform: translateY(0) translateX(0);
                }
                100% {
                    opacity: 0;
                    transform: translateY(-100px) translateX(20px);
                }
            }
            
            .cta-button {
                display: inline-block;
                margin-top: 50px;
                padding: 20px 50px;
                font-size: 1.3rem;
                font-weight: bold;
                background: linear-gradient(135deg, #daa520, #ffd700);
                color: #000;
                border: 3px solid #ffed4e;
                border-radius: 50px;
                cursor: pointer;
                text-decoration: none;
                text-transform: uppercase;
                letter-spacing: 3px;
                box-shadow: 
                    0 0 40px rgba(218, 165, 32, 0.8),
                    inset 0 0 20px rgba(255, 255, 255, 0.3);
                transition: all 0.3s ease;
            }
            
            .cta-button:hover {
                transform: scale(1.05);
                box-shadow: 
                    0 0 60px rgba(218, 165, 32, 1),
                    inset 0 0 30px rgba(255, 255, 255, 0.5);
            }
            
            .nav-link {
                position: absolute;
                top: 20px;
                left: 20px;
                color: #daa520;
                text-decoration: none;
                font-size: 1.1rem;
                padding: 10px 20px;
                border: 2px solid #daa520;
                border-radius: 5px;
                transition: all 0.3s ease;
            }
            
            .nav-link:hover {
                background-color: rgba(218, 165, 32, 0.2);
                box-shadow: 0 0 20px rgba(218, 165, 32, 0.5);
            }
        </style>
    </head>
    <body>
        <a href="/" class="nav-link">← Back to App</a>
        
        <div class="background-glow"></div>
        
        <div class="energy-wave wave-1"></div>
        <div class="energy-wave wave-2"></div>
        <div class="energy-wave wave-3"></div>
        
        <div class="container">
            <div class="glow-container">
                <div class="quotes">
                    <span class="gold-text">YOU ARE</span><br>
                    <span style="color: #ffed4e;">UNSTOPPABLE</span>
                </div>
                
                <div class="power-line"></div>
                
                <div class="subtitle">
                    Unleash your inner strength. Embrace the fire within. 
                    <br>There is no limit to what you can achieve.
                </div>
                
                <div style="margin-top: 60px; font-size: 1.2rem; color: #b8860b; line-height: 1.8;">
                    <p>✨ Your potential knows no bounds</p>
                    <p>⚡ Your determination is unbreakable</p>
                    <p>🔥 Your vision will become reality</p>
                </div>
            </div>
            
            <a href="/" class="cta-button">Continue Your Journey</a>
        </div>
        
        <script>
            // Create sparks
            function createSpark() {
                const spark = document.createElement('div');
                spark.className = 'spark';
                spark.innerHTML = '✨';
                spark.style.left = Math.random() * window.innerWidth + 'px';
                spark.style.top = Math.random() * window.innerHeight + 'px';
                spark.style.opacity = '1';
                spark.style.fontSize = (Math.random() * 20 + 10) + 'px';
                spark.style.animation = 'sparkle ' + (Math.random() * 2 + 2) + 's ease-out forwards';
                
                document.body.appendChild(spark);
                
                setTimeout(() => spark.remove(), 4000);
            }
            
            // Create embers
            function createEmber() {
                const ember = document.createElement('div');
                ember.className = 'ember';
                ember.innerHTML = '🔥';
                ember.style.left = Math.random() * window.innerWidth + 'px';
                ember.style.bottom = '-20px';
                ember.style.opacity = '1';
                ember.style.fontSize = (Math.random() * 15 + 8) + 'px';
                ember.style.animation = 'rise ' + (Math.random() * 3 + 3) + 's ease-out forwards';
                
                document.body.appendChild(ember);
                
                setTimeout(() => ember.remove(), 6000);
            }
            
            // Generate sparks and embers
            setInterval(createSpark, 300);
            setInterval(createEmber, 500);
            
            // Initial sparks
            for (let i = 0; i < 5; i++) {
                setTimeout(createSpark, i * 100);
            }
        </script>
    </body>
    </html>
    '''
    return html

if __name__ == '__main__':
    app.run(debug=True)