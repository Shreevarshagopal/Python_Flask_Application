
from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>DevOps Training Portal</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #dbeafe, #ede9fe);
            margin: 0;
            padding: 0;
        }

        nav {
            background-color: #172554;
            padding: 20px;
            text-align: center;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin: 15px;
            font-weight: bold;
            font-size: 16px;
        }

        nav a:hover {
            color: #38bdf8;
        }

        .container {
            background-color: white;
            max-width: 750px;
            margin: 70px auto;
            padding: 40px;
            text-align: center;
            border-radius: 15px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        }

        h1 {
            color: #2563eb;
        }

        p {
            color: #475569;
            font-size: 18px;
            line-height: 1.6;
        }

        .button {
            display: inline-block;
            background-color: #2563eb;
            color: white;
            padding: 12px 25px;
            text-decoration: none;
            border-radius: 8px;
            margin-top: 15px;
        }

        .button:hover {
            background-color: #1d4ed8;
        }

        footer {
            background-color: #172554;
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
        <a href="/courses">Courses</a>
        <a href="/contact">Contact</a>
    </nav>

    <div class="container">
        {{ content | safe }}
    </div>

    <footer>
        DevOps Training Portal | Python Flask Application
    </footer>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(
        HTML_TEMPLATE,
        content="""
        <h1>Welcome to My Flask Application 🚀</h1>
        <p>Welcome to our Cloud and DevOps Training Portal.</p>
        <p>Learn, Practice and Build Your Technical Skills!</p>
        <a class="button" href="/courses">Explore Courses</a>
        """
    )


@app.route("/about")
def about():
    return render_template_string(
        HTML_TEMPLATE,
        content="""
        <h1>About Us 🌟</h1>
        <p>Welcome to SURESHKUMAR DevOps Class.</p>
        <p>Explore practical training in Python, AWS, Linux,
        Docker and DevOps technologies.</p>
        """
    )


@app.route("/courses")
def courses():
    return render_template_string(
        HTML_TEMPLATE,
        content="""
        <h1>Our Training Programs 💻</h1>
        <p>🐍 Python Programming</p>
        <p>☁️ AWS Cloud Computing</p>
        <p>🐧 Linux Administration</p>
        <p>🐳 Docker & Containerization</p>
        <p>⚙️ Jenkins & CI/CD</p>
        """
    )


@app.route("/contact")
def contact():
    return render_template_string(
        HTML_TEMPLATE,
        content="""
        <h1>Contact Us 📞</h1>
        <p>For Training Enquiries</p>
        <h2 style="color:red;">+91 9688023053</h2>
        <p>SURESHKUMAR DevOps Class</p>
        """
    )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
