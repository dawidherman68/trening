# Trening

Wspinaczkowa appka treningowa: check-in, tryb treningu, timer na chwyto, sezon, deloady, słabe strony, postęp, baldy i cele. Działa offline, wpisy zostają w telefonie. Po podłączeniu tokena kopia leci do prywatnego repo `trening-dane`. Token jest tylko w telefonie, nigdy w tym repo.

## Zmiana planu
1. Popraw `moj-plan.json`.
2. `python3 src/sprawdz_plan.py stary.json` liczy limity i pokazuje, co się zmieniło. Nie przechodzi = nie wrzucamy.
3. Commit i push na `main`.

## Zmiana appki
1. Popraw `src/app.js`, `src/app.css` albo `src/core.js`.
2. `python3 src/build.py` składa `index.html`.
3. Podbij numer cache w `sw.js`, inaczej telefon nie zobaczy zmian.

Czcionki Archivo i Courier Prime (OFL), ikony Lucide (ISC). Grafika skały: własny render (`src/glaz.c`, potem `src/post.py`).
