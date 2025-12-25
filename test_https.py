# test_https.py
import urllib.request
import ssl

# 创建不验证证书的上下文（仅用于测试！）
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

try:
    with urllib.request.urlopen("https://10.155.130.141:8080", context=ctx, timeout=10) as resp:
        print("✅ 成功连接！状态码:", resp.getcode())
        print("前200字符内容:")
        print(resp.read(200).decode('utf-8', errors='ignore'))
except Exception as e:
    print("❌ 连接失败:", e)