# encoding=utf-8

import re
from configparser import ConfigParser
from datetime import datetime

import pymysql
from dbutils.pooled_db import PooledDB

from loguru_log import log_data, log_debug


def check_cve_id(cve_id):
    if re.match(r'^CVE-\d{4}-\d{4,}$', cve_id):
        return True
    else:
        return False

def check_timescope(time_scope):
    try:
        datetime.strptime(time_scope, '%Y-%m-%d %H:%M:%S')
        return True
    except:
        return False

def queryMysql(cve_id, timescope_start, timescope_end):
    twitter_res = queryFromTwitter(cve_id, timescope_start, timescope_end)
    twitter_res_specific_count = twitter_res[0]
    twitter_res_total_count = twitter_res[1]
    weibo_res = queryFromWeibo(cve_id, timescope_start, timescope_end)
    weibo_res_specific_count = weibo_res[0]
    weibo_res_total_count = weibo_res[1]
    return {
        "twitter":
                {
                    "specific_count": twitter_res_specific_count,
                    "total_count": twitter_res_total_count
                },
        "weibo":
                {
                    "specific_count": weibo_res_specific_count,
                    "total_count": weibo_res_total_count
                }
            }

def queryFromTwitter(cve_id, timescope_start, timescope_end):
    """返回值: (2, 29) 元组，有两个数，第一个是时间段内查询CVE出现的次数，第二个数字是该时间段内全部的推特数量"""
    global mysql_pool
    conn = mysql_pool.connection()
    try:
        with conn.cursor() as cur:
            sql_get_specific_cve_count = "select count(*) from `cve_trends`.`twitter_trends` where `cve_id` = %s and `created_at` BETWEEN %s and %s;"
            data = (
                cve_id,
                timescope_start,
                timescope_end
            )
            cur.execute(
                sql_get_specific_cve_count, data
            )
            res_get_specific_cve_count = cur.fetchone()
        cur.close()
        with conn.cursor() as cur2:
            sql_get_total_cve_count = "select count(*) from `cve_trends`.`twitter_trends` where `created_at` BETWEEN %s and %s;"
            data = (
                timescope_start,
                timescope_end
            )
            cur2.execute(
                sql_get_total_cve_count, data
            )
            res_get_total_cve_count = cur2.fetchone()
        cur2.close()
        conn.commit()
        return (res_get_specific_cve_count[0], res_get_total_cve_count[0])
        # log_data.success("插入数据成功")
    except Exception as err:
        log_debug.error("[!] Err: 访问数据出现错误。"+str(err))
        return (-1, -1)
    finally:
        conn.close()

def queryFromWeibo(cve_id, timescope_start, timescope_end):
    """返回值: (2, 29) 元组，有两个数，第一个是时间段内查询CVE出现的次数，第二个数字是该时间段内全部的推特数量"""
    global mysql_pool
    conn = mysql_pool.connection()
    try:
        with conn.cursor() as cur:
            sql_get_specific_cve_count = "select count(*) from `cve_trends`.`weibo` where `cve_id` = %s and `created_at` BETWEEN %s and %s;"
            data = (
                cve_id,
                timescope_start,
                timescope_end
            )
            cur.execute(
                sql_get_specific_cve_count, data
            )
            res_get_specific_cve_count = cur.fetchone()
        cur.close()
        with conn.cursor() as cur2:
            sql_get_total_cve_count = "select count(*) from `cve_trends`.`weibo` where `created_at` BETWEEN %s and %s;"
            data = (
                timescope_start,
                timescope_end
            )
            cur2.execute(
                sql_get_total_cve_count, data
            )
            res_get_total_cve_count = cur2.fetchone()
        cur2.close()
        conn.commit()
        return (res_get_specific_cve_count[0], res_get_total_cve_count[0])
        # log_data.success("插入数据成功")
    except Exception as err:
        log_debug.error("[!] Err: 访问数据出现错误。"+str(err))
        return (-1, -1)
    finally:
        conn.close()

def cve_timescope_query(data):
    # 从请求中获取查询参数
    cve_id = data['cve'].upper()
    timescope_start = data['timescope_start']
    timescope_end = data['timescope_end']
    if not check_cve_id(cve_id):
        return {"code": 406, "msg": "cve id is not valid, u need to provide cve_id like CVE-2023-0386"}
    if not check_timescope(timescope_start) or not check_timescope(timescope_end):
        return {"code": 406, "msg": "timescope is not valid, u need to provide timescope like '2019-01-01 00:00:00'"}
    # 连接mysql查询数据
    # queryMysql返回结果如下：
    # {
    #     "twitter":
    #         {
    #             "specific_count": twitter_res_specific_count,
    #             "total_count": twitter_res_total_count
    #         },
    #     "weibo":
    #         {
    #             "specific_count": weibo_res_specific_count,
    #             "total_count": weibo_res_total_count
    #         }
    # }
    res = queryMysql(cve_id, timescope_start, timescope_end)
    # 返回结果
    return {
        "data":
            [
                {
                    "type": "twitter",
                    "numbers": res["twitter"]["specific_count"],
                    "total": res["twitter"]["total_count"],
                 },
                {
                    "type": "weibo",
                    "numbers": res["weibo"]["specific_count"],
                    "total": res["weibo"]["total_count"],
                },
            ],
        "meta":
            {
                "date_start": timescope_start,
                "date_end": timescope_end,
            },
        "code": 200,
        }

# 解析config.ini中关于mysql的配置
config = ConfigParser()
config.read('config.ini', encoding='UTF-8')
mysql_host = config['mysql']['host']
mysql_user = config['mysql']['user']
mysql_passwd = config['mysql']['passwd']
mysql_port = int(config['mysql']['port'])
mysql_db = config['mysql']['db']

# 创建mysql数据库连接池
mysql_pool = PooledDB(
    pymysql, 50, host=mysql_host, user=mysql_user, passwd=mysql_passwd, port=mysql_port, db=mysql_db, maxconnections=None, blocking=True,
)
