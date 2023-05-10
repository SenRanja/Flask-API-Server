# encoding=utf-8

import re

def check_cve_id(cve_id):
    if re.match(r'^CVE-\d{4}-\d{4,}$', cve_id):
        return True
    else:
        return False

def check_timescope(cve_id):
    if re.match(r'^CVE-\d{4}-\d{4,}$', cve_id):
        return True
    else:
        return False

def cve_timescope_query(data):
    cve_id = data['cve'].upper()
    if not check_cve_id(cve_id):
        return {"err": "cve id is not valid, u need to provide cve_id like CVE-2023-0386"}
    timescope_start = data['timescope_start']
    timescope_end = data['timescope_end']
    if not check_timescope(timescope_start) or not check_timescope(timescope_end):
        return {"err": "timescope is not valid, u need to provide timescope like '2019-01-01 00:00:00'"}
    return {
        "data":
            [
                {
                    "type": "weibo",
                    "numbers": 10,
                    "total": 10000,
                 },
                {
                    "type": "twitter",
                    "numbers": 220,
                    "total": 20000,
                },
            ],
        "meta":
            {
                "date_start": "2019-01-01 00:00:00",
                "date_end": "2019-01-02 00:00:00",
            },
        }