from datetime import datetime

def validate_date(date_text):
    try:
        datetime.strptime(date_text, '%Y-%m-%d %H:%M:%S')
        return True
    except:
        return False

# 使用示例
print(validate_date('2019-01-01 00:00:00'))  # 返回True
print(validate_date('2019-01-32 00:00:00'))  # 返回False，因为没有32日
