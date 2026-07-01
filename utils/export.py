import json,os
def export_json(d,p):
 os.makedirs(os.path.dirname(p),exist_ok=True)
 json.dump(d,open(p,"w"),indent=2)