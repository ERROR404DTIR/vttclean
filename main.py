#!/usr/bin/env python3
"""Normalize WebVTT subtitles, remove styling tags and NOTE blocks, and preserve cue timing and text."""
import argparse,sys
import re

def process(text):
 text=text.replace('\r\n','\n').replace('\r','\n')
 text=re.sub(r'(?ms)^NOTE(?: .*?)?\n.*?(?=\n\n|\Z)','',text)
 text=re.sub(r'<[^>]+>','',text)
 text=re.sub(r'(?m)^\s*\n{3,}','\n\n',text)
 lines=[]
 for line in text.splitlines():
  m=re.match(r'\s*(\d{2}:\d{2}:\d{2})[,.](\d{3})\s+-->\s+(\d{2}:\d{2}:\d{2})[,.](\d{3})(.*)',line)
  if m: line=f'{m[1]}.{m[2]} --> {m[3]}.{m[4]}{m[5]}'
  lines.append(line.rstrip())
 return '\n'.join(lines).strip()+'\n'

def main():
 ap=argparse.ArgumentParser(description="Normalize WebVTT subtitles, remove styling tags and NOTE blocks, and preserve cue timing and text."); ap.add_argument('file',nargs='?');  a=ap.parse_args()
 try:
  data=open(a.file,encoding='utf-8').read() if a.file else sys.stdin.read()
  result=process(data); sys.stdout.write(result)
 except (OSError,ValueError,ET.ParseError if 'ET' in globals() else ValueError) as e:
  print(f'error: {e}',file=sys.stderr); return 2
 return 0
if __name__=='__main__': raise SystemExit(main())
