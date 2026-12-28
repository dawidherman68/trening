"""Wspólne rzeczy dla testów. Wszystkie wpisy treningowe w testach są zmyślone."""
import json, math, os, re, tempfile
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
TMP = os.environ.get('ZRZUTY') or tempfile.mkdtemp(prefix='trening-')
TMP = TMP.rstrip('/') + '/'
os.makedirs(TMP, exist_ok=True)
STARA = '6868b4b'  # wersja przed zmianą formatu check-inu, od niej testujemy aktualizację

# Zmyślony wpis w formacie sprzed 28.12.2026. Telefon ma takie wpisy, więc muszą działać zawsze.
STARY_WPIS = {'2026-12-28': {'start': 1, 'ci': {'sen': 0, 'en': 1, 'czas': 0, 'pal': 0}, 'stan': 'Zły dzień',
  'dane': {'TEST 1: waga, rozkrok, szmata': {'kr': {'0': [0]}, 'sets': {'0': 1, '1': 1}, 'f': {'1': ['5']}, 'vals': {'1': '5 s, 100 cm'}}},
  'koniec': {'rpe': 5, 'palec': 0, 'energia': 3, 'min': 60, 'notatka': 'zmyślone', 'at': 1, 'sesja': 'TEST 1: waga, rozkrok, szmata',
    'stan': 'Zły dzień', 'tydz': 'Testy', 'cw': [
      {'n': 'Test: waga i rozkrok', 'z': '', 's': False, 'p': 'max', 't': 1, 'd': 1, 'v': '5 s, 100 cm', 'cz': ''},
      {'n': 'Test: szmata', 'z': '', 's': False, 'p': 'max', 't': 1, 'd': 1, 'v': 'L 1 / P 1', 'cz': ''}]}}}


def half(d):
    if '#' not in d: return d
    a, b = d.split('#', 1); a = int(a)
    return f"{5*math.ceil(a/10) if b[:3]=='min' else math.ceil(a/2)} {b}"


def exp(s, k, st):
    """Druga, niezależna wersja liczenia dawek. Musi dać to samo co appka."""
    P = json.load(open(R + 'moj-plan.json')); o = []
    for row in P['sesje'][s]:
        c = P['cwiczenia'][row[0]]; raw = row[k]; T = c['stale'] == 'T'; H = raw.replace('#', ' ')
        g = {'Dobry dzień': 'CALE', 'Średni dzień': 'CALE', 'Zły dzień': 'CALE' if T else 'POL', 'Po przerwie': 'CALE' if T else 'POL', 'Deload': 'CALE' if T or k == 4 else 'POL'}.get(st) or c[st]
        o.append({'CALE': H, 'POL': half(raw), 'X': 'ODPUŚĆ'}.get(g) or (g if re.match('[0-9]', g) else H + '. ' + g))
    return o
