FROM amd64/alpine:3.14

ADD . /api-server/

RUN apk update && apk add tzdata && cp /usr/share/zoneinfo/Asia/Shanghai /etc/localtime && echo "Asia/Shanghai" > /etc/timezone && apk del tzdata && apk add --update --no-cache python3 py3-pip && python3 -m pip install -r /api-server/requirements.txt

WORKDIR /api-server

EXPOSE 5000

ENTRYPOINT ["python3", "/api-server/blingTrendsAPIServer.py"]
