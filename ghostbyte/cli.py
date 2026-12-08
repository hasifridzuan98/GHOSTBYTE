import argparse, getpass, json
from .modules import MODULES

def main():
    p=argparse.ArgumentParser(description='GHOSTBYTE — Beyond the Visible')
    p.add_argument('module',choices=['modules',*MODULES]); p.add_argument('value',nargs='?')
    a=p.parse_args()
    if a.module=='modules': print('\n'.join(MODULES)); return
    if a.module=='ghostpass' and a.value is not None: p.error('Enter password at hidden prompt, not on command line')
    value=a.value if a.value is not None else (getpass.getpass('Password: ') if a.module=='ghostpass' else '' if a.module=='ghostaudit' else input('Input: '))
    try: print(json.dumps(MODULES[a.module](value),indent=2))
    except (ValueError,OSError) as e: p.exit(1,f'Error: {e}\n')
