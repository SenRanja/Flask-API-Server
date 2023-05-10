from flask import Flask, request, render_template, url_for
# from queryMysql.query import

app = Flask(__name__)

# API前缀
APIPrefix = '/rest/api/v1'

@app.route('/', methods=['GET', 'POST'],)
def index():
    return render_template("index.html")

if __name__ == "__main__":
    # if u run Flask Server on Production, please set debug=False
    app.run(host='0.0.0.0', debug=True)