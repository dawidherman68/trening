# Trening

Wspinaczkowa appka treningowa: check-in, tryb treningu, timer na chwyto, sezon, deloady, słabe strony, postęp, baldy i cele. Działa offline, wpisy zostają w telefonie. Po podłączeniu tokena kopia leci do prywatnego repo `trening-dane`. Token jest tylko w telefonie, nigdy w tym repo.

## Zmiana planu
1. Popraw `moj-plan.json`.
2. `python3 src/sprawdz_plan.py stary.json` liczy limity i pokazuje, co się zmieniło. Nie przechodzi = nie wrzucamy.
3. Commit i push na `main`.

## Zmiana appki
1. Popraw `src/app.js`, `src/app.css` albo `src/core.js`.
2. `python3 src/build.py` składa `index.html`.
3. `python3 src/testy/uruchom.py` puszcza wszystkie testy (ok. 2 min). Nie przechodzą = nie wrzucamy.
4. Podbij numer cache w `sw.js`, inaczej telefon nie zobaczy zmian.

## Testy
Potrzebny Playwright: `pip install playwright` i `playwright install chromium`, do tego pełna historia gita (nie płytki klon). Klikają prawdziwą appkę w przeglądarce: aktualizacja nie gubi wpisów, dawki się zgadzają, ból blokuje palce, token nie wycieka. Wpisy i tokeny w testach są zmyślone. Prawdziwych kopii tu nie wrzucamy. Zrzuty ekranu: `ZRZUTY=/jakis/katalog python3 src/testy/uruchom.py`.

Czcionka systemowa, ikony Lucide (ISC). Pliki `font/`, `src/glaz.c`, `src/post.py` i `img/` poza `start.webp` to stary wygląd, appka ich nie używa (testy biorą `img/moc.webp`).
