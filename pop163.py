import poplib

POP3_SERVER = "pop.163.com"  # 👉 请确认这里与你的邮箱后缀一致
EMAIL_ACCOUNT = ""
AUTH_CODE = "" # 确保这是最新生成的授权码，无空格

try:
    print(f"正在连接到 {POP3_SERVER}...")
    server = poplib.POP3_SSL(POP3_SERVER)
    
    print("正在尝试登录...")
    server.user(EMAIL_ACCOUNT)
    server.pass_(AUTH_CODE)
    
    print("✅ 登录成功！账号、授权码和服务器匹配无误。")
    server.quit()
    
except poplib.error_proto as e:
    print(f"❌ 登录被拒绝: {e}")
    print("👉 请检查：1. 邮箱后缀与 pop 服务器是否一致？ 2. 网页端是否需要确认‘不安全登录’？")
except Exception as e:
    print(f"❌ 网络或系统错误: {e}")
