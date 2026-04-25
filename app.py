from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    # 외부 접속 허용을 위해 0.0.0.0으로 설정
    app.run(host='0.0.0.0', port=5000, debug=True)