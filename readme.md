### 简要描述

通过cve编号和时间段获取热度信息。

目前支持微博、推特的爬虫检索，微博上安全相关数据量较少，推特数据量较大。

已在`cve_trends`.`twitter_trends`部署了`cve_id`和`created_at`的复合索引。

### 部署

```
python3 -m pip install -r requirements.txt
python3 blingTrendsAPIServer.py
```

### 接口状态

已完成

### 请求URL

http://192.168.3.38:5000/query_cve

##### 请求方式

post

###### 请求参数示例

```
{"auth":"dp23MMMsa2346G02S2","cve":"CVE-2023-22787","timescope_start":"2023-05-09 00:30:00","timescope_end":"2023-05-09 23:40:00"}
```

###### 请求json字段说明

```
字段名	必选	类型	说明
auth	是	string	认证字符串，类似于gitlab的PAT
cve	是	string	CVE编号，如CVE-2023-22787
timescope_start	是	string	起始时间，如2023-05-09 00:30:00
timescope_end	是	string	终结时间，如2023-05-09 23:40:00
```

##### 成功返回示例
```
{
  "data": [
    {
      "numbers": 1,
      "total": 870,
      "type": "twitter"
    },
    {
      "numbers": 0,
      "total": 7,
      "type": "weibo"
    }
  ],
  "meta": {
    "date_end": "2023-05-09 23:40:00",
    "date_start": "2023-05-09 00:30:00"
  }
}
失败返回示例
{
  "err": "u need provide auth key"
}

```
