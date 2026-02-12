from flask import Flask, send_from_directory

app = Flask(__name__)

@app.route("/hls/<path:filename>")
def hls(filename):
    return send_from_directory("/usr/local/nginx/html/hls", filename)

app.run(host="0.0.0.0", port=8080,debug=True)
