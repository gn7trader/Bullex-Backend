#!/usr/bin/env python3
import sys
import json
import argparse
import os
from bullexapi import Bullex

parser = argparse.ArgumentParser()
parser.add_argument('command', choices=['login', 'get_balance', 'buy'])
parser.add_argument('--email', default=os.getenv('BULLEX_EMAIL'))
parser.add_argument('--password', default=os.getenv('BULLEX_PASSWORD'))
parser.add_argument('--session', default=None)
parser.add_argument('--payload', default=None)
args = parser.parse_args()

def respond(obj):
    print(json.dumps(obj))

try:
    client = Bullex()
    if args.command == 'login':
        if not args.email or not args.password:
            respond({'error':'Email e senha necessários'})
            sys.exit(1)
        client.connect(email=args.email, password=args.password)
        respond({'success':True,'session':client.get_session()})
    elif args.command == 'get_balance':
        if args.session:
            client.set_session(args.session)
        balance = client.get_balance()
        respond({'success':True,'balance':balance})
    elif args.command == 'buy':
        if not args.payload:
            respond({'error':'Payload necessário'})
            sys.exit(1)
        payload = json.loads(args.payload)
        if args.session:
            client.set_session(args.session)
        price = payload.get('price')
        activeId = payload.get('activeId')
        action = payload.get('action')
        expiration = payload.get('expiration')
        order = client.buy(price=price, ACTIVES=activeId, ACTION=action, expirations=expiration)
        respond({'success':True,'order_id': order.get('id') if isinstance(order, dict) else order,'payload':payload})
except Exception as e:
    respond({'error': str(e)})
