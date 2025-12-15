from flask import Flask, request, Response
import requests

app = Flask(__name__)

# --- CONFIGURATION ---
# CHANGE THIS URL to the site you want to visit (e.g., https://discord.com)
TARGET_URL = 'itch.io' 

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def proxy(path):
    # This grabs the data from the target site
    url = f"{TARGET_URL}/{path}"
    
    # It forwards your request to the target
    resp = requests.request(
        method=request.method,
        url=url,
        headers={k:v for k,v in request.headers if k.lower() != 'host'},
        data=request.get_data(),
        cookies=request.cookies,
        allow_redirects=True
    )

    # It sends the data back to you
    excluded_headers = ['content-encoding', 'content-length', 'transfer-encoding', 'connection']
    headers = [(name, value) for (name, value) in resp.raw.headers.items()
               if name.lower() not in excluded_headers]

    return Response(resp.content, resp.status_code, headers)

if __name__ == '__main__':
    # This runs the server on port 8080
    app.run(host='0.0.0.0', port=8080)