## 2026-11-21: PATH, Homebrew, pierwsze repo
- Zadziałało: `which -a git`, `gh repo create`. Zrozumiałem kolejność przeszukiwania PATH.
- Nie zadziałało: literówki (`witch`, `--ad-readme`) i `code` poza PATH. Wniosek: czytać pierwszą linijkę błędu.
- Decyzja: repo publiczne, tylko dane publiczne i syntetyczne.
- Koszt: 0 zł.
- Na później: duplikat `/opt/homebrew/bin` w PATH, dodanie `code` do PATH.

# Learning log

## 2026-11-21: PATH, Homebrew, pierwsze repo
- Zadziałało: `which -a git`, `gh repo create`. Zrozumiałem kolejność przeszukiwania PATH.
- Nie zadziałało: literówki (`witch`, `--ad-readme`) i `code` poza PATH. Wniosek: czytać pierwszą linijkę błędu.
- Decyzja: repo publiczne, tylko dane publiczne i syntetyczne.
- Koszt: 0 zł.
- Na później: duplikat `/opt/homebrew/bin` w PATH, dodanie `code` do PATH.

## 2026-11-22: PATH, symlink i polecenie `code`
- Tryb: standardowy
- Co zrobiłem: zdiagnozowałem, czemu `code` nie działa (`which code`, `ls /Applications`), podpiąłem VS Code symlinkiem do `/opt/homebrew/bin`.
- Co zadziałało: `which`, `ls -l` (strzałka `->` pokazuje cel skrótu), `ln -sf` do podmiany błędnego skrótu.
- Co nie zadziałało i dlaczego: `ln -s "Applications/..."` bez `/` na początku, czyli ścieżka względna; powstał dangling symlink, a `ln` nie zgłosił błędu. Potem `File exists`, bo stary skrót nie jest nadpisywany bez `-f`.
- Nowe pojęcia (3): symlink, ścieżka względna vs bezwzględna, dangling symlink.
- Na później: puste
- Co może pójść źle (bezpieczeństwo): PATH hijacking, czyli podstawienie złośliwego pliku pod znane polecenie w katalogu z PATH. Skrypty i komendy tylko ze znanych źródeł.
- Koszt utrzymania: ok. 0; tylko przeniesienie lub usunięcie VS Code psuje skrót.
- Decyzja: symlink do istniejącej lokalizacji zamiast edycji `$PATH`; duplikat `/opt/homebrew/bin` w PATH zostawiony bez zmian (ADR 0001).
- Następny krok: nawigacja w terminalu (tydzień 2), commit logu przez branch.
- Czego się nauczyłem dodatkowo: `$PATH` składa się z `path_helper` (`/etc/paths`, `/etc/paths.d`) i z plików startowych (`~/.zprofile`), stąd duplikat.

## 2026-11-23: nawigacja w terminalu (pwd, cd, ls -a)
- Tryb: standardowy
- Co zrobiłem: powtórka PATH/symlinków (słabo, brak powtórki wczoraj), potem `pwd`, `cd ~`, `cd projects/ai-lab-warmup` (ścieżka względna), `ls` vs `ls -a`.
- Co zadziałało: czytanie ścieżki od lewej do prawej (`/` → Users → rafal → projects → ai-lab-warmup), wyłapanie błędu w komendzie przed Enterem po wskazówce.
- Co nie zadziałało i dlaczego: samo `~` (zsh próbuje uruchomić katalog jako program, stąd `permission denied`); `cd ~ pwd` w jednej linii (dwa argumenty zamiast dwóch komend); `/project/...` (ścieżka bezwzględna z literówką, a ja chciałem względną).
- Nowe pojęcia (3): `pwd`, `cd` (ścieżka względna vs bezwzględna w praktyce), `ls -a` (ukryte pliki).
- Na później: `cd` z dwoma argumentami w zsh; alias `ls` (sprawdzić `type ls`); duplikat `/opt/homebrew/bin` w PATH (hipoteza: podwójne `brew shellenv` w ~/.zprofile i ~/.zshrc, sprawdzić `grep -n "brew shellenv" ~/.zprofile ~/.zshrc`).
- Co może pójść źle (bezpieczeństwo): `.env` jest ukryty, więc `ls` go nie pokaże, a `git add .` może go dodać do commita. W repo publicznym klucz wycieka w minuty, a usunięcie pliku nie czyści historii. Klucz, który wyciekł, unieważniam.
- Koszt utrzymania: 0 zł dziś. Przy pierwszym kluczu API ustawić limit wydatków i alert.
- Decyzja: brak nowego ADR. Hipotezę o PATH zweryfikować, zanim trafi do ADR.
- Następny krok: powtórka PATH/symlink bez notatek (5 min), potem commit logu przez branch.

## 2026-11-24: obieg Git + powtórka PATH/symlink
- Tryb: głęboki
- Co zadziałało: powtórka PATH po wskazówkach; analogia skrót vs ksero do symlinków; `ls -a docs` przed `git add`; test hipotezy (`ls docs` na main przed pull).
- Co nie zadziałało: komunikat commita opisywał czynność ("dodanie pliku"), nie zmianę; opis PR też; założenie, że merge na GitHubie zmienia lokalny main.
- Nowe pojęcia (3): staged vs untracked, Conventional Commits (typ: opis), push/pull (remote vs lokalne repo).
- Co może pójść źle: publiczne repo + klucz w commicie; reakcja: unieważnić klucz.
- Koszt: 0 zł dziś. Przed pierwszym kluczem API: limit wydatków i alert.
- Decyzja: brak nowego ADR.

## 2026-11-24 (wieczór): podręcznik, tożsamość gita, ścieżki
- Tryb: głęboki (przekroczony czasowo)
- Co zadziałało: ścieżki bezwzględne (`~/Downloads`, `mv` do `docs`); diff czytany samodzielnie; decyzja o dwóch commitach; `git pull` po merge bez przypominania.
- Co nie zadziałało: dwie komendy w jednej linii (znowu); ścieżka bez folderu `docs`; literówki w opcjach (`--rest-author`); ostatni argument `push` jako nazwa pliku zamiast gałęzi; spacja w nazwie folderu (`~/Pobrane rzeczy`; realna nazwa to `Downloads`).
- Nowe pojęcia (3): `git config` (tożsamość, noreply), `--amend` (tylko przed pushem), `mv źródło cel`.
- Co może pójść źle: auto-skonfigurowany e-mail z nazwy hosta wylądowałby w publicznej historii; po wysłaniu commita nie przepisujemy historii.
- Koszt: 0 zł. Przed pierwszym kluczem API: limit wydatków i alert.
- Decyzja: podręcznik zostaje w formie Markdown z ramkami GitHub (pastelowy HTML odłożony, bo to druga kopia do utrzymania). Uzupełniamy po każdych zajęciach.

## 2026-11-29: obieg branch → PR, .gitignore
- Tryb: głęboki (z przerwą ok. 4 h)
- Co zadziałało: modified vs untracked (test „co przetrwa klonowanie”); `git switch -c`; zrozumienie, dlaczego `.gitignore` musi być przed `.env`; diagnoza „Już aktualne” po pominiętym merge.
- Co nie zadziałało: przypomnienie `commit --amend` i `git add` (pomylone z push); nazwa gałęzi ze spacjami i podwójnym prefiksem; `pull` przed merge PR na GitHubie; komunikaty commit i PR z podpowiedzią.
- Nowe pojęcia (3): `.gitignore` (śledzenie, nie czytanie), nazwy gałęzi `typ/opis`, `push -u` (upstream).
- Na później: `uv`, venv, `pyproject.toml`; `git restore`.
- Co może pójść źle: `.gitignore` nie działa wstecz; klucz w kodzie lub w pliku o innej nazwie (`.env.local`); `git add -f`. Klucz tylko w `.env`, w kodzie odczyt ze zmiennej środowiskowej.
- Koszt: 0 zł. Przed pierwszym kluczem API: limit wydatków (bezpiecznik) i alert (czujnik dymu).
- Decyzja: brak nowego ADR.
- Następny krok: tydzień 4, `uv` i pierwszy skrypt w Pythonie.

## 2026-12-01: uv, venv, pyproject.toml
- Tryb: standard
- Co zadziałało: `.gitignore` a pliki śledzone (modified); klucz: najpierw unieważnić; `git check-ignore -v` do diagnozy; `uv run` używa `.venv`, a prompt pokazuje Pythona z `PATH`; komunikat commita po szkicu z dziurami.
- Co nie zadziałało: nazwa gałęzi `typ/opis` (pomyłka z `git add`, do powtórki); commit po polsku i z listą plików zamiast celu; prompt injection vs supply chain pomylone.
- Nowe pojęcia (3): `uv`, wirtualne środowisko (.venv), `pyproject.toml` (+ `requires-python` vs `.python-version`, `uv.lock`).
- Na później: `uv add`, `git restore`, `push -u` i PR dla tej gałęzi, skróty w sumach kontrolnych `uv.lock`.
- Co może pójść źle: supply chain (złośliwa biblioteka); `uv.lock` przypina wersje i hashe, ale nie chroni przed paczką dodaną w dobrej wierze za pierwszym razem. Zależności dodawać tylko znane.
- Koszt: 0 zł. Przed pierwszym kluczem API: limit wydatków, alert, limit kroków pętli.
- Decyzja: Python 3.12 zamiast systemowego 3.9 (EOL), brak osobnego ADR.
- Następny krok: `push -u`, PR i merge `chore/init-uv-project`; osobny commit dla logu; pierwszy skrypt `uv run`.
## 2026-12-01: uv, venv, pyproject.toml
- Tryb: standard
- Co zadziałało: `.gitignore` a pliki śledzone (modified); klucz: najpierw unieważnić; `git check-ignore -v` do diagnozy; `uv run` używa `.venv`, a prompt pokazuje Pythona z `PATH`; komunikat commita po szkicu z dziurami.
- Co nie zadziałało: nazwa gałęzi `typ/opis` (pomyłka z `git add`, do powtórki); commit po polsku i z listą plików zamiast celu; prompt injection vs supply chain pomylone.
- Nowe pojęcia (3): `uv`, wirtualne środowisko (.venv), `pyproject.toml` (+ `requires-python` vs `.python-version`, `uv.lock`).
- Na później: `uv add`, `git restore`, skróty w sumach kontrolnych `uv.lock`.
- Co może pójść źle: supply chain (złośliwa biblioteka); `uv.lock` przypina wersje i hashe, ale nie chroni przed paczką dodaną w dobrej wierze za pierwszym razem. Zależności dodawać tylko znane.
- Koszt: 0 zł. Przed pierwszym kluczem API: limit wydatków, alert, limit kroków pętli.
- Decyzja: Python 3.12 zamiast systemowego 3.9 (EOL), brak osobnego ADR.
- Następny krok: pierwszy skrypt `uv run`.

## 2026-12-05: pierwszy skrypt przez uv run
- Tryb: standard (+15 min)
- Co zrobiłem: eksperyment z .gitignore, welcome.py, gałąź feat/welcom-script, commity d8746d1 i 793d39c
- Co zadziałało: unieważnienie klucza jako pierwszy krok; uv run (po podpowiedziach); samodzielnie poprawiona ścieżka scr -> src
- Co nie zadziałało i dlaczego: .gitignore a śledzone pliki (mylone z untracked); nazwa gałęzi typ/opis (mylona z formatem commita)
- Nowe pojęcia: stderr i 2>/dev/null
- Na później: git branch -m, ruff format, uv add, git restore
- Co może pójść źle: wyciek klucza ze śledzonego .env
- Koszt utrzymania: 0 zł (brak wywołań API)
- Następny krok: push i pierwszy PR dla feat/welcom-script
- Po sesji: podręcznik .md -> HTML (scripts/build_handbook.py), uv add --dev markdown (3.11.4)
- Decyzja: .md jako źródło, HTML generowany (ADR do spisania)

## 2026-12-06: pierwszy push, PR i merge
- Tryb: głęboki (ok. 60 min)
- Co zrobiłem: rename gałęzi na feat/welcome-script, push -u, PR z merge'em, nowa gałąź docs/handbook-html, commit 591e317
- Co zadziałało: odczyt git status/--short; sprawdzenie diffu przed merge'em; samodzielne wnioski o przyczynie błędu przy switch
- Co nie zadziałało i dlaczego: mylenie nazwy gałęzi, tytułu PR i nazwy pliku (trzy razy wpisana nazwa zamiast tego, o co pytałem); commit na main jako odruch
- Nowe pojęcia: upstream (-u), PR jako przegląd diffu, switch -c
- Na później: merge vs squash vs rebase, git stash, git restore, build vs chore, ruff format
- Co może pójść źle: dorzucenie niezwiązanych zmian do cudzego PR; git add . wciągający klucz lub plik generowany
- Koszt utrzymania: 0 zł (brak wywołań API)
- Następny krok: drugi commit (scripts/, pyproject.toml, uv.lock), push, PR, git switch main && git pull
- Decyzja: nowa gałąź zamiast stash/main; podręcznik .md jako źródło, HTML generowany (ADR do spisania)

## 2026-12-08: domknięcie PR i pierwszy ADR
- Tryb: głęboki
- Co zrobiłem: git pull po merge'u, .gitignore dla podrecznik.html, ADR 0001, PR, merge, usunięcie gałęzi
- Co zadziałało: git switch -c z pamięci; komplet komend bez błędów po odblokowaniu switch
- Co nie zadziałało i dlaczego: switch zablokowany przez niezacommitowany log; nie pamiętałem -u i Files changed
- Nowe pojęcia: git restore, ADR, git branch -d
- Na później: git stash, merge vs squash vs rebase, ruff format
- Co może pójść źle: przeoczenie czegoś w diffie przed merge'em (np. klucza)
- Koszt utrzymania: 0 zł; ręczne budowanie HTML po zmianach
- Decyzja: ADR 0001
- Następny krok: Python, httpx i publiczne API

## 2026-12-15: pierwsze wywołanie API przez httpx
- Tryb: głęboki
- Co zrobiłem: gałąź feat/httpx-first-call, uv add httpx, scripts/first_call.py, raise_for_status, PR z opisem, merge, git branch -d
- Co zadziałało: git push -u z pamięci; przeczytanie diffu w Files changed; wniosek, że 404 to 4xx
- Co nie zadziałało i dlaczego: nie pamiętałem git branch -d i różnicy -d/-D (odtworzone pod koniec); plik założony w złym katalogu; brak newline na końcu pliku
- Nowe pojęcia: request/response, kody statusu, JSON vs dict
- Na później: git stash, merge vs squash vs rebase, ruff format, timeout i obsługa błędów w httpx
- Co może pójść źle: odpowiedź z API to niezaufane dane (prompt injection przy podaniu do LLM-a), brak walidacji kształtu odpowiedzi
- Koszt utrzymania: 0 zł; przy LLM koszt = tokeny × cena × liczba uruchomień, trzeba logować koszt runu
- Decyzja: raise_for_status() zawsze po żądaniu; skrypty w scripts/
- Następny krok: funkcja fetch_todo(id) z timeoutem i obsługą błędów

## 2026-12-17: fetch_todo z timeoutem i obsługą statusu
- Tryb: głęboki
- Co zrobiłem: gałąź feat/fetch-todo, scripts/fetch_todo.py (fetch_todo(todo_id) -> dict), raise_for_status(), timeout=10.0, commit feat, push -u, PR z opisem, review diffu, merge, git branch -d
- Co zadziałało: git switch -c z pamięci; raise_for_status() po podpowiedziach; wybór -d; ConnectTimeout zobaczony na żywo (timeout=0.001); rachunek 100 × 5 s ≈ 8 min
- Co nie zadziałało i dlaczego: -d odmawia przy niezmergowanych commitach, nie przy niezacommitowanych zmianach (mylone commit i merge); początkowo zwracałem {"error": ...} zamiast wyjątku; niezapisany plik (kropka w VS Code); uzasadnienie timeoutu "bo w dokumentacji" (to był przykład składni); typ commita "fetch" zamiast feat; nie zauważyłem print() na poziomie modułu, który odpala się przy imporcie
- Nowe pojęcia: timeout, fail loudly (wyjątek zamiast danych błędu), hierarchia wyjątków httpx (RequestError vs HTTPStatusError)
- Na później: git stash, merge vs squash vs rebase, ruff format, if __name__ == "__main__":, try/except u wywołującego, retry, walidacja kształtu odpowiedzi
- Co może pójść źle: odpowiedź z API to niezaufane dane (pośrednia prompt injection przy podaniu do LLM-a); .json() sprawdza tylko poprawność JSON-a, nie kształt; brak obsługi wyjątków u wywołującego
- Koszt utrzymania: 0 zł; przy LLM koszt = tokeny × cena modelu × liczba uruchomień, logować koszt runu; martwy serwer × 100 wywołań × 10 s ≈ 17 min
- Decyzje: błąd HTTP = wyjątek (raise_for_status()), nie dane; jawny timeout=10.0 (API zwykle odpowiada szybko, kompromis: za długi blokuje skrypt)
- Następny krok: osłona if __name__ == "__main__": i try/except u wywołującego

## 2026-12-18/19: osłona __main__ i obieg PR
- Tryb: głęboki
- Co zrobiłem: gałąź fix/main-guard, if __name__ == "__main__": w scripts/fetch_todo.py, test importu przez PYTHONPATH, commit fix, push -u, PR, review diffu (+2 −1), merge, git branch -d; PR #16 z podręcznikiem zmergowany przed review diffu
- Co zadziałało: powtórka (fail loudly, git branch -d); sprzątanie po merge'u z własnego podręcznika; odczyt diffu; rozpoznanie typu fix dla błędu zachowania
- Co nie zadziałało i dlaczego: PR #16 zmergowany przed review diffu; wpisałem --name-- zamiast __name__ (myślniki zamiast podkreślników); komenda wpisana, ale nie odpalona; wiadomość commita skopiowana z poprzedniego commita (zły typ i opis); sprzątanie po merge'u zrobione w 2/3 (brakowało git branch -d)
- Nowe pojęcia: __name__ i __main__ (osłona), efekt uboczny przy imporcie, PYTHONPATH (tylko do testu)
- Na później: git stash, merge vs squash vs rebase, ruff format, try/except u wywołującego, retry, walidacja kształtu odpowiedzi, kolory terminala (ANSI yellow)
- Co może pójść źle: kod na poziomie modułu odpala się przy imporcie (żądania, a przy LLM koszty i niekontrolowane akcje); narzędzia skanujące foldery importują pliki
- Koszt utrzymania: 0 zł; przy LLM w kodzie modułu każdy import to płatne wywołanie (tokeny × cena modelu × liczba importów)
- Decyzje: kod z efektami zawsze pod osłoną __main__; typ commita fix dla błędu zachowania
- Następny krok: try/except dla RequestError i HTTPStatusError u wywołującego

## 2026-12-21: try/except u wywołującego
- Tryb: standardowy
- Co zrobiłem: gałąź feat/handle-http-errors, try/except httpx.HTTPError wokół fetch_todo w bloku __main__, test na id 99999 (404), commit feat, push -u, PR, diff (+5 −1), merge, git branch -d
- Co zadziałało: powtórka (prompt injection); przewidywanie wyniku dla id 99999; odczyt diffu przed merge'em; koszt retry (liczba prób × cena wywołania)
- Co nie zadziałało i dlaczego: nie pamiętałem, czym różni się moment wyjątku przy timeoucie i przy 500 (odpowiedź podana); sprzątanie po merge'u składane po kawałku zamiast całej komendy (próba git branch -d na gałęzi, na której stoję); nie zapamiętałem liczby linii w diffie
- Nowe pojęcia: try/except, łapanie wyjątku tam, gdzie wiadomo, co z nim zrobić
- Na później: git stash, merge vs squash vs rebase, ruff format, walidacja kształtu odpowiedzi (JSONDecodeError, KeyError), kod wyjścia programu po błędzie, retry z limitem prób
- Co może pójść źle: except httpx.HTTPError nie łapie JSONDecodeError ani KeyError; po except program kończy się kodem 0 (cichy sukces); komunikat błędu może zawierać URL
- Koszt utrzymania: 0 zł; retry = liczba prób × cena wywołania (przy LLM tokeny × cena modelu × próby), zawsze limit prób
- Decyzje: try/except u wywołującego, nie w fetch_todo; typ except zawsze konkretny, nigdy gołe except
- Następny krok: test (gałąź, commit, push z pamięci), potem walidacja kształtu odpowiedzi

## 2026-12-28: walidacja kształtu odpowiedzi
- Tryb: głęboki
- Co zrobiłem: test Git (test/git-recall); feat/validate-response: sprawdzenie pola title, commit, push, PR, merge
- Co zadziałało: branch i commit z pamięci; odczyt KeyError; push z luką
- Co nie zadziałało i dlaczego: w git add / push myliłem plik z gałęzią
- Nowe pojęcia: walidacja kształtu, KeyError
- Na później: except httpx.HTTPError (teraz tylko HTTPStatusError, timeout nie jest łapany), test ścieżki "brak pola", JSONDecodeError
- Co może pójść źle: sprawdzamy tylko obecność title, nie typ ani długość
- Koszt utrzymania: 0 zł (publiczne API, bez LLM)
- Decyzje: znane komendy z luką, nowe gotowe
- Następny krok: poprawić except i przetestować brak pola
- Co może pójść źle: prompt injection przez title, koszt tokenów przy długim polu, null przechodzi walidację

## 2026-12-29: łapanie wszystkich błędów httpx
- Tryb: standardowy, przedłużony
- Co zrobiłem: fix/catch-timeout: HTTPStatusError -> HTTPError, test timeoutu (0.001 s) i braku pola (git restore po teście), usunięty pusty folder sripts/
- Co zadziałało: git switch -c i git add z plikiem; wymuszony timeout; diff przed commitem
- Co nie zadziałało i dlaczego: mylone add/diff oraz feat/fix
- Nowe pojęcia: hierarchia wyjątków
- Na później: sprawdzenie typu i długości title, JSONDecodeError
- Co może pójść źle: po except program kończy się kodem 0 (cichy sukces)
- Koszt utrzymania: 0 zł
- Następny krok: walidacja typu (isinstance) i limit długości title
