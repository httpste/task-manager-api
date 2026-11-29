import json
import os
from urllib.request import Request, urlopen


def payload(model, history):
    return {'model': model, 'messages': [{'role':'system','content':'You are a concise customer support assistant.'}] + history[-12:]}


def reply(history):
    endpoint = os.environ['CHAT_ENDPOINT']
    if not endpoint.startswith('https://'):
        raise ValueError('HTTPS endpoint required')
    request = Request(endpoint, data=json.dumps(payload(os.environ['CHAT_MODEL'], history)).encode(), headers={'Content-Type':'application/json','Authorization':'Bearer '+os.environ['CHAT_API_KEY']}, method='POST')
    with urlopen(request, timeout=30) as response:
        return json.load(response)['choices'][0]['message']['content']

if __name__ == '__main__':
    history = []
    while True:
        try:
            message = input('You: ').strip()
        except (EOFError, KeyboardInterrupt):
            break
        if message == '/quit':
            break
        if not message:
            continue
        history.append({'role':'user','content':message})
        try:
            answer = reply(history)
        except (OSError, KeyError, ValueError) as exc:
            history.pop()
            print(f'Request failed: {type(exc).__name__}')
            continue
        print('Assistant:', answer)
        history.append({'role':'assistant','content':answer})
        history = history[-12:]
