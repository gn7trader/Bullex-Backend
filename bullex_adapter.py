#!/usr/bin/env python3
import sys
import json
import argparse
import os
from bullexapi import Bullex
import pickle  # Para salvar a sessão em arquivo

SESSION_FILE = 'bullex_session.pkl'

parser = argparse.ArgumentParser()
parser.add_argument('command', choices=['login', '2fa', 'get_balance', 'buy'])
parser.add_argument('--email', default=os.getenv('BULLEX_EMAIL'))
parser.add_argument('--password', default=os.getenv('BULLEX_PASSWORD'))
parser.add_argument('--sms_code', default=None)
parser.add_argument('--payload', default=None)
args = parser.parse_args()

def respond(obj):
    print(json.dumps(obj))

client = Bullex()

def save_session(client):
    with open(SESSION_FILE, 'wb') as f:
        pickle.dump(client.get_session(), f)

def load_session(client):
    if os.path.exists(SESSION_FILE):
        with open(SESSION_FILE, 'rb') as f:
            session = pickle.load(f)
            client.set_session(session)
            return True
    return False

try:
    if args.command == 'login':
        if not args.email or not args.password:
            respond({'error': 'Email e senha necessários'})
            sys.exit(1)
        client.connect(email=args.email, password=args.password)
        # Depois da primeira etapa de login, Bullex enviará SMS
        respond({'success': True, 'message': 'Código 2FA enviado'})
    
    elif args.command == '2fa':
        if not args.sms_code:
            respond({'error': 'Código SMS necessário'})
            sys.exit(1)
        client.connect_2fa(args.sms_code)
        save_session(client)
        respond({'success': True, 'message': 'Sessão criada e armazenada'})
    
    else:
        # Para get_balance ou buy, tenta carregar sessão salva
        if not load_session(client):
            respond({'error': 'Sessão não encontrada. Faça login e 2FA primeiro.'})
            sys.exit(1)
        
        if args.command == 'get_balance':
            balance = client.get_balance()
            respond({'success': True, 'balance': balance})
        elif args.command == 'buy':
            if not args.payload:
                respond({'error': 'Payload necessário'})
                sys.exit(1)
            payload = json.loads(args.payload)
            order = client.buy(
                price=payload.get('price'),
                ACTIVES=payload.get('activeId'),
                ACTION=payload.get('action'),
                expirations=payload.get('expiration')
            )
            respond({'success': True, 'order_id': order.get('id'), 'payload': payload})

except Exception as e:
    respond({'error': str(e)})
