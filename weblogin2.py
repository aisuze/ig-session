import os
import json, time, re, sys
from curl_cffi import requests as cr
c = {'username': os.environ.get('IG_USER'), 'password': os.environ.get('IG_PASS')}
import os
s = cr.Session(impersonate="chrome131")
s.headers.update({"x-ig-app-id": "936619743392459"})
r = s.get("https://www.instagram.com/", timeout=30)
tok = s.cookies.get_dict().get("csrftoken")
if not tok:
    s.get("https://www.instagram.com/accounts/login/", timeout=30)
    tok = s.cookies.get_dict().get("csrftoken")
print("csrf:", bool(tok))
ts = int(time.time())
pwd = "#PWD_INSTAGRAM_BROWSER:0&" + str(ts) + "&" + c['password']
r3 = s.post("https://www.instagram.com/api/v1/web/accounts/login/ajax/", data={
  "enc_password": pwd, "username": c['username'], "queryParams": "{}", "optIntoOneTap": "false"},
  headers={"x-csrftoken": tok, "x-requested-with": "XMLHttpRequest",
  "x-instagram-ajax": "1061333054", "referer": "https://www.instagram.com/accounts/login/"}, timeout=30)
print("POST:", r3.status_code, r3.text[:300])
sd = s.cookies.get_dict()
if sd.get('sessionid'):
    open('session-web.json','w').write(json.dumps(sd))
    print("SESSIONID_OK len:", len(sd['sessionid']))
else:
    print("NO_SESSIONID")
