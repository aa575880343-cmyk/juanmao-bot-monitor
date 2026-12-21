#!/usr/bin/env python3
import json, subprocess, datetime, pathlib
def fetch(name):
    out=subprocess.check_output(["curl","-fsSL","--retry","4","--retry-delay","3",f"https://api.battle.training/api/bots/{name}"],timeout=120)
    return json.loads(out)
def active(d):
    vs=[v for v in d.get("versions",[]) if v.get("active")]
    return vs[0] if vs else (d["versions"][-1] if d.get("versions") else {})
d=fetch("juanmao-striker"); v=active(d)
s=fetch("house-starter"); sv=active(s)
snap={"time":datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds"),
"bot":"juanmao-striker","version":v.get("label"),"sets":v.get("games"),"wins":v.get("wins"),
"losses":v.get("losses"),"draws":v.get("draws"),"rating":v.get("rating"),"rd":v.get("rd"),
"house_starter_rating":sv.get("rating"),"health":v.get("health"),"active":v.get("active"),"smoke_ok":v.get("smoke_ok")}
pathlib.Path("data").mkdir(exist_ok=True)
with open("data/ranked-monitor.jsonl","a") as f: f.write(json.dumps(snap,ensure_ascii=False)+"\n")
print(json.dumps(snap,ensure_ascii=False))
