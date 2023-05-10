from flask import Flask, request, render_template, url_for
from queryMysql.query import cve_timescope_query
from configparser import ConfigParser

# 日志记录
from loguru_log import log_debug, log_data

def acquireAuthKeys():
    config = ConfigParser()
    config.read('config.ini', encoding='UTF-8')
    authKeys = [ i for i in config['authorization']['consumerKey'].split(",") if i!='' ]
    return authKeys

app = Flask(__name__)

@app.route('/query_cve', methods=['GET', 'POST'],)
def index():
    authKeys = acquireAuthKeys()
    data = request.get_json()
    if data is None:
        return {"code": 406, "msg": "request data is not a json"}
    if 'cve' not in data.keys() or 'timescope_start' not in data.keys() or 'timescope_end' not in data.keys():
        return {"code": 406, "msg": "u need to provide cve, timescope_start, timescope_end"}
    if 'auth' not in data.keys():
        return {"code": 401, "msg": "u need provide auth key"}
    if data['auth'] not in authKeys:
        return {"code": 401, "msg": "wrong auth key"}
    return cve_timescope_query(data)

if __name__ == "__main__":
    app.run(host='0.0.0.0', debug=False)