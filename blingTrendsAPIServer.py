from flask import Flask, request, render_template, url_for
from queryMysql.query import cve_timescope_query
from configparser import ConfigParser

# 日志记录
from loguru_log import log_debug, log_data

config = ConfigParser()
config.read('config.ini', encoding='UTF-8')

app = Flask(__name__)

# API前缀
APIPrefix = '/rest/api/v1'

@app.route('/query_cve', methods=['GET', 'POST'],)
def index():
    data = request.get_json()
    if data is None:
        return {"err": "request data is not a json"}
    if 'cve' not in data.keys() or 'timescope_start' not in data.keys() or 'timescope_end' not in data.keys():
        return {"err": "u need to provide cve, timescope_start, timescope_end"}
    return cve_timescope_query(data)

if __name__ == "__main__":
    app.run(host='0.0.0.0', debug=True)