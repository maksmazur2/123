import requests,re
s=requests.Session()
r=s.get("http://127.0.0.1:8000/admin_login")
print("GET", r.status_code)
m=re.search(r"name=\"csrfmiddlewaretoken\" value=\"([^\"]+)\"", r.text)
token=m.group(1) if m else None
print("token", bool(token))
r2=s.post("http://127.0.0.1:8000/admin_login", data={"uname":"admin","pwd":"1234","csrfmiddlewaretoken":token}, headers={"Referer":"http://127.0.0.1:8000/admin_login"})
print("POST", r2.status_code)
print("success text", "Logged In Successfully" in r2.text)
print("redirects", [h.status_code for h in r2.history])

