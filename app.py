
from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Travel Explorer</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #dbeafe, #fef3c7);
            margin: 0;
            padding: 0;
        }

        nav {
            background-color: #123047;
            padding: 20px;
            text-align: center;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin: 15px;
            font-weight: bold;
        }

        nav a:hover {
            color: #facc15;
        }

        .container {
            background: white;
            max-width: 750px;
            margin: 60px auto;
            padding: 40px;
            text-align: center;
            border-radius: 15px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        }

        h1 {
            color: #0284c7;
        }

        p {
            color: #475569;
            font-size: 18px;
            line-height: 1.6;
        }

        .button {
            display: inline-block;
            background: #0284c7;
            color: white;
            padding: 12px 25px;
            text-decoration: none;
            border-radius: 8px;
            margin-top: 15px;
        }

        .button:hover {
            background: #0369a1;
        }

        footer {
            background: #123047;
            color: white;
            text-align: center;
            padding: 15px;
        }
    </style>
</head>

<body>

    <nav>
        <a href="/">Home</a>
        <a href="/about">About</a>
        <a href="/destinations">Destinations</a>
        <a href="/contact">Contact</a>
    </nav>

    <div class="container">
        {{ content | safe }}
    </div>

    <footer>
        Travel Explorer | Explore the World 🌍
    </footer>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(
        HTML_TEMPLATE,
        content="""
        <h1>Welcome to Travel Explorer 🌍</h1>
        <p>Discover beautiful places and plan your next adventure.</p>
        <p>Your journey begins here!</p>
        <a class="button" href="/destinations">Explore Destinations</a>
        """
    )


@app.route("/about")
def about():
    return render_template_string(
        HTML_TEMPLATE,
        content="""
        <h1>About Us ✈️</h1>
        <p>Travel Explorer helps you discover exciting destinations.</p>
        <p>Explore new places, experience different cultures
        and create unforgettable memories.</p>
        """
    )


@app.route("/destinations")
def destinations():
    return render_template_string(
        HTML_TEMPLATE,
        content="""
        <h1>Popular Destinations 🏝️</h1>
        <p>🏔️ Ooty - Beautiful Hill Station</p>
        <p>🌴 Kerala - God's Own Country</p>
        <p>🏰 Jaipur - The Pink City</p>
        <p>🌊 Goa - Beaches and Adventure</p>
        """
    )


@app.route("/contact")
def contact():
    return render_template_string(
        HTML_TEMPLATE,
        content="""
        <h1>Contact Us 📞</h1>
        <p>Planning your next trip?</p>
        <p>Contact our travel team for enquiries.</p>
        <p><strong>Email:</strong> travel@example.com</p>
        <p>We are happy to help you!</p>
        """
    )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)

