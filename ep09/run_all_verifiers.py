import pathlib, subprocess, sys
root = pathlib.Path(__file__).resolve().parent
verifiers = sorted(root.glob('verify_step_*.py'))
for vp in verifiers:
    idx = vp.stem.split('_')[-1]
    out_p = root / f'step_{idx}_verified_output.txt'
    res = subprocess.run([sys.executable, str(vp)], input=out_p.read_text(encoding='utf-8'), text=True, check=False)
    if res.returncode != 0:
        raise SystemExit(f'{vp.name} failed')
print(f'Verified {len(verifiers)} steps OK')
