from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
        <head>
            <title>Mohammad Homayounfar</title>
            <style>
                body {
                    font-family: Arial;
                    text-align: center;
                    margin-top: 50px;
                    background-color: #f4f4f4;
                }
                h1 { color: #333; }
                p { color: #666; font-size: 18px; }
                #roadmap-img {
                    width: 33%;
                    height: auto;
                    border-radius: 8px;
                    margin-top: 20px;
                    display: block;
                    margin-left: 0;
                    margin-right: auto;
                    cursor: pointer;
                    transition: width 0.3s ease;
                }
                #roadmap-img.big {
                    width: 66%;
                }
            </style>
        </head>
        <body>
            <h1>Welcome to My Portfolio</h1>
            <p>Hi, I'm Mohammad. I am a Software Engineering student learning DevOps.</p>
            <p>I build things with Python, Docker, and Git.</p>
            <p>My DevOps Roadmap (click to enlarge):</p>

            <img
                id="roadmap-img"
                src="https://roadmap.sh/roadmaps/devops.png"
                alt="DevOps Roadmap"
                onclick="this.classList.toggle('big')"
            >

        </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
