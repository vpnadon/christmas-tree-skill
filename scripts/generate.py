import argparse
import base64
import json
import re
import webbrowser
from pathlib import Path

themes = {
    'classic': ['#176b45','#ffd700','#071426','#e63946'],
    'ice': ['#358497','#baefff','#081731','#779cff'],
    'rose': ['#ac5479','#ffdcab','#240f2b','#ff95bd']
}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('output', type=Path)
    p.add_argument('--theme', choices=themes, default='classic')
    p.add_argument('--title', default='Merry Christmas')
    p.add_argument('--message', action='append')
    p.add_argument('--colors', nargs=4)
    p.add_argument('--no-snow', action='store_true')
    p.add_argument('--still', action='store_true')
    p.add_argument('--photo', type=Path, action='append', default=[])
    p.add_argument('--music', type=Path)
    p.add_argument('--force', action='store_true')
    p.add_argument('--no-open', action='store_true')
    a = p.parse_args()
    colors = a.colors or themes[a.theme]
    if not all(re.fullmatch('#[0-9a-fA-F]{6}', c) for c in colors):
        p.error('Use #RRGGBB colors')
    template = Path(__file__).resolve().parents[1] / 'assets/templates/base.html'
    if a.output.suffix.lower() != '.html' or a.output.resolve() == template:
        p.error('Choose a separate .html file')
    def embed(path, formats):
        mime = formats.get(path.suffix.lower())
        if not mime or not path.is_file():
            p.error(f'Invalid media file: {path}')
        return f'data:{mime};base64,' + base64.b64encode(path.read_bytes()).decode()

    if len(a.photo) > 12:
        p.error('Use up to 12 photos')
    photos = [embed(path, {'.jpg':'image/jpeg', '.jpeg':'image/jpeg',
                          '.png':'image/png', '.webp':'image/webp'}) for path in a.photo]
    music = embed(a.music, {'.mp3':'audio/mpeg', '.wav':'audio/wav'}) if a.music else None
    atlas = embed(template.parents[1]/'winter.png', {'.png':'image/png'})
    night = embed(template.parents[1]/'night.png', {'.png':'image/png'})
    data = dict(night=night, themes=themes, theme=a.theme, atlas=atlas, photos=photos, music=music,
                title=a.title.strip() or 'Merry Christmas',
                messages=[m for m in a.message or [] if m.strip()] or [
        '愿你每个平凡的日子，都有小小的惊喜。', '愿你所念的人，今冬都在身旁。', '新的一年，愿你有勇气去做喜欢的事。'],
        colors=colors, snow=not a.no_snow, still=a.still)
    html = template.read_text(encoding='utf8').replace('__CONFIG__', json.dumps(data).replace('<', r'\u003c'))
    a.output.parent.mkdir(parents=True, exist_ok=True)
    try:
        with a.output.open('w' if a.force else 'x', encoding='utf8') as f:
            f.write(html)
    except FileExistsError:
        p.error('File exists. Choose another path or use --force.')
    print(a.output.resolve())
    if not a.no_open and not webbrowser.open_new_tab(a.output.resolve().as_uri()):
        print('Browser unavailable. Open the HTML file above.')


if __name__ == '__main__':
    main()

