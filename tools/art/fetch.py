import json,os,sys,urllib.request,concurrent.futures as cf
root=sys.argv[1]; kind=sys.argv[2]; names=sys.argv[3:]
def get(u,p):
    if os.path.exists(p) and os.path.getsize(p)>0: return
    os.makedirs(os.path.dirname(p),exist_ok=True)
    r=urllib.request.Request(u,headers={'User-Agent':'asset-fetch/1.0'})
    for i in range(4):
        try:
            b=urllib.request.urlopen(r,timeout=90).read(); open(p,'wb').write(b); return
        except Exception as e: err=e
    print('FAIL',u,err)
jobs=[]
def files(n):
    r=urllib.request.Request('https://api.polyhaven.com/files/'+n,headers={'User-Agent':'asset-fetch/1.0'})
    try: return n,json.load(urllib.request.urlopen(r,timeout=60))
    except Exception as e: print('NOFILES',n,e); return n,{}
with cf.ThreadPoolExecutor(12) as ex:
    for n,f in ex.map(files,names):
        if kind=='model':
            if 'gltf' not in f: print('NOGLTF',n,list(f)); continue
            g=f['gltf']['1k']['gltf']; jobs.append((g['url'],f'{root}/models/{n}/{n}.gltf'))
            for rel,i in g['include'].items(): jobs.append((i['url'],f'{root}/models/{n}/{rel}'))
        else:
            for m,o in (('Diffuse','diff'),('nor_gl','nor'),('arm','arm'),('Rough','rough')):
                if m in f and '1k' in f[m]: jobs.append((f[m]['1k']['jpg']['url'],f'{root}/tex/{n}_{o}.jpg'))
    list(ex.map(lambda j:get(*j),jobs))
print(len(jobs),'files')
