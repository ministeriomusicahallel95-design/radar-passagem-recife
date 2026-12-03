#!/usr/bin/env python3
"""Acrescenta uma rodada de preços ao data.json e publica no GitHub.
Uso: python3 registrar.py '<json>'  onde json = {"precos":[...], "ida":[...], "alvo":4000 (opcional)}
"""
import json, sys, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
novo = json.loads(sys.argv[1])
d = json.load(open('data.json'))
chave = lambda r: (r.get('ts'), r.get('volta'))
vistos = {chave(r) for r in d['precos']}
d['precos'] += [r for r in novo.get('precos', []) if chave(r) not in vistos]
vi = {r.get('ts') for r in d['ida']}
d['ida'] += [r for r in novo.get('ida', []) if r.get('ts') not in vi]
if novo.get('alvo'): d['alvo'] = novo['alvo']
json.dump(d, open('data.json', 'w'), ensure_ascii=False, indent=0)
subprocess.run(['git', 'add', 'data.json'], check=True)
r = subprocess.run(['git', 'commit', '-m', 'Preços ' + str(novo.get('precos', [{}])[0].get('ts', ''))])
if r.returncode == 0:
    subprocess.run(['git', 'push', '-q'], check=True)
print('ok', len(d['precos']), 'preços')
