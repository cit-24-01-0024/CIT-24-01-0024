from flask import Flask
import redis

app = Flask(__name__)

r = redis.Redis(
    host="redis",
    port=6379,
    decode_responses=True
)

@app.route("/")
def home():
    visits = r.incr("visits")

    return f"""
    <html>
        <head>
            <title>Docker Lab Application</title>
        </head>
        <body>
            <h1>Docker Web Application</h1>
            <h2>CCS3308 - Virtualization and Containers</h2>
            <p>Application is running successfully!</p>
            <p>Number of visits: {visits}</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
