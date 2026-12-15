"""Paper trials: local timing, release inventory and public-sample collation."""
from collections import defaultdict
from math import ceil, isfinite
from hashlib import sha256
from pathlib import Path

from .bench import digest


def distribution(times):
    values = sorted(times)
    if not values or any(not isfinite(n) or n < 0 for n in values):
        raise ValueError('Need nonnegative measured times')
    return {p: values[ceil(p*len(values)/100)-1] for p in (50, 95, 100)}


def timing(records):
    # Only ids, clocks, and categories; no dialogue required.
    groups = defaultdict(list)
    counts = defaultdict(int)
    seen = set()
    for r in records:
        if r['id'] in seen:
            raise ValueError('Duplicate timing')
        seen.add(r['id'])
        if r['outcome'] not in ('refined', 'fallback', 'instant_only', 'superseded', 'failed'):
            raise ValueError('Unknown outcome')
        counts[r['outcome']] += 1
        stamps = [r['end'], r['sealed'], r['text']]
        if r.get('instant') is not None:
            stamps.append(r['instant'])
            groups['instant'].append(r['instant']-r['end'])
        if r['outcome'] == 'refined':
            stamps.append(r['refined'])
            groups['refined'].append(r['refined']-r['end'])
        elif r.get('refined') is not None:
            raise ValueError('Obsolete result counted as displayed')
        if any(not isfinite(v) for v in stamps) or sorted(stamps) != stamps:
            raise ValueError('Inconsistent clocks')
        groups['listener'].append(r['sealed']-r['end'])
        groups['recognizer'].append(r['text']-r['sealed'])
    return dict(counts), {key: distribution(values) for key, values in groups.items()}


def inventory(folder, names):
    result = {}
    for name in names:
        if Path(name).name != name or name in ('', '.', '..') or name in result:
            raise ValueError('Need unique flat release names')
        path = folder / name
        if path.is_symlink() or not path.is_file() or not path.stat().st_size:
            raise ValueError(f'Missing or empty artifact: {name}')
        h = sha256()
        with path.open('rb') as f:
            for block in iter(lambda: f.read(1024*1024), b''):
                h.update(block)
        result[name] = h.hexdigest()
    return result


def change_plan(before, after):
    return {state: sorted(names) for state, names in [
        ('add', after.keys()-before.keys()), ('remove_for_review', before.keys()-after.keys()),
        ('replace', {k for k in after.keys() & before.keys() if after[k] != before[k]})]}


def public_trial():
    # Fixed invented material, no event path or arbitrary user data accepted.
    return [{'slot': slot, 'exercise': 'public-library-club', 'round': 1,
             'question': 'How can a fictional reading club share one room?',
             'constraint': problem} for slot, problem in enumerate((
                 'two simultaneous groups', 'one absent organizer', 'shorter opening hours',
                 'quiet reading requested', 'a late arrival', 'a broken projector',
                 'an early closing time', 'a waiting list', 'one large class',
                 'a remote reader', 'a second language', 'no printer'), 1)]


def collate(results):
    plan = {digest(t): t['slot'] for t in public_trial()}
    accepted, conflicts = {}, set()
    for row in results:
        slot = plan[row['task']]
        if set(row) != {'task', 'proposal'} or not isinstance(row['proposal'], str) or not row['proposal'].strip():
            raise ValueError('Invalid public exercise return')
        if slot in accepted and accepted[slot] != row['proposal']:
            conflicts.add(slot)
        accepted[slot] = row['proposal']
    missing = set(plan.values()) - accepted.keys()
    return {'ready': [(k, accepted[k]) for k in sorted(accepted.keys()-conflicts)],
            'missing': sorted(missing), 'conflict': sorted(conflicts)}
