from dotenv import load_dotenv
import os
import requests

load_dotenv()
base_url = os.getenv('LLM_BASE_URL')
token = os.getenv('LLM_TOKEN')
print('BASE_URL=', base_url)
print('LLM_TOKEN_PRESENT=', bool(token))
print('LLM_TOKEN_LEN=', len(token) if token else 0)

if token and base_url:
    try:
        url = base_url.rstrip('/') + '/models'
        r = requests.get(url, headers={
            'Authorization': f'Bearer {token}',
            'Accept': 'application/json'
        }, timeout=15)
        print('STATUS=', r.status_code)
        print('TEXT=', r.text[:500])
    except Exception as e:
        print('REQUEST_ERROR=', repr(e))
