import re, argparse, sys

def process(text):
 text=text.replace('\r\n','\n').replace('\r','\n')
 text=re.sub(r'(?ms)^NOTE(?: .*?)?\n.*?(?=\n\n|\Z)','',text)
 text=re.sub(r'<[^>]+>','',text)
 text=re.sub(r'(?m)^\s*\n{3,}','\n\n',text)
 return '\n'.join(x.rstrip() for x in text.splitlines()).strip()+'\n'
def main():
 ap=argparse.ArgumentParser(description='Clean WebVTT files'); ap.add_argument('file'); a=ap.parse_args()
 try:
  src=open(a.file,encoding='utf-8').read(); open(a.file, 'w', encoding='utf-8').write(process(src))
 except OSError as e: print(f'error: {e}',file=sys.stderr); return 2
 return 0
if __name__=='__main__': raise SystemExit(main())
