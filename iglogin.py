import os, traceback, sys
try:
    from instagrapi import Client
    cl = Client()
    cl.delay_range = [2, 5]
    try:
        cl.load_settings('session.json')
        cl.get_timeline_feed()
        print('SESSION_OK')
        sys.exit(0)
    except Exception:
        pass
    try:
        cl.login(os.environ['IG_USER'], os.environ['IG_PASS'])
        cl.dump_settings('session.json')
        print('LOGIN_OK', cl.username)
    except Exception as e:
        m = str(e)
        print('ERR:', m[:250])
        if 'code' in m.lower() or 'challenge' in m.lower():
            print('NEED_CODE')
except Exception:
    traceback.print_exc()
    print('NEED_CODE')
