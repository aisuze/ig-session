import os, traceback
try:
    from instagrapi import Client
    cl = Client()
    cl.delay_range = [2, 5]
    cl.login(os.environ['IG_USER'], os.environ['IG_PASS'])
    cl.dump_settings('session.json')
    print('LOGIN_OK', cl.username)
except Exception:
    traceback.print_exc()
