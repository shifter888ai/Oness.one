#!/usr/bin/env python3
from __future__ import annotations
import codecs, csv, posixpath, re, subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/"indexes"/"generated"
LANGS=("english","chinese","japanese","french")

class X(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True)
  self.title=[]; self.in_title=False; self.desc=""; self.hs=[]; self.hl=None; self.ht=[]
  self.text=[]; self.links=[]; self.media=[]; self.frames=[]; self.a=None; self.script=0; self.style=0
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=="title": self.in_title=True
  if t=="script": self.script+=1
  if t=="style": self.style+=1
  if t=="meta" and a.get("name","").lower() in ("description","dc.description"): self.desc=a.get("content","")
  if re.fullmatch(r"h[1-6]",t): self.hl=int(t[1]); self.ht=[]
  if t=="a": self.a={"href":a.get("href",""),"label":""}
  if t in ("img","input","source") and a.get("src"): self.media.append((a["src"],a.get("alt",a.get("type","")),t))
  if t in ("frame","iframe") and a.get("src"): self.frames.append(a["src"])
 def handle_endtag(self,t):
  if t=="title": self.in_title=False
  if t=="script" and self.script: self.script-=1
  if t=="style" and self.style: self.style-=1
  if t=="a" and self.a is not None: self.links.append((self.a["href"],self.a["label"].strip())); self.a=None
  if re.fullmatch(r"h[1-6]",t) and self.hl is not None:
   v=" ".join(" ".join(self.ht).split())
   if v: self.hs.append((self.hl,v))
   self.hl=None; self.ht=[]
 def handle_data(self,d):
  s=" ".join(d.split())
  if not s:return
  if self.in_title:self.title.append(s)
  if self.hl is not None:self.ht.append(s)
  if self.a is not None:self.a["label"]+=" "+s
  if not self.script and not self.style:self.text.append(s)

def decode_html(raw):
 head=raw[:8192]
 m=re.search(br'<meta[^>]+charset\s*=\s*["\\\']?([A-Za-z0-9._-]+)',head,re.I)
 declared=m.group(1).decode("ascii","ignore") if m else ""
 for name in (declared,"utf-8","gb18030","big5","shift_jis","cp1252"):
  if not name: continue
  try:
   enc=codecs.lookup(name).name
   return raw.decode(enc),enc
  except (LookupError,UnicodeDecodeError): pass
 return raw.decode("utf-8","replace"),"utf-8-replacement"

def lang(p):
 x=p.split("/",1)[0]
 return x if x in LANGS else "shared"

def resolve(src,href):
 if not href:return ""
 u=urlsplit(href)
 if u.scheme or u.netloc or href.startswith(("#","mailto:","javascript:","data:")):return ""
 raw=unquote(u.path).replace("\\\\","/")
 if not raw:return src
 return raw.lstrip("/") if raw.startswith("/") else posixpath.normpath(posixpath.join(posixpath.dirname(src),raw))

def exists_target(target):
 p=ROOT/target
 return p.exists() or (p/"index.htm").exists() or (p/"index.html").exists()

def main():
 OUT.mkdir(parents=True,exist_ok=True)
 pages=[]; links=[]; media=[]; missing=[]
 tracked=subprocess.check_output(["git","ls-files","-z"],cwd=ROOT).decode("utf-8","replace").split(chr(0))
 for rel in sorted(p for p in tracked if p.lower().endswith((".htm",".html"))):
  p=ROOT/rel
  try: raw=p.read_bytes()
  except OSError: continue
  decoded,encoding=decode_html(raw)
  x=X()
  try:x.feed(decoded)
  except Exception:pass
  sha=subprocess.check_output(["git","hash-object",str(p)],cwd=ROOT,text=True).strip()
  pages.append([rel,lang(rel),encoding,sha,len(raw)," ".join(x.title).strip(),x.desc,
   " | ".join("H%d: %s"%(n,t) for n,t in x.hs[:12])," ".join(x.text)[:500],
   len(x.links),len(x.media),"; ".join(x.frames)])
  for href,label in x.links:
   target=resolve(rel,href); u=urlsplit(href); external=bool(u.scheme or u.netloc); status=""
   if target and not target.startswith(".."):
    status="yes" if exists_target(target) else "no"
    if status=="no": missing.append([rel,href,label,target])
   links.append([rel,sha,href,label,"external" if external else ("local" if target else "fragment-or-empty"),target,status])
  for src,alt,tag in x.media:
   target=resolve(rel,src); status="yes" if target and (ROOT/target).exists() else ("no" if target else "")
   media.append([rel,sha,src,alt,tag,target,status])
 def write(name,header,rows):
  with (OUT/name).open("w",newline="",encoding="utf-8-sig") as f:
   w=csv.writer(f); w.writerow(header); w.writerows(rows)
 write("page-catalogue.csv",["path","language","detected_encoding","git_blob_sha","bytes","title","meta_description","headings","text_preview","link_count","media_count","frame_sources"],pages)
 write("link-inventory.csv",["source_path","source_blob_sha","href","visible_label","link_type","resolved_path","target_exists"],links)
 write("media-relationships.csv",["source_path","source_blob_sha","src","alt_or_type","element","resolved_path","target_exists"],media)
 write("missing-local-targets.csv",["source_path","href","visible_label","resolved_path"],missing)
 summary=["# Generated HTML and Resource Index","","Generated from tracked HTML files. Original source files are read-only inputs.","",
  "- HTML/HTM pages parsed: **%d**"%len(pages),"- Anchor references: **%d**"%len(links),
  "- Image/media references: **%d**"%len(media),"- Unresolved local link targets: **%d**"%len(missing),"",
  "Outputs: page-catalogue.csv, link-inventory.csv, media-relationships.csv, missing-local-targets.csv.","",
  "Declared legacy character encodings are used when available, with fallback decoders for older files.",
  "Unresolved targets may include missing, case-mismatched, encoded, or intentionally external resources and require review.",
  "Structural extraction only; not semantic validation, factual verification, OCR, rights review or external URL availability.",""]
 (OUT/"README.md").write_text(chr(10).join(summary),encoding="utf-8")
 print("pages=%d links=%d media=%d missing_local=%d"%(len(pages),len(links),len(media),len(missing)))
if __name__=="__main__":main()
