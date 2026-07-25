import argparse, os, re, json
PATTERNS=[('adb shell',5,'Direct shell automation may fail if local/on-device ADB is restricted.'),('adb tcpip',4,'TCP mode is brittle; document wireless debugging pairing or host-side fallback.'),('scrcpy',3,'Screen/control tooling often hides ADB assumptions.'),('pm ',2,'Package manager calls should be wrapped with capability checks.'),('settings put',3,'Device setting mutation needs safer gating.')]
def scan_text(text,path):
    findings=[]
    for i,line in enumerate(text.splitlines(),1):
        low=line.lower()
        for pat,sev,msg in PATTERNS:
            if pat in low:
                findings.append({'file':path,'line':i,'pattern':pat,'severity':sev,'message':msg,'text':line.strip()})
    return findings
def iter_files(root):
    if os.path.isfile(root): yield root; return
    for dp,_,fs in os.walk(root):
        if any(x in dp for x in ['.git','node_modules','venv']): continue
        for f in fs:
            if f.lower().endswith(('.sh','.md','.txt','.yml','.yaml','.gradle','.py')): yield os.path.join(dp,f)
def main():
    ap=argparse.ArgumentParser(description='Audit Android ADB workflow readiness')
    ap.add_argument('path'); ap.add_argument('--json',action='store_true')
    a=ap.parse_args(); findings=[]
    for p in iter_files(a.path):
        try: findings+=scan_text(open(p,encoding='utf-8',errors='ignore').read(),p)
        except OSError: pass
    score=max(0,100-sum(f['severity']*7 for f in findings))
    out={'score':score,'findings':findings,'recommendations':['Wrap adb calls in capability probes','Add host-side fallback instructions','Avoid unattended adb tcpip in shared networks']}
    if a.json: print(json.dumps(out,indent=2))
    else:
        print(f'ADB readiness score: {score}/100')
        for f in findings: print(f"{f['file']}:{f['line']} [{f['pattern']}] {f['message']}")
        print('Recommendations:'); [print('- '+r) for r in out['recommendations']]
if __name__=='__main__': main()
