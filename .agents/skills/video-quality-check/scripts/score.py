import json
import sys
from pathlib import Path

WEIGHTS = dict(movement=25, parallax=20, realism=15, continuity=15, physics=10, light=10, sound=5)
CHECKS = ('forward_until_9s', 'one_take', 'stable_architecture', 'bridge_boat_finish', 'format_and_audio_ok')

def review(data):
    checks = data['checks']
    failed = [k for k in CHECKS if checks.get(k) is False]
    if failed:
        return dict(status='reject', failed=failed)
    missing = [k for k in CHECKS if checks.get(k) is not True]
    total = 0
    for key, weight in WEIGHTS.items():
        item = data['scores'].get(key, {})
        value = item.get('percent')
        evidence = item.get('evidence')
        if type(value) not in (float, int) or not 0 <= value <= 100 or not isinstance(evidence, str) or not evidence.strip():
            missing.append(key)
        else:
            total += value * weight
    if missing:
        return dict(status='pending', missing=missing)
    return dict(status='pass' if total >= 9000 else 'reject', score=total / 100)

if __name__ == '__main__':
    result = review(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig')))
    print(json.dumps(result))
    sys.exit({'pass': 0, 'reject': 1, 'pending': 2}[result['status']])

