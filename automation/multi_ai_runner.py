import json, os, sys, urllib.error, urllib.request
from datetime import datetime, timezone

MAX_TASK_CHARS = 12000
MAX_OUTPUT_TOKENS = 1200

def call_chat(name, base_url, key, model, task):
    payload = {
        'model': model,
        'messages': [
            {'role': 'system', 'content': 'You are an independent member of a multi-AI review team. Answer directly. State assumptions, uncertainty, evidence needs, and risks. Never claim to have changed GitHub files.'},
            {'role': 'user', 'content': task}
        ],
        'temperature': 0.3,
        'max_tokens': MAX_OUTPUT_TOKENS
    }
    req = urllib.request.Request(base_url.rstrip('/') + '/chat/completions',
        data=json.dumps(payload).encode('utf-8'),
        headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json', 'User-Agent': 'AI-Collaboration-Hub/0.1'},
        method='POST')
    try:
        with urllib.request.urlopen(req, timeout=75) as response:
            result = json.loads(response.read().decode('utf-8'))
        choices = result.get('choices') or []
        if not choices: raise RuntimeError('Provider returned no choices')
        content = (choices[0].get('message') or {}).get('content', '')
        if isinstance(content, list): content = '\\n'.join(str(x.get('text', x)) if isinstance(x, dict) else str(x) for x in content)
        return {'provider': name, 'model': model, 'content': str(content), 'usage': result.get('usage') or {}}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode('utf-8', errors='replace')[:1000]
        raise RuntimeError(name + ' HTTP ' + str(exc.code) + ': ' + detail) from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(name + ' network error: ' + str(exc.reason)) from exc

def main():
    task = os.environ.get('TASK', '').strip()
    if not task: sys.exit('TASK input is required')
    if len(task) > MAX_TASK_CHARS: sys.exit('Task exceeds ' + str(MAX_TASK_CHARS) + ' characters')

    results, errors = [], []
    allow_paid = os.environ.get('ALLOW_PAID_MODELS', '').strip().lower() in ('true', '1', 'yes', 'on')
    deepseek_key = os.environ.get('DEEPSEEK_API_KEY', '').strip()
    openrouter_key = os.environ.get('OPENROUTER_API_KEY', '').strip()

    providers = []
    if deepseek_key and allow_paid:
        providers.append(('DeepSeek', 'https://api.deepseek.com', deepseek_key, os.environ.get('DEEPSEEK_MODEL', 'deepseek-flash')))
    elif deepseek_key:
        errors.append('DeepSeek skipped: paid usage is disabled. Set the repository Actions variable ALLOW_PAID_MODELS=true to opt in.')
    if openrouter_key:
        providers.append(('OpenRouter free route', 'https://openrouter.ai/api/v1', openrouter_key, os.environ.get('OPENROUTER_MODEL', 'openrouter/free')))

    for name, base, key, model in providers:
        try: results.append(call_chat(name, base, key, model, task))
        except Exception as exc: errors.append(str(exc))

    if not results:
        for error in errors: print(error, file=sys.stderr)
        sys.exit('No provider succeeded. Configure OpenRouter, or explicitly enable DeepSeek paid usage with ALLOW_PAID_MODELS=true and DEEPSEEK_API_KEY.')

    lines = ['# Multi-AI run result', '', '- UTC time: ' + datetime.now(timezone.utc).isoformat(), '- Successful providers: ' + str(len(results)), '- Skipped/failed providers: ' + str(len(errors)), '- No repository files were committed.', '', '## Task', '', task, '']
    for item in results:
        lines += ['## ' + item['provider'] + ' (' + item['model'] + ')', '', item['content'], '', '### Usage metadata', '', '```json', json.dumps(item['usage'], ensure_ascii=False, indent=2), '```', '']
    if errors: lines += ['## Provider notes', ''] + ['- ' + e for e in errors] + ['']
    os.makedirs('output', exist_ok=True)
    with open('output/multi-ai-result.md', 'w', encoding='utf-8') as f: f.write('\\n'.join(lines))
    print('Completed: ' + str(len(results)) + ' provider(s); ' + str(len(errors)) + ' skipped/failed.')

if __name__ == '__main__': main()
