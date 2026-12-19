import time, json, urllib.request
from pathlib import Path

WS = Path(r'.octop-dev/agents/CompetitorAnalysisV2')

def alive():
    try:
        urllib.request.urlopen('http://127.0.0.1:8088/', timeout=5)
        return True
    except Exception:
        return False

while True:
    chs = sorted((WS / 'chapters').glob('*.md'))
    gs = {}
    gsf = WS / 'gate_state.json'
    if gsf.is_file():
        try:
            gs = json.loads(gsf.read_text(encoding='utf-8')).get('chapters', {})
        except ValueError:
            pass
    dep = sum(1 for st in gs.values() if any(f.get('check') == 'table_depletion' for f in st.get('findings', [])))
    alive_flag = 'UP' if alive() else 'DOWN'
    status = f"backend={alive_flag} chapters={len(chs)} clean={sum(1 for s in gs.values() if s.get('status')=='clean')} dep_bills={dep}"
    Path('round31_watchdog.status').write_text(status + '\n', encoding='utf-8')
    print(time.strftime('%H:%M:%S'), status, flush=True)
    time.sleep(120)
