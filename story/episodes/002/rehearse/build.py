"""Make each numbered art and motion sheet from the reader's album. Never overwrite a take."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent
cards = (root.parents[2] / 'book/characters.md').read_text().splitlines()
nir, q4 = [next(s[1:-1] for s in cards if s.startswith('"' + name + ':')) for name in ('NIR', 'Q4')]
partner = ('NIR’S GIRLFRIEND: an adult woman with long wavy dark brown hair and green eyes. '
           'Intelligent, curious, at ease, warmly expressive. A small violet scarf and a cream top. '
           'Preserve the same face, hair and scarf at the end as in the gallery.')
bee = ('WORKER BEE: a compact home computer on short legs with a round amber eye, two translucent wings and yellow and black stripes. '
       'QUEEN BEE: a taller slim server on two legs with one violet eye, glass wings, yellow and black stripes and a small gold crown.')
date = ('YOUNG MAN: an original fictional man in his twenties with curly black hair, a small dimple in his chin, heavy dark eyebrows and a blue shirt. '
        'DATE: an original fictional woman in her twenties with a dark auburn bob and a green blouse. No actor likenesses.')
cast = [(date,q4),(nir,partner,q4),(nir,),(nir,q4),(nir,q4,bee),(),(nir,),(nir,q4),(),(nir,q4),(nir,q4),(date,q4),(nir,partner)]
style = ('Full-colour Franco-Belgian adventure album, fine clean black outlines of even weight, flat bright colours on the characters, expressive faces, natural adult proportions. '
         'Detailed painted anime environments, layered depth, cinematic light. No caricature or oversized heads. '
         'Follow the scene’s actual location. Keep any supplied character references consistent, but never copy an earlier layout.')
placement = [
    'Title across the top, series name above it and episode below. Q4 speaks from the centre panel. No page number.',
    'The inset takes only the upper left quarter. It shows the real anniversary surprise: joystick and a glowing computer world, not an actual aircraft. Q4 at left offers the daisy, Nir at right answers. Put BOTH balloons in the inset, tails to the correct speaker. Main picture: later, in his imagination, the painting and the bench. Keep the gallery completely silent. No picture of the robot in the gallery. Use warm ivory, ultramarine and water green. The joke must read before we discover where Nir is looking.',
    'First caption above the vine, second beside the berry. No joke, no robot. Let the diagonal of the vine lead down to his sleepless face.',
    'Read Nir, Q4, Nir from upper left to lower right. Show the little robot’s eye barely open. No writing on the pages.',
    'Place the opening strip above the windows. Q4 left, Nir right. Put the Go caption only inside its inset.',
    'Give the first two captions separate strips over the first two views, last caption beside the fly. Use warm light on the hand, cool light on the observers.',
    'Three equal name plates, chronological left to right. One still sober balloon pointing at Nir. Keep this a historical editorial illustration, no depictions of named individuals.',
    'Q4 speaks at the game table, Nir replies beside the family scene. Match the table edge exactly across the transition. The grandmother is a fictional adult, not a portrait.',
    'The question is an editorial quotation from the narrator off frame. Use a white rectangular narration box marked by placement, no tail to a medicine. No extra labels on the arrows.',
    'Put the first caption over the globes. Q4 left at the computer, Nir right with the sheet. Two lines for the long title.',
    'First balloon points to Nir. Remaining words are captions retelling the gist of the answer, not a quotation from the father. Keep the father off camera.',
    'The spy fantasy is the young man himself, no famous character or actor. Date at left, Q4 low in the centre, young man at right whispering down to Q4. Let the eye read the three balloons in that order.',
    'Plain opaque dark lenses and realistic face sizes. The black leather jacket and sunglasses override the usual outerwear for this scene. Include a short shotgun as a secondary movie prop only. Both balloons in the open sky lead to Nir. No captions, no reflection trick. Leave clear air around her hand on his chest.'
]
motion = [
    'Follow the brass curve of the handle as his hand hesitates and finally opens the door. End on one water lily in a glass.',
    'Gallery only, no inset. Start in the embrace. Still looking at the lily, she gives his hand a little squeeze and settles closer. He gently squeezes back, his eyes on her. Hold their smiles and joined hands for two seconds. No talking or movement in the painting.',
    'A patch of blue light moves across the bedroom ceiling. Ease towards the strawberry. The leaf trembles. Leave the fruit still in reach.',
    'Nir turns the alarm clock to face Q4. One amber eye opens a fraction. The robot pulls the bag one inch higher. Hold.',
    'A page glides towards one lit window, turns edge-on and reveals a chessboard. A Worker proudly lifts the knight. End on the Queen comparing the options.',
    'Animate only the hand, the wet sink and the fly. Paper slips underneath the insect and lifts. Pause. The fly leaves the frame. No other action.',
    'Start with a single booklet on pale pavement. Wind stirs one corner and it settles. Move back to reveal the tiny scale of the booklet. No people enter.',
    'Track sideways along the tabletop family scene. The candle passes quickly across the frame, Grandma slowly, the tree hardly at all. Finish at the side with six reflections visibly separated.',
    'Follow the finger back from the second box, across the symptom, towards the first. Shift focus to the open article. Never animate a patient or a treatment effect.',
    'The three transparent globes turn in lockstep. Slow to a stop with one country vertically aligned across all three. Rack focus onto the paper in Nir’s hand.',
    'As the older hand turns the monitor aside, Nir lowers his hands and listens. Behind him Q4 silently rolls up the enormous graph. Never reveal the father’s face.',
    'Start on the young man at the restaurant, no spy insert. His date raises one eyebrow. Tilt down to the open bag; the small robot looks up in alarm. Keep the four phone bars stable.',
    'A single eye-level locked-off wide shot of the stationary motorcycle. Her scarf stirs in a breeze. Her arms tighten very slightly around him. He answers with a gentle squeeze of her hand over his heart, holding our gaze. Neither rides away. No inserts, lens imagery or new objects. End on two seconds of perfect stillness.'
]


def render():
    scenes = re.split(r'^## (\d\d)\. (.+)$', (root/'README.md').read_text(), flags=re.M)
    assert scenes[1::3] == [f'{n:02}' for n in range(13)]
    for i, (num,title,body) in enumerate(zip(scenes[1::3], scenes[2::3], scenes[3::3])):
        blocks = body.strip().split('\n\n')
        assert blocks[1].startswith('**Picture:** ')
        frame = blocks[1].removeprefix('**Picture:** ')
        people = list(cast[i])
        if nir in people:
            people.append('Nir has green eyes.' if i == 1 else 'Nir has green eyes. In the motorcycle scene his eyes are covered.')
        lines = [f'Yellow title strip: "{title.upper()}"']
        if i:
            lines.insert(0, f'Small round white number badge: "{i}"')
        for b in blocks[2:]:
            entry = re.fullmatch(r'\*\*(.+?):\*\* (.+)', b)
            if not entry:
                break
            who,words = entry.groups()
            if who not in ('Caption','Masthead'):
                assert len(words.split()) <= 12
                who = 'Narration box' if i == 8 else f'Balloon, tail only to {who}'
            lines.append(f'{who}: "{words}"')
        if nir in people:
            lines.append('On the T-shirt only if visible: "IDF"')
        legend = '\n'.join(f'{k}. {s}' for k,s in enumerate(lines,1))
        head = 'Draw ONE finished landscape comic illustration, 1536 by 1024, aspect ratio 3:2. Thin white gutters only between distinct views. Yellow title strip, legible black capitals, white speech balloons and yellow caption boxes.'
        yield f'art-{num}.txt', '\n\n'.join([head,style,*people,frame,placement[i], 'Exact lettering, in reading order. No other text, logos or signature.\n'+legend])
        clean = 'Create one six-second 16:9 comic shot at 24 fps. A single continuous view. Use the following art direction for the setting, then animate ONLY the detail specified in MOTION. No lettering except visible shirt print, no dialogue, borders, balloons, cuts or face changes.'
        if i == 1:
            gallery = frame.split('The big picture is the answer: ', 1)[1]
            frame = gallery[0].upper() + gallery[1:]
            people.remove(q4)
        yield f'video-{num}.txt', '\n\n'.join([clean,style,*people,frame,'MOTION: '+motion[i]])


if __name__ == '__main__':
    folder = root/'prompts'
    outputs = dict(render())
    if sys.argv[1:] == ['--create']:
        folder.mkdir(exist_ok=False)
        for name,text in outputs.items():
            (folder/name).write_text(text+'\n')
    for name,text in outputs.items():
        assert (folder/name).read_text().strip() == text, name
    print(len(outputs), 'sheets checked against the illustrated script')
