import glob,importlib.util,os,sys,json
sys.path.insert(0,'.')
units={}
for f in sorted(glob.glob('units/*.py')):
    spec=importlib.util.spec_from_file_location(os.path.basename(f)[:-3],f);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    batch=[]
    if hasattr(m,'UNIT'): batch.append(m.UNIT)
    if hasattr(m,'UNITS'): batch.extend(m.UNITS)
    for u in batch: units[int(u['no'])]=u
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for n in range(lo,hi+1):
    u=units[n]
    print('### Unit %d | %s'%(n,u['title']))
    for i,g in enumerate(u['grammar'],1):
        print('g%d) %s :: %s'%(i,g['key'],g.get('tag','')))
        print('   sum: '+g.get('sum',''))
        for en,ch,ko in g['ex'][:2]:
            print('   - %s | %s | %s'%(en,ch,ko))
    print('   qs: '+' / '.join(q[3][:60] for q in u['questions']))
    print()
