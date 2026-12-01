import json,glob,os,sys
f=max(glob.glob(f'act{sys.argv[1]}/.hyperframes/artifacts/checks/*.json'),key=os.path.getmtime); r=json.load(open(f))
seen=set()
def walk(o):
  if isinstance(o,dict):
    c=o.get('code')
    if o.get('severity') in('error','warning') and c not in ('film_silent','audio_file_without_element','first_frame_empty'):
      k=(c,o.get('sourceFile'),o.get('selector'))
      if k not in seen:
        seen.add(k); print(o.get('severity'),c,o.get('sourceFile'),o.get('selector'),o.get('time'),repr(o.get('text'))[:50],o.get('containerSelector') or '',o.get('ratio') or '')
    for v in o.values(): walk(v)
  elif isinstance(o,list):
    for v in o: walk(v)
walk(r)
