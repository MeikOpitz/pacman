exec(open('eintraege.py').read().split('def sim')[0])
import zipfile,json,unicodedata
D=Path(sys.argv[1])/'daten'
latin=Path(sys.argv[2])
def words(s):
 s=unicodedata.normalize("NFC",s.lower())
 return s.translate({ord(c):" " for c in set(s) if unicodedata.category(c)[0] not in "LM"}).split()
def docs():
 for file in ['meaningful','gibberish_transcriptions']:
  z=zipfile.ZipFile(Path(sys.argv[3])/(file+'.zip'))
  for n in z.namelist():
   if n.endswith('sources.txt'): continue
   s=z.read(n).decode('utf8','replace')
   yield Path(n).stem,words(s)
def samples():
 for lang in 'AB':
  p={};Z=defaultdict(list);T=defaultdict(list)
  for row in (D/'ZL3b.txt').read_text('latin1').splitlines():
   if re.match(r'<f\w+>',row): ok='$L='+lang+' ' in row
   m=re.match(r'<(f\w+)\.\d+,.P\d*>\s+(.*)',row)
   if not m or not ok:continue
   f,s=m.groups();s=re.sub('<[^>]*>','',s);s=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',s)
   Z[f]+=[w for w in re.sub('[{},]','',s).split('.') if re.fullmatch('[a-z]+',w)]
  for f,g,t,l in json.load(open(D/'takahashi_lines.json')):
   if g==lang:T[f]+=[w for w in l if w]
  yield 'ZL'+lang,Z
  yield 'Tak'+lang,T
