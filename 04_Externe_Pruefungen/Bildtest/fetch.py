import json,subprocess,concurrent.futures
items=json.load(open('yale.json'))['items'][3:48]
def fetch(x):
 f=x['label']['none'][0]
 u=x['thumbnail'][0]['id'].replace('!300,300','400,')
 subprocess.run(['curl','-fsSL','--retry','1','-o',f+'.jpg',u],check=True)
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(fetch,items))
