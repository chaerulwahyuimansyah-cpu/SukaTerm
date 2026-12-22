import argparse, pathlib, subprocess, re, sys
p=argparse.ArgumentParser(); p.add_argument('--ref', required=True, help='Verified upstream tag or commit'); p.add_argument('--output', default='SakuTerm'); a=p.parse_args()
root=pathlib.Path(a.output).resolve()
if root.exists(): sys.exit('Output already exists; choose another directory.')
subprocess.run(['git','clone','https://github.com/termux/termux-app.git',str(root)],check=True)
subprocess.run(['git','checkout','--detach',a.ref],cwd=root,check=True)
subprocess.run(['git','submodule','update','--init','--recursive'],cwd=root,check=True)
# Preserve application ID and runtime prefix for upstream package compatibility.
changed=[]
for f in (root/'app'/'src'/'main'/'res').glob('values*/strings.xml'):
    s=f.read_text(encoding='utf-8'); n=re.sub(r'(<string\s+name="(?:app_name|application_name)"[^>]*>)Termux(</string>)',r'\g<1>SakuTerm\2',s)
    if n!=s: f.write_text(n,encoding='utf-8'); changed.append(str(f.relative_to(root)))
if not changed: sys.exit('Branding resource not found; inspect AndroidManifest.xml and resources manually. Checkout preserved.')
(root/'SAKUTERM-UPSTREAM.txt').write_text(subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True),encoding='utf-8')
print('Changed:',*changed,sep='\n'); print('Open in Android Studio:',root)
