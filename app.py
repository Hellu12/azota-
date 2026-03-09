from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import requests
import os
import json
import re

app = Flask(__name__, static_folder='static', template_folder='templates')
CORS(app)

# ── Routes ─────────────────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/solve', methods=['POST'])
def solve():
    """Proxy Groq API - tránh CORS từ browser"""
    data = request.get_json()
    api_key = data.get('key', '')
    exam    = data.get('exam', '')

    if not api_key:
        return jsonify({'error': 'Chua co API Key'}), 400
    if not exam or len(exam) < 10:
        return jsonify({'error': 'De bai qua ngan'}), 400

    try:
        resp = requests.post(
            'https://api.groq.com/openai/v1/chat/completions',
            headers={
                'Authorization': f'Bearer {api_key}',
                'Content-Type': 'application/json'
            },
            json={
                'model': 'llama-3.3-70b-versatile',
                'temperature': 0.05,
                'max_tokens': 4096,
                'messages': [
                    {
                        'role': 'system',
                        'content': (
                            'Ban la chuyen gia giai bai kiem tra Viet Nam. Do chinh xac cao nhat.\n'
                            'CHI tra ve JSON thuan (tuyet doi khong markdown, khong backtick):\n'
                            '{"questions":[{"num":1,"question":"tom tat cau hoi","answer":"A","explanation":"ly do ngan gon"}]}\n'
                            'Trac nghiem: chon dap an A/B/C/D dung nhat.\n'
                            'Tu luan: tra loi ngan gon chinh xac.'
                        )
                    },
                    {
                        'role': 'user',
                        'content': f'De bai:\n\n{exam}'
                    }
                ]
            },
            timeout=30
        )

        if resp.status_code == 401:
            return jsonify({'error': 'API Key sai hoac het han!'}), 401
        if not resp.ok:
            err = resp.json().get('error', {})
            return jsonify({'error': err.get('message', f'Loi HTTP {resp.status_code}')}), resp.status_code

        result = resp.json()
        raw = result['choices'][0]['message']['content']

        # Parse JSON from response
        m = re.search(r'\{[\s\S]*\}', raw)
        if not m:
            return jsonify({'error': 'AI tra ve sai dinh dang, thu lai.'}), 500

        parsed = json.loads(m.group())
        questions = parsed.get('questions', [])

        return jsonify({'questions': questions, 'raw': raw})

    except requests.Timeout:
        return jsonify({'error': 'Timeout — thu lai sau.'}), 504
    except json.JSONDecodeError:
        return jsonify({'error': 'Loi parse JSON tu AI.'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/fetch-exam', methods=['POST'])
def fetch_exam():
    """Thu lay noi dung de bai tu URL"""
    data = request.get_json()
    url  = data.get('url', '')
    if not url:
        return jsonify({'error': 'Khong co URL'}), 400
    try:
        resp = requests.get(url, timeout=10,
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'})
        # Strip HTML
        from html.parser import HTMLParser
        class P(HTMLParser):
            def __init__(self):
                super().__init__(); self.parts=[]
            def handle_data(self,d): self.parts.append(d)
        p=P(); p.feed(resp.text)
        text=' '.join(p.parts).strip()
        text=re.sub(r'\s+',' ',text)[:6000]
        return jsonify({'text': text})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
