from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from PIL import Image, ImageDraw

from . import bench, gates, hall, plates, replay, studio, workbook


class Production(unittest.TestCase):
    def test_real_day(self):
        items = studio.day_entries('2026-12-14')
        self.assertTrue(any('Calls: 533' in x for x in items))
        self.assertFalse(any('Registration fee paid' in x for x in items))
        draft = '## Interview\n1. First?\nPending Nir\'s answer.\n'+''.join(f'{i}. Q?\nPass\n' for i in range(2,9))
        with self.assertRaisesRegex(ValueError, 'question 1'):
            studio.interview(draft)

    def test_dated_packet(self):
        real = studio.text
        def read(name):
            if name == 'story/log/2026-12-14.md':
                return '2026-12-14\n## Interview\n'+''.join(f'{i}. Q?\nPass\n' for i in range(1,9))
            if name.endswith('002/script.txt'):
                return 'Synthetic last scene'
            return real(name)
        with patch.object(studio, 'text', read):
            result = studio.comic('2026-12-14', 3, 2, [1], [1])
        self.assertIn('Synthetic last scene', result)
        self.assertIn(studio.old.card('NIR'), result)
        self.assertLessEqual(len(result), 12000)

    def test_no_fake_tool_or_oversize(self):
        with self.assertRaises(ValueError):
            studio.followup(['SONG'], [], {})
        with self.assertRaises(ValueError):
            studio.cap('comic', 'x'*12000)
        self.assertIn('DEVLOG', studio.followup(['DEVLOG'], [], {}))

    def test_archive(self):
        style = studio.text('story/book/style.md').splitlines()[2]
        data = {'TITLE':'Proof', 'SCRIPT':'Synthetic exercise', 'IMAGE PROMPT 1':
                '```text\n'+style+'\n'+studio.old.card('Q4')+'\n```', 'SO FAR':'Begin.',
                'POST':'Practice.', 'NEW MATERIAL':'None.', 'NOTES FOR THE SIDE DISH':'A\nB\nC'}
        raw = ''.join(f'=== {k} ===\n{v}\n' for k,v in data.items()).replace('\n','\r\n').encode()
        with TemporaryDirectory() as d:
            folder = Path(d)/'take'
            studio.archive(raw, [['Q4']], folder)
            self.assertEqual(raw, (folder/'answer.md').read_bytes())
            self.assertIn('amber eye', (folder/'prompt-01.txt').read_text())
            with self.assertRaises(FileExistsError):
                studio.archive(raw, [['Q4']], folder)
            with self.assertRaises(ValueError):
                studio.inspect_comic(raw.decode(), [['NIR']])

    def test_crop_and_refusal(self):
        img = Image.new('RGB', (120,160), 'white')
        rects = [(0,0,120,48),(0,53,55,102),(60,53,120,102),(0,110,70,160),(75,110,120,160)]
        for box in rects:
            img.paste('navy', box)
        self.assertEqual(plates.detect(img,[1,2,2]), rects)
        ImageDraw.Draw(img).line((40,42,40,57), fill='black', width=5)
        with self.assertRaises(ValueError):
            plates.detect(img,[1,2,2])

    def test_shots(self):
        shot = dict(ms=5000, source='art', mode='still', lettered=True, voice=[[500,2800,'Q4','Hello']])
        self.assertEqual(plates.timeline([shot]*12)[-1][2], 60000)
        with self.assertRaises(ValueError):
            plates.timeline([dict(shot, mode='generated')], 5000)


class Engineering(unittest.TestCase):
    def test_real_audit(self):
        rows = bench.audit()
        self.assertEqual(sum(r[2] for r in rows), 240)
        self.assertEqual(sum(not bench.under_limit(c,t) for _,_,t,c in rows), 4)
        self.assertFalse(bench.under_limit(1,5))
        self.assertTrue(bench.under_limit(1,6))

    def test_order(self):
        names = {'p1':'Dana','p4':'Tom'}
        self.assertEqual(bench.last_named('Tom, what about Dana?', names), 'p1')
        self.assertEqual(bench.last_named('Dana, what about Tom?', names), 'p4')
        self.assertIsNone(bench.last_named('Tomorrow?', names))

    def test_contended_budget(self):
        guard = bench.Allowance(100,1000)
        with ThreadPoolExecutor(8) as pool:
            tickets = list(filter(None, pool.map(guard.reserve, [300]*30)))
        self.assertEqual(len(tickets), 3)
        guard.settle(tickets[0],100)
        self.assertIsNotNone(guard.reserve(300))
        with self.assertRaises(ValueError):
            guard.settle(tickets[1],301)
        self.assertIsNone(guard.reserve(1))

    def test_inputs_and_scope(self):
        a = bench.job_key('demo','prompt',{},['a'])
        b = bench.job_key('demo','prompt',{},['b'])
        self.assertEqual(bench.desk_state(b,complete_hash=a),'Draft')
        self.assertEqual(bench.destinations(['http://localhost:1','http://[::1]:2','https://api.example:443/path']), ['api.example'])
        p = dict(id='p2',name='Dana',role='boss',hides='CANARY')
        result = bench.scope('p1',[p],{'p1':{},'p2':p},'listen',[dict(name='Dana',says='Hi',notes='CANARY')])
        self.assertNotIn('CANARY', str(result))

    def test_listener(self):
        self.assertEqual(list(replay.split_frames([1]*3+[0]*6+[1]*4)),[(9,13)])
        self.assertEqual(list(replay.split_frames([1]*125)),[(0,120),(120,125)])
        self.assertEqual(list(replay.split_frames([1]*4+[0]*5+[1]*5+[0]*6)),[(0,14)])
        self.assertTrue(replay.accept_pcm('session','phone',bytes(3200)))
        self.assertFalse(replay.accept_pcm('paused','phone',bytes(3200)))
        self.assertFalse(replay.accept_pcm('session','phone',bytes(3199)))

    def test_ranking(self):
        v = replay.pool([[3,4],[99,99]], [1,0])
        self.assertEqual(v,(.6,.8))
        index = [('a',v), ('a',v), ('b',(0,1)), (None,(1,0))]
        self.assertEqual(replay.nearest([v],index),('a',['a','b']))
        self.assertEqual(replay.nearest([(1,0)],index),(None,['a','b']))
        self.assertIsNone(replay.nearest([v,(1,0)],index)[0])

    def test_epoch_and_fallback(self):
        s = replay.Session(bench.sample())
        s.start()
        m = s.sheet['moments'][0]
        old, _ = s.hear('one',m)
        s.end()
        self.assertFalse(s.recent or s.snapshot())
        s.start()
        new, _ = s.hear('two')
        self.assertFalse(s.finish(old,m))
        self.assertEqual(s.finish(new,None)[0]['kind'],'last_resort')
        t, _ = s.hear('three',m)
        self.assertFalse(s.finish(t,{}))
        self.assertEqual(s.snapshot()[-1]['kind'],'instant')
        ticket, _ = s.hear('four')
        s.pause()
        s.resume()
        self.assertFalse(s.finish(ticket,m))

    def test_phone(self):
        s = replay.Session(bench.sample())
        s.start()
        d = replay.Display(s.keys)
        a,b = s.sheet['moments'][:2]
        t, frames = s.hear('first',a)
        d.accept(s.finish(t,b)[0])
        for f in frames:
            d.accept(f)
        self.assertEqual(d.choices()[0][1], b['lines'][b['best']])
        self.assertIsNone(replay.whisper(d,'speaker',100))
        key, _ = replay.whisper(d,'wired_headset',100)
        self.assertEqual(replay.whisper(d,'wired_headset',5100,key)[1], d.choices()[1])
        self.assertEqual(replay.whisper(d,'wired_headset',5101,key)[1], d.choices()[0])
        d.accept({'type':'pending','n':2})
        self.assertFalse(d.choices())
        d.accept(s.end())
        d.accept(frames[1])
        self.assertFalse(d.choices() or d.heard)

    def test_clock(self):
        day = date(2026,12,15)
        history = {day-timedelta(days=i):set(range(12)) for i in range(14)}
        self.assertEqual(hall.clock(history, day)['continuous'], 12)
        history[day] = set(range(1,13))
        self.assertEqual(hall.clock(history, day)['earliest_calendar_check'], day+timedelta(days=13))
        del history[day-timedelta(days=3)]
        self.assertEqual(hall.clock(history, day)['continuous'],0)

    def test_public_exercise(self):
        items = [dict(task=bench.digest(t), proposal='Rotate') for t in gates.public_trial()]
        out = gates.collate(items[1:]+[items[1],dict(items[2],proposal='Alternate')])
        self.assertEqual((len(out['ready']),out['missing'],out['conflict']),(10,[1],[3]))

    def test_release(self):
        with TemporaryDirectory() as d:
            p = Path(d)/'demo'
            p.write_bytes(b'A')
            a = gates.inventory(Path(d),['demo'])
            p.write_bytes(b'B')
            b = gates.inventory(Path(d),['demo'])
            self.assertEqual(gates.change_plan(a,b)['replace'],['demo'])
            self.assertFalse(gates.change_plan(b,b)['replace'])
        self.assertEqual(hall.release_blockers({'hardware':'untested'},['hardware']), ['hardware'])

    def test_clocks(self):
        row = dict(id=1,end=0,sealed=600,text=810,instant=820,outcome='refined',refined=1900)
        counts, times = gates.timing([row,dict(id=2,end=2000,sealed=2600,text=2900,outcome='failed')])
        self.assertEqual(counts['failed'],1)
        self.assertEqual(times['refined'][95],1900)
        with self.assertRaises(ValueError):
            gates.timing([dict(row,sealed=999)])

    def test_workbook(self):
        rows = workbook.cases()
        self.assertEqual(len(rows),51)
        self.assertTrue(all(len(r['choices']) == 4 for r in rows))
        self.assertEqual(rows[37]['id'],'m0038')
        self.assertIn('internal',rows[37]['second'])
