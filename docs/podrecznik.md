# 📘 Podręcznik AI Lab

Wiedza „jak to się robi", ułożona jak książka kucharska: jedno pytanie = jeden wpis.

> [!NOTE]
> **Log** (`learning-log.md`) mówi, co się działo. **Ten plik** mówi, jak to zrobić. Uzupełniamy go po każdych zajęciach.

## 🧩 Legenda ramek

> [!NOTE]
> 🔵 **Model mentalny**: jak to działa pod spodem.

> [!TIP]
> 🟢 **Jak sprawdzić**: jedna komenda lub obserwacja, że działa.

> [!WARNING]
> 🟡 **Na co uważać**: błędy, na które już wpadłem.

> [!CAUTION]
> 🔴 **Bezpieczeństwo / koszt**: rzeczy, które kosztują naprawdę drogo.

> [!IMPORTANT]
> 🟣 **Zasada**: coś, co robimy zawsze.

## 🧱 Szablon wpisu

1. **❓ Pytanie**: po ludzku, tak jak byś zapytał kolegę.
2. **🎯 Kiedy tego użyć**: w jakiej sytuacji sięgasz po ten wpis.
3. **🔵 Model mentalny**: jedno–dwa zdania z analogią.
4. **🪜 Kroki**: numerowane; przy każdym komenda, co robi, czego się spodziewać.
5. **🟡 / 🔴 Ramki ostrzeżeń** przy krokach, w których można się pomylić.
6. **🟢 Jak sprawdzić**.
7. **🧠 Sprawdź się**: 3 pytania z zakrytymi odpowiedziami (do powtórek).
8. **🔗 Powiązane**.

## 📑 Spis treści

1. [Jak przesłać zmianę do repo na GitHubie](#1-jak-przesłać-zmianę-do-repo-na-githubie)
2. [Skąd zsh wie, który program uruchomić](#2-skąd-zsh-wie-który-program-uruchomić-path-i-symlinki)
3. [Jak założyć projekt Pythona z `uv`](#3-jak-założyć-projekt-pythona-z-uv)
4. [Jak sprawdzić, czy Git ignoruje plik, i co z kluczem, który już wyciekł](#4-jak-sprawdzić-czy-git-ignoruje-plik-i-co-z-kluczem-który-już-wyciekł)
5. [Jak napisać i uruchomić skrypt przez `uv run`](#5-jak-napisać-i-uruchomić-skrypt-przez-uv-run)
6. [Jak zainstalować rozszerzenia w VS Code i wskazać Pythona z projektu](#6-jak-zainstalować-rozszerzenia-w-vs-code-i-wskazać-pythona-z-projektu)
---

## 1. Jak przesłać zmianę do repo na GitHubie

**🎯 Kiedy tego użyć:** zmieniłem lub dodałem plik lokalnie i chcę, żeby trafił do repo na GitHubie.

> [!NOTE]
> 🔵 **Model mentalny.** Lokalne repo na Macu i repo na GitHubie to dwa osobne egzemplarze (jak oryginał i ksero). Zmiana w jednym nie pojawia się w drugim, dopóki jej nie przeniesiesz ręcznie: `push` w jedną stronę, `pull` w drugą.

### 🪜 Kroki

**Krok 1: Sprawdź stan.**

```
git status
```

Pokazuje, co jest zmienione i co jest już przygotowane do commita.

> [!WARNING]
> 🟡 Git pokazuje cały nowy folder jako jedną pozycję, a nie pliki w środku.

**Krok 2: Utwórz branch na tę zmianę.**

```
git switch -c typ/krotka-nazwa
```

Przykład: `docs/learning-log`. `-c` = create. Prompt pokaże nową nazwę gałęzi zamiast `main`.

> [!WARNING]
> 🟡 Nieśledzone pliki nie należą do żadnej gałęzi, więc przechodzą z Tobą.

**Krok 3: Zobacz, co dokładnie dodasz.**

```
ls -a ścieżka/folderu
```

`-a` pokazuje też ukryte pliki.

> [!CAUTION]
> 🔴 **Bezpieczeństwo.** `.env` jest ukryty i zwykłe `ls` go nie pokaże. W repo publicznym klucz z commita wycieka w minuty, a usunięcie pliku nie czyści historii. Wyciekły klucz = **unieważnić klucz**.

**Krok 4: Dodaj do commita tylko konkretne pliki.**

```
git add ścieżka/do/pliku
```

Plik trafia do „staged" (w prompcie pojawia się `+`).

> [!CAUTION]
> 🔴 Nie używaj `git add .` bez sprawdzenia `git status`. Bierze wszystko naraz, łącznie z tym, czego nie chciałeś.

**Krok 5: Zrób commit.**

```
git commit -m "typ: opis zmiany"
```

Format Conventional Commits. Typ to np. `feat`, `fix`, `docs`. Opis w trybie rozkazującym.

> [!IMPORTANT]
> 🟣 Opis mówi **co zmienia repo**, a nie co robisz z gitem. ✅ `docs: add learning log` ❌ „dodanie do commitu pliku".

**Krok 6: Wyślij branch na GitHuba.**

```
git push -u origin typ/krotka-nazwa
```

`origin` to zdalne repo, `-u` zapamiętuje powiązanie lokalnej gałęzi ze zdalną. Na końcu wyniku jest link do utworzenia Pull Requesta.

**Krok 7: Utwórz Pull Request** (w przeglądarce, link z kroku 6).

Tytuł z commita. Opis w trzech częściach: **Co** (co dodaje), **Dlaczego** (po co, nie „bo dodaję plik"), **Jak sprawdzić** (zakładka Files changed). Kliknij *Create pull request*.

**Krok 8: Zrób merge.**

*Merge pull request* → *Confirm merge*. Opcjonalnie *Delete branch*.

> [!WARNING]
> 🟡 PR i merge to dwa osobne kliknięcia, więc możesz się jeszcze zatrzymać.

**Krok 9: Zsynchronizuj lokalny `main`.**

```
git switch main
git pull
```

> [!WARNING]
> 🟡 Komunikat „merged" dotyczy GitHuba, a nie Twojego Maca. `git status` pisze „na bieżąco z origin/main", ale to wiedza z ostatniego kontaktu z GitHubem, a nie sprawdzenie na żywo.

> [!TIP]
> 🟢 **Jak sprawdzić.** Po `git pull` na `main` plik jest na dysku: `ls ścieżka`.

### 🧠 Sprawdź się

**1.** Skończyłeś merge na GitHubie. Czy `main` na Twoim Macu ma już ten plik? Dlaczego?

<details>
<summary>Odpowiedź</summary>

Nie. Lokalne repo i GitHub to dwa osobne egzemplarze (oryginał i ksero). Trzeba zrobić `git switch main` i `git pull`.
</details>

**2.** Czemu `git add .` jest groźniejsze niż `git add plik`?

<details>
<summary>Odpowiedź</summary>

Bierze wszystko naraz, także ukryte pliki jak `.env`. W publicznym repo klucz wycieka w minuty, a usunięcie pliku nie czyści historii.
</details>

**3.** Oceń wiadomość commita „dodanie do commitu pliku learning-log". Co jest nie tak i jak by wyglądała dobra?

<details>
<summary>Odpowiedź</summary>

Brak typu i opis czynności zamiast zmiany. Dobra: `docs: add learning log`.
</details>
**🔗 Powiązane:** wpisy 2, 3 i 4; do dopisania: `.env.example`.

---

## 2. Skąd zsh wie, który program uruchomić (PATH i symlinki)

**🎯 Kiedy tego użyć:** komenda „not found", dwie wersje tego samego programu, albo pytanie „co się naprawdę uruchamia".

> [!NOTE]
> 🔵 **Model mentalny.** `PATH` to spis treści: lista katalogów (nie plików), oddzielonych dwukropkami. zsh przeszukuje je od lewej do prawej i uruchamia pierwszy trafiony plik. Symlink to skrót na pulpicie: wskazuje na prawdziwy plik, ale nim nie jest. Kopia, w przeciwieństwie do skrótu, żyje własnym życiem.

### 🪜 Kroki

**Krok 1: Podejrzyj PATH.**

```
echo $PATH
```

`$` znaczy „daj wartość zmiennej". Samo `PATH` zsh potraktuje jak nazwę programu.

**Krok 2: Sprawdź, który plik się uruchomi.**

```
type -a git
```

Pokaże wszystkie trafienia w kolejności z PATH, pierwsze wygrywa.

> [!WARNING]
> 🟡 Do zweryfikowania u siebie, zanim wejdzie do podręcznika na stałe.

**Krok 3: Zobacz, czy to symlink.**

```
ls -l ścieżka/do/pliku
```

Pierwsza litera `l` i strzałka `->` oznaczają symlink, a po strzałce stoi cel (prawdziwy plik).

> [!WARNING]
> 🟡 Kolejność w PATH rozstrzyga: Homebrew wstawia swój katalog na początek, żeby jego nowszy program wygrywał z systemowym. Symlink wskazujący w próżnię to *broken symlink*. Homebrew trzyma programy w `Cellar/nazwa/wersja` i tylko przepina symlink przy aktualizacji, a stara wersja zostaje obok.

> [!TIP]
> 🟢 **Jak sprawdzić.** `ls -l /opt/homebrew/bin/git` pokazuje strzałkę do `../Cellar/git/<wersja>/bin/git`.

### 🧠 Sprawdź się

**1.** Skąd zsh wie, który plik uruchomić po wpisaniu `git`?

<details>
<summary>Odpowiedź</summary>

Przeszukuje katalogi z `PATH` od lewej do prawej i uruchamia pierwszy trafiony plik.
</details>

**2.** Masz `git` w `/opt/homebrew/bin` i w `/usr/bin`. Który się uruchomi?

<details>
<summary>Odpowiedź</summary>

Ten z katalogu, który jest wcześniej (bardziej na lewo) w PATH.
</details>

**3.** Po co Homebrew trzyma w `bin` tylko symlink, a prawdziwy plik w `Cellar/git/<wersja>`?

<details>
<summary>Odpowiedź</summary>

Przy aktualizacji instaluje nową wersję obok starej i tylko przepina symlink. PATH się nie zmienia, a stara wersja zostaje na wypadek problemów.
</details>

**🔗 Powiązane:** do dopisania: duplikat `/opt/homebrew/bin` w PATH (hipoteza do sprawdzenia).

---

## 3. Jak założyć projekt Pythona z `uv`

**🎯 Kiedy tego użyć:** zaczynasz nowy projekt w Pythonie i chcesz mieć własne, odizolowane środowisko oraz powtarzalne wersje bibliotek.

> [!NOTE]
> 🔵 **Model mentalny.** Globalny Python trzyma jedną wersję każdej biblioteki, więc dwa projekty z różnymi wymaganiami zaczynają sobie przeszkadzać. **Wirtualne środowisko (`.venv`)** to osobna skrzynka z narzędziami dla jednego projektu. `uv` zakłada ją i wypełnia, a `pyproject.toml` to lista zakupów tej skrzynki.

### 🪜 Kroki

**Krok 1: Sprawdź, czy `uv` jest zainstalowany.**

```zsh
uv --version
```

Oczekiwany wynik: numer wersji, np. `uv 0.13.9`. Przy `command not found` zainstaluj: `brew install uv`.

**Krok 2: Utwórz branch na tę pracę.**

```zsh
git switch -c chore/init-uv-project
```

Typ `chore` to konfiguracja bez nowej funkcji (patrz wpis 1, krok 2).

**Krok 3: Zainicjuj projekt.**

```zsh
uv init
```

Tworzy `pyproject.toml`, `.python-version` i folder `src/`.

> [!WARNING]
> 🟡 `uv init` bierze pierwszego Pythona, którego znajdzie. Na macOS to systemowy 3.9, który jest już po końcu wsparcia, i zapisuje `requires-python = ">=3.9"`. Nie zostawiaj tego.

**Krok 4: Zobacz, co `uv` wpisał.**

```zsh
cat pyproject.toml
```

Szukaj linijki `requires-python`.

**Krok 5: Przypnij wersję Pythona.**

```zsh
uv python pin 3.12
```

Oczekiwany wynik: `Updated .python-version from 3.9 -> 3.12`.

**Krok 6: Wyrównaj obietnicę z rzeczywistością.**

```zsh
sed -i '' 's/>=3.9/>=3.12/' pyproject.toml
```

`sed` podmienia tekst w pliku, a `-i ''` to wersja dla macOS, która edytuje plik w miejscu.

> [!IMPORTANT]
> 🟣 `.python-version` mówi, **którego Pythona używam**. `requires-python` mówi, **z czym projekt ma działać**. Obie wartości muszą być spójne (u nas 3.12 i `>=3.12`).

**Krok 7: Zbuduj środowisko.**

```zsh
uv sync
```

Tworzy folder `.venv` i plik `uv.lock`. Jeśli 3.12 nie ma jeszcze na Macu, `uv` sam ją pobierze.

**Krok 8: Sprawdź, czego używa skrzynka.**

```zsh
uv run python --version
```

> [!TIP]
> 🟢 **Jak sprawdzić.** Wynik to `Python 3.12.x`, mimo że prompt może dalej pokazywać `3.9.6`. Prompt pokazuje Pythona z `PATH`, a `uv run` bierze interpreter z `.venv/bin` w projekcie (zasada `PATH` jak we wpisie 2).

**Krok 9: Zacommituj tylko pliki projektu.**

```zsh
git add .python-version pyproject.toml src/ uv.lock
git status
```

Dalej jak we wpisie 1, od kroku 5 (commit, push, PR, merge).

> [!IMPORTANT]
> 🟣 `.venv` **nie** wchodzi do repo (ukrywa go `.gitignore`, patrz wpis 4). `uv.lock` **wchodzi**, bo daje te same wersje na każdej maszynie.

> [!CAUTION]
> 🔴 **Bezpieczeństwo.** `uv.lock` przypina dokładne wersje i sumy kontrolne bibliotek, więc podmieniona paczka nie przejdzie weryfikacji. Nie chroni jednak przed złośliwą paczką, którą sam dodasz za pierwszym razem (*supply chain attack*). To inny atak niż prompt injection: tam złośliwy jest **tekst**, który model bierze za polecenie, a tu złośliwy jest **kod** w bibliotece. Dodawaj tylko znane zależności.

### 🧠 Sprawdź się

**1.** Dwa projekty potrzebują tej samej biblioteki w różnych wersjach. Co się stanie bez osobnych środowisk i jak to rozwiązać?

<details>
<summary>Odpowiedź</summary>

Globalny Python trzyma jedną wersję, więc jeden z projektów dostanie niewłaściwą. Rozwiązanie: osobne `.venv` dla każdego projektu.
</details>

**2.** Czym różni się `.python-version` od `requires-python`?

<details>
<summary>Odpowiedź</summary>

`.python-version` to wersja, której używam do uruchamiania, a `requires-python` to minimalna wersja, z którą projekt ma działać. Powinny być spójne.
</details>

**3.** Prompt pokazuje Pythona 3.9, a `uv run python --version` wypisuje 3.12. Dlaczego?

<details>
<summary>Odpowiedź</summary>

Zwykłe `python` zsh szuka w `PATH` od lewej i bierze systemowego. `uv run` pomija `PATH` i używa interpretera z `.venv/bin` w projekcie.
</details>

**🔗 Powiązane:** wpis 1 (commit, push, PR), wpis 2 (`PATH`), wpis 4 (`.gitignore`); do dopisania: `uv add`.

---

## 4. Jak sprawdzić, czy Git ignoruje plik, i co z kluczem, który już wyciekł

**🎯 Kiedy tego użyć:** plik (np. `.env` albo `.venv/`) nie pokazuje się w `git status`, albo właśnie dodałeś do repo coś z sekretem.

> [!NOTE]
> 🔵 **Model mentalny.** `.gitignore` to lista „tego Git nie ma śledzić", sprawdzana tylko dla plików, których Git jeszcze nie zna (*untracked*). Plik, który już wszedł do commita, jest śledzony i reguła go nie rusza. `.gitignore` nie działa wstecz.

### 🪜 Kroki

**Krok 1: Zobacz stan pliku.**

```zsh
git status
```

Zmieniony plik śledzony pokazuje `modified`. Nowy plik, którego Git nie zna, pokazuje się w *Untracked files*, chyba że ukrywa go reguła.

**Krok 2: Zapytaj Git wprost, kto ukrywa plik.**

```zsh
git check-ignore -v .venv
```

Format wyniku: `plik-z-regułą:numer-linii:reguła  ścieżka`, np. `.gitignore:5:.venv/  .venv`. Brak wyniku oznacza, że plik nie jest ignorowany.

**Krok 3: Dopisz regułę przed utworzeniem pliku z sekretem.**

Wpis w `.gitignore` (np. `.env`) robisz **zanim** w repo pojawi się plik z kluczem, nie po.

> [!WARNING]
> 🟡 Dopisanie `.env` do `.gitignore` **po** commicie nic nie daje: po zmianie `git status` pokaże `zmieniono: .env` (*modified*), a nie ukryje pliku.

**Krok 4: Sprawdź to w piaskownicy (bez prawdziwych sekretów).**

```zsh
cd "$(mktemp -d)"
git init
echo "KLUCZ=udawany" > .env
git add .env
git commit -m "test: add env"
echo ".env" > .gitignore
echo "KLUCZ=nowy_udawany" > .env
git status
```

Oczekiwany wynik: `.env` jako zmodyfikowany, `.gitignore` jako nieśledzony. Gdy czegoś brakuje, `git log --stat --oneline` pokaże, co weszło do commita, a `cat .env`, czy treść się zmieniła (tylko dla fałszywki).

> [!CAUTION]
> 🔴 Prawdziwy klucz trafił na GitHuba: **najpierw unieważnij klucz**, dopiero potem sprzątaj. Prawdziwego `.env` nie wklejaj do czatu.

### 🧠 Sprawdź się

**1.** `.env` był już w commicie, potem dopisałeś go do `.gitignore` i zmieniłeś. Co pokaże `git status`?

<details>
<summary>Odpowiedź</summary>

`zmieniono: .env`. `.gitignore` dotyczy tylko plików nieśledzonych.
</details>

**2.** Klucz wyciekł na GitHuba. Co robisz najpierw?

<details>
<summary>Odpowiedź</summary>

Unieważniam klucz.
</details>

**3.** Jak sprawdzić, która reguła ukrywa plik?

<details>
<summary>Odpowiedź</summary>

`git check-ignore -v ścieżka`.
</details>

**🔗 Powiązane:** wpisy 1 i 3.

---

## 5. Jak napisać i uruchomić skrypt przez `uv run`

**🎯 Kiedy tego użyć:** masz projekt z `uv` i chcesz uruchomić w nim plik `.py`.

> [!NOTE]
> 🔵 **Model mentalny.** `uv run` to taksówka, która zna adres: sama jedzie do `.venv` projektu. Gołe `python` bierze pierwszego z brzegu z `PATH`, bez bibliotek projektu.

### 🪜 Kroki

**Krok 1: Wejdź do projektu i utwórz gałąź.**

```zsh
cd ~/projects/ai-lab-warmup
git switch main
git switch -c feat/welcome-script
```

> [!WARNING]
> 🟡 `feat: opis` to format **commita**. Gałąź to `feat/opis`, bez spacji i dwukropka.

**Krok 2: Utwórz plik w VS Code.**

```zsh
code src/ai_lab_warmup/welcome.py
```

Wpisz i zapisz (`Cmd+S`):

```python
print("Welcome to the AI Lab!")
```

**Krok 3: Uruchom w terminalu.**

```zsh
uv run python src/ai_lab_warmup/welcome.py
```

> [!WARNING]
> 🟡 `src`, nie `scr`. Linijki `Built` i `Installed` to synchronizacja `.venv`, nie błąd.

> [!TIP]
> 🟢 **Jak sprawdzić.** Na ekranie: `Welcome to the AI Lab!`.

**Krok 4: Przed commitem przejrzyj zmiany.**

```zsh
git status
git diff uv.lock
```

U nas `uv run` dogonił w `uv.lock` wymaganie z `pyproject.toml` (`>=3.9` na `>=3.12`). Z widoku `diff` wychodzi się klawiszem `q`.

**Krok 5: Dwie sprawy, dwa commity.**

```zsh
git add uv.lock
git commit -m "chore: sync uv.lock with requires-python 3.12"
git add src/ai_lab_warmup/welcome.py
git commit -m "feat: add welcome script"
```

> [!CAUTION]
> 🔴 **Koszt:** 0 zł, skrypt nie woła żadnego API.

**Przy okazji: gdzie jest mój folder?**

```zsh
find ~ -type d -name ai-lab-warmup -not -path "*/Library/*" 2>/dev/null
```

`2>/dev/null` wyrzuca komunikaty błędów (*stderr*), np. `Operation not permitted`.

### 🧠 Sprawdź się

**1.** Czym różni się `uv run python plik.py` od `python plik.py` bez aktywowanego `.venv`?

<details>
<summary>Odpowiedź</summary>

`uv run` używa `.venv` projektu. `python` bierze pierwszego z `PATH`, bez bibliotek projektu.
</details>

**2.** Jak utworzyć gałąź na nową funkcję i od razu się przełączyć?

<details>
<summary>Odpowiedź</summary>

`git switch -c feat/krotki-opis`.
</details>

**3.** Co robi `2>/dev/null`?

<details>
<summary>Odpowiedź</summary>

Wyrzuca komunikaty błędów (stderr), zwykłe wyniki zostają.
</details>

**🔗 Powiązane:** wpisy 1, 3 i 4; do dopisania: `ruff format`.

---

## 6. Jak zainstalować rozszerzenia w VS Code i wskazać Pythona z projektu

**🎯 Kiedy tego użyć:** VS Code proponuje rozszerzenie, zaczynasz pracę z nowym językiem albo edytor widzi innego Pythona niż `uv run`.

> [!NOTE]
> 🔵 **Model mentalny.** Rozszerzenie to dodatkowe narzędzie w warsztacie, a wybór interpretera to wskazanie, z którego silnika korzysta edytor. Terminal i VS Code to dwóch kierowców: powinni mieć tę samą mapę (`.venv`).

### 🪜 Kroki

**Krok 1: Zainstaluj rozszerzenia po identyfikatorze.**

```zsh
code --install-extension ms-python.python
code --install-extension charliermarsh.ruff
```

Python od Microsoftu daje uruchamianie i wybór interpretera, Ruff pilnuje stylu i błędów.

> [!CAUTION]
> 🔴 **Bezpieczeństwo.** Rozszerzenie to kod działający z Twoimi uprawnieniami. Sprawdź wydawcę i dokładny identyfikator (*supply chain*).

> [!WARNING]
> 🟡 Przycisk *Switch to Pre-Release Version* oznacza, że masz już wersję stabilną. Nie klikaj, pre-release to wersja testowa.

**Krok 2: Sprawdź listę.**

```zsh
code --list-extensions
```

U nas obok Pythona pojawiły się `ms-python.vscode-pylance`, `ms-python.debugpy` i `ms-python.vscode-python-envs`.

**Krok 3: Otwórz folder projektu.**

```zsh
cd ~/projects/ai-lab-warmup
code .
```

**Krok 4: Wskaż interpreter.** `Cmd+Shift+P`, potem **Python: Select Interpreter** i pozycja z `.venv` (3.12).

> [!TIP]
> 🟢 **Jak sprawdzić.** Po otwarciu pliku `.py` w prawym dolnym rogu widać `3.12` i `.venv`.

### 🧠 Sprawdź się

**1.** Co sprawdzasz przed instalacją rozszerzenia?

<details>
<summary>Odpowiedź</summary>

Wydawcę i dokładny identyfikator, bo rozszerzenie działa z moimi uprawnieniami.
</details>

**2.** Po co wskazywać interpreter z `.venv`?

<details>
<summary>Odpowiedź</summary>

Żeby edytor widział tego samego Pythona i te same biblioteki co `uv run`.
</details>

**3.** Jak wyświetlić zainstalowane rozszerzenia z terminala?

<details>
<summary>Odpowiedź</summary>

`code --list-extensions`.
</details>

**🔗 Powiązane:** wpisy 3 i 5.

## Po merge'u: sprzątanie

**Jak ściągnąć zmiany i usunąć gałąź?**

```bash
git switch main && git pull && git branch -d nazwa-galezi
```

**Git nie chce przełączyć gałęzi. Co robić?**

Najpierw `git status`, potem `git diff plik`. Użyj `git restore plik` tylko, gdy zmiany na pewno są zbędne.

**Uważaj:** `git restore` kasuje niezacommitowane zmiany bezpowrotnie.

## 2026-12-15: HTTP i pierwsze wywołanie API (httpx)

### Co się dzieje, gdy skrypt "pyta API o dane"?
Wysyła **żądanie** (metoda, URL, nagłówki, opcjonalnie body) i dostaje **odpowiedź** (kod statusu, nagłówki, body). Analogia: list polecony do urzędu i odpowiedź z urzędu.

### Kody statusu
- 2xx: sukces (200 OK)
- 4xx: błąd po stronie klienta, czyli Twojego żądania (404 Not Found)
- 5xx: błąd po stronie serwera (500, 503)

> Zwróć uwagę: `httpx` NIE rzuca błędu przy 4xx/5xx. Bez `response.raise_for_status()` dostajesz cichy, pusty wynik (np. `{}`) i błąd wychodzi dopiero później.

### `.text` vs `.json()`
`.text` to surowy tekst, `.json()` to sparsowany słownik Pythona (`dict`). `["title"]` działa dopiero na `dict`.

### Komendy
| Co chcę zrobić | Komenda |
|---|---|
| Dodać bibliotekę | `uv add httpx` |
| Uruchomić skrypt w środowisku projektu | `uv run python scripts/first_call.py` |
| Nowa gałąź i przełączenie (zmiany w plikach idą z Tobą) | `git switch -c feat/nazwa` |
| Pierwszy push gałęzi (zapamiętuje upstream) | `git push -u origin feat/nazwa` |
| Zmienić nazwę gałęzi (przed pushem) | `git branch -m nowa-nazwa` |
| Zobaczyć, co weszło do commita | `git show --stat` |
| Cofnąć ostatni commit, zostawić zmiany | `git reset --soft HEAD~1` |
| Wyjąć plik z poczekalni | `git restore --staged plik` |
| Usunąć zmergowaną gałąź lokalnie | `git branch -d nazwa` |

> Zwróć uwagę:
> - `HEAD~1` z **tyldą**, nie z myślnikiem.
> - `git commit -am` zabiera WSZYSTKIE zmienione pliki śledzone. Przed nim sprawdź `git status`, albo dodawaj pliki po nazwie.
> - `-d` odmawia usunięcia niezmergowanej gałęzi (kosz), `-D` kasuje bez pytania (niszczarka).
> - Plik tekstowy powinien kończyć się znakiem nowej linii.

### Bezpieczeństwo i koszt
- Odpowiedź z zewnętrznego API to niezaufane dane. Przy podaniu jej do LLM-a grozi prompt injection.
- Koszt LLM = (tokeny wejściowe × cena + tokeny wyjściowe × cena) × liczba uruchomień. Loguj koszt runu.

## 2026-12-17: Funkcja `fetch_todo`: timeout, wyjątki i sprzątanie po PR

### Czemu `raise_for_status()` zamiast `if/else` ze zwracaniem błędu?
Funkcja, która przy błędzie zwraca `{"error": ...}`, przemyca awarię w miejscu, gdzie wywołujący oczekuje danych, i ten nie odróżni jednego od drugiego. Zasada **fail loudly**: błąd ma wyglądać jak błąd, czyli wyjątek. `raise_for_status()` rzuca `HTTPStatusError` dla każdego 4xx i 5xx, a przy 2xx nic nie robi.

```python
def fetch_todo(todo_id: int) -> dict:
    url = f"https://jsonplaceholder.typicode.com/todos/{todo_id}"
    response = httpx.get(url, timeout=10.0)
    response.raise_for_status()
    return response.json()
```

> [!IMPORTANT]
> 🟣 **Zasada.** Po każdym żądaniu `raise_for_status()`. Funkcja zwraca dane albo rzuca wyjątek, nigdy "dane z błędem w środku".

### Dwa rodzaje problemów z wywołaniem API
Analogia: listonosz.

| Co się stało | Przykład | Wyjątek w `httpx` |
|---|---|---|
| Listonosz nie dojechał (brak odpowiedzi) | brak sieci, serwer milczy | `RequestError`, m.in. `TimeoutException` (`ConnectTimeout`) |
| Dojechał ze złą wiadomością (jest odpowiedź, status 4xx/5xx) | 404, 500 | `HTTPStatusError` |

Oba siedzą pod wspólnym `HTTPError`, więc można je złapać razem albo osobno.

### Timeout
- `httpx` ma domyślnie 5 s bezczynności sieci i potem rzuca `TimeoutException` (sprawdzone w dokumentacji `httpx`). Jawny `timeout=10.0` to widoczna w kodzie decyzja, którą łatwo zmienić.
- Wartość to kompromis: za krótka uzna wolne, ale zdrowe odpowiedzi za awarię, za długa pozwoli martwemu serwerowi blokować skrypt.
- Rachunek: 100 wywołań martwego serwera × 10 s ≈ 17 min (przy 5 s ≈ 8 min).

> [!TIP]
> 🟢 **Jak zobaczyć timeout na własne oczy.** Tymczasowo ustaw `timeout=0.001`, zapisz plik i uruchom skrypt. Zobaczysz `httpx.ConnectTimeout: timed out`. Potem przywróć sensowną wartość.

### Komendy
| Co chcę zrobić | Komenda |
|---|---|
| Uruchomić skrypt w środowisku projektu | `uv run scripts/fetch_todo.py` |
| Założyć pusty plik i otworzyć go w VS Code | `touch scripts/plik.py && code scripts/plik.py` |
| Wrócić na `main` i ściągnąć aktualny stan | `git switch main && git pull` |
| Zobaczyć gałęzie lokalne | `git branch` |
| Usunąć zmergowaną gałąź lokalnie | `git branch -d nazwa` |

### Commity: typy Conventional Commits
Format: `typ: krótki opis` (po angielsku, w trybie rozkazującym). Najczęstsze typy: `feat` (nowa funkcja), `fix` (poprawka błędu), `docs` (dokumentacja), `refactor` (zmiana bez zmiany działania), `test`, `chore` (porządki). Opis mówi, *co zyskujesz*, np. `feat: add fetch_todo with timeout and status check`.

> [!WARNING]
> 🟡 **Na co uważać.**
> - **Kropka na karcie pliku w VS Code** = plik ma niezapisane zmiany. `uv run` czyta wersję z dysku, więc bez zapisu (Cmd+S) odpali starą wersję i np. nic nie wypisze.
> - **`git branch -d` odmawia, gdy gałąź ma commity niezmergowane do innej gałęzi.** Nie chodzi o niezacommitowane zmiany. Gałąź to etykieta na commicie: usuniesz etykietę, a commit zostanie bez nazwy.
> - **Przycisk "Delete branch" na GitHubie kasuje tylko gałąź zdalną.** Lokalna zostaje, sprawdź `git branch` i usuń ją przez `git branch -d`.
> - **`print(...)` na poziomie modułu wykonuje się przy imporcie** pliku, razem z żądaniem sieciowym. Poprawka na następną sesję: osłona `if __name__ == "__main__":`.
> - Uzasadnienie wartości `timeout` typu "tak jest w dokumentacji" nie wystarcza: przykład w dokumentacji to składnia, nie zalecenie.

### Co `.json()` robi, a czego nie
- Parsuje tekst z sieci w obiekt Pythona (`dict` lub `list`): JSON `false` to `False`, `null` to `None`.
- **Niczego nie wykonuje** (inaczej niż niebezpieczny `eval`).
- Sprawdza tylko, czy tekst jest poprawnym JSON-em, **a nie czy ma pola, których oczekujesz**.

> [!CAUTION]
> 🔴 **Bezpieczeństwo i koszt.**
> - Odpowiedź z API to niezaufane dane. Tekst z niej, podany modelowi LLM, może udawać polecenia (pośrednia **prompt injection**), więc sprawdzaj kształt i zawartość, zanim go przekażesz dalej.
> - Koszt jednego uruchomienia z LLM = tokeny × cena modelu × liczba uruchomień (tokeny wejściowe i wyjściowe mają różne ceny). Loguj koszt runu.

### 🧠 Sprawdź się

**1.** Czym różni się brak odpowiedzi od odpowiedzi ze statusem 500 i jakie wyjątki `httpx` im odpowiadają?

<details>
<summary>Odpowiedź</summary>

Brak odpowiedzi (brak sieci, timeout) to `RequestError` rzucany już przy wywołaniu. Odpowiedź z 4xx/5xx jest normalną odpowiedzią i dopiero `raise_for_status()` zamienia ją w `HTTPStatusError`.
</details>

**2.** Kiedy `git branch -d` odmówi usunięcia gałęzi i dlaczego?

<details>
<summary>Odpowiedź</summary>

Gdy gałąź ma commity, których nie ma w innej gałęzi (niezmergowane). Po usunięciu etykiety nic by już na nie nie wskazywało.
</details>

**3.** Dlaczego funkcja ma rzucać wyjątek, a nie zwracać `{"error": ...}`?

<details>
<summary>Odpowiedź</summary>

Bo wywołujący nie odróżni takiego `dict` od prawdziwych danych. Błąd ma być głośny (fail loudly).
</details>

**🔗 Powiązane:** sekcja 2026-12-15 (kody statusu, `.text` vs `.json()`) i wpis 5 (`uv run`).


## 2026-12-19: Osłona `if __name__ == "__main__":`

### Dlaczego import pliku nie powinien nic robić?
Python wykonuje plik od góry do dołu także wtedy, gdy ktoś go tylko **importuje**. Definicja funkcji jest tylko zapisywana, ale kod stojący "luzem" na poziomie modułu (np. `print(fetch_todo(1))`) odpala się od razu, razem z żądaniem sieciowym.

> [!NOTE]
> 🔵 **Model mentalny.** Każdy plik ma tabliczkę na drzwiach: zmienną `__name__`. Gdy **Ty** uruchamiasz plik wprost (`uv run scripts/fetch_todo.py`), na tabliczce stoi `"__main__"`. Gdy **inny plik** go importuje, stoi nazwa modułu (tu `"fetch_todo"`). Kod może sprawdzić tabliczkę i zrobić coś tylko przy uruchomieniu wprost.

```python
def fetch_todo(todo_id: int) -> dict:
    ...


if __name__ == "__main__":
    print(fetch_todo(1))
```

`print` ma wcięcie 4 spacji, bo należy do bloku `if`.

> [!TIP]
> 🟢 **Jak sprawdzić, że import nic nie robi.** `PYTHONPATH=scripts uv run python -c "import fetch_todo; print('import OK')"` ma wypisać **tylko** `import OK`. `PYTHONPATH=scripts` mówi Pythonowi, żeby szukał modułów także w folderze `scripts`, a `-c` wykonuje podany kod.

### Komendy
| Co chcę zrobić | Komenda |
|---|---|
| Zobaczyć tabliczkę `__name__` | dopisz na dole pliku `print(__name__)` i uruchom skrypt wprost (wypisze `__main__`) |
| Sprawdzić, że import nie ma skutków ubocznych | `PYTHONPATH=scripts uv run python -c "import moj_modul; print('import OK')"` |
| Sprzątanie po merge'u (cały zestaw) | `git switch main && git pull && git branch -d nazwa-galezi` |

> [!WARNING]
> 🟡 **Na co uważać.**
> - `__name__` i `__main__` mają **dwa podkreślniki** z każdej strony (`Shift` + klawisz `-`), nie dwa myślniki. Z myślnikami (`--name--`) Python widzi dwa minusy i zgłasza `SyntaxError`.
> - Wcięcie decyduje o tym, co należy do `if`. Linia bez wcięcia wykona się zawsze.
> - Zapisz plik (`Cmd+S`, kropka na karcie ma zniknąć), zanim go uruchomisz.
> - Diff w PR czytaj **przed** merge'em, nie po.

> [!CAUTION]
> 🔴 **Bezpieczeństwo i koszt.** Kod na poziomie modułu, który robi coś z efektem (żądanie sieciowe, zapis pliku, **wywołanie modelu LLM**), wykona się przy każdym imporcie, także gdy plik importuje narzędzie skanujące folder (testy, linter, indeksowanie edytora). Przy LLM oznacza to płatne wywołanie (tokeny × cena modelu) bez Twojej wiedzy. Akcje z efektem zawsze pod osłoną `__main__`.

### 🧠 Sprawdź się

**1.** Co zawiera `__name__`, gdy plik uruchamiasz wprost, a co, gdy ktoś go importuje?

<details>
<summary>Odpowiedź</summary>

Przy uruchomieniu wprost `"__main__"`, przy imporcie nazwę modułu (np. `"fetch_todo"`).
</details>

**2.** Co się stanie przy imporcie pliku, który ma `print(fetch_todo(1))` poza osłoną?

<details>
<summary>Odpowiedź</summary>

Wykona się od razu, wraz z żądaniem sieciowym, zanim ktokolwiek zawoła funkcję.
</details>

**3.** Czemu `--name--` daje `SyntaxError`?

<details>
<summary>Odpowiedź</summary>

Bo to dwa minusy, a nie podkreślniki. Specjalna zmienna ma po dwa podkreślniki z każdej strony.
</details>

**🔗 Powiązane:** sekcja 2026-12-17 (`fetch_todo`, timeout, wyjątki).


## 2026-12-19: Jak wyciszyć jaskrawe kolory terminala w VS Code

**🎯 Kiedy tego użyć:** tekst w terminalu (np. prompt) jest zbyt jaskrawy i męczy oczy.

> [!NOTE]
> 🔵 **Model mentalny.** Terminal nie ma własnych kolorów, tylko paletę 16 kolorów ANSI (czerwony, zielony, żółty itd.), którą ustawia motyw. Prompt mówi "wypisz to na żółto", a VS Code decyduje, jaki to dokładnie odcień. Zmieniasz odcień w palecie i zmienia się wszędzie, gdzie ten kolor jest użyty.

### 🪜 Kroki

**Krok 1: Otwórz ustawienia jako plik.** `Cmd+Shift+P`, wpisz `Open User Settings (JSON)` i wybierz **Preferences: Open User Settings (JSON)**.

**Krok 2: Dopisz blok na końcu pliku**, przed zamykającą `}`. Poprzednia linia musi kończyć się przecinkiem.

```jsonc
  "workbench.colorCustomizations": {
    "terminal.ansiYellow": "#b59f6b",
    "terminal.ansiBrightYellow": "#c8b77d"
  }
```

**Krok 3: Zapisz** (`Cmd+S`). Zmiana działa od razu.

> [!TIP]
> 🟢 **Jak sprawdzić.** Wciśnij Enter w terminalu. Nowy prompt narysuje się w wyciszonym kolorze.

> [!WARNING]
> 🟡 **Na co uważać.**
> - Brak przecinka po poprzednim wpisie albo przecinek po ostatnim zepsuje JSON. Policz pary `{ }`: każda otwierająca ma mieć zamykającą.
> - `Cmd+K` w terminalu to "wyczyść terminal". Paletę motywów otwierasz z edytora (`Cmd+K Cmd+T`) albo bezpiecznie z `Cmd+Shift+P`, wpisując `Color Theme`.
> - To ustawienie siedzi w Twoim VS Code, nie w repo, więc nie trafi do GitHuba.
> - Kolor za mocny lub za blady: zmień kod hex (ciemniejszy = niższe liczby, jaśniejszy = wyższe). Inne kolory mają analogiczne nazwy, np. `terminal.ansiRed`, `terminal.ansiGreen` (jasne wersje z `Bright`).

### 🧠 Sprawdź się

**1.** Skąd terminal bierze kolory tekstu?

<details>
<summary>Odpowiedź</summary>

Z palety 16 kolorów ANSI ustawianej przez motyw. Program (np. prompt) prosi o "żółty", a odcień wybiera VS Code.
</details>

**2.** Co oznacza `Cmd+K`, gdy fokus jest w terminalu?

<details>
<summary>Odpowiedź</summary>

Wyczyść terminal (widok znika, ale komendy i historia gałęzi nie).
</details>

**🔗 Powiązane:** sekcja 2026-12-19 (osłona `__main__`).


## 2026-12-21: `try/except` u wywołującego

### Co robi `try/except`?
> [!NOTE]
> 🔵 **Model mentalny.** Siatka pod trapezem. Wykonujesz ryzykowny kod w `try`. Jeśli nic nie poleci, `except` jest pomijany. Jeśli poleci wyjątek pasujący do tego w `except`, program skacze do `except` zamiast się wywrócić.

```python
if __name__ == "__main__":
    try:
        todo = fetch_todo(1)
        print(todo)
    except httpx.HTTPError as error:
        print(f"Nie udało się pobrać todo: {error}")
```

`httpx.HTTPError` to wspólny rodzic obu rodzajów problemów: `RequestError` (brak odpowiedzi, np. timeout) i `HTTPStatusError` (zły status z `raise_for_status()`). `as error` daje dostęp do treści wyjątku, np. `Client error '404 Not Found' for url ...`.

### Gdzie łapać wyjątek?
> [!IMPORTANT]
> 🟣 **Zasada.** Łap wyjątek **tam, gdzie wiesz, co z nim zrobić**. `fetch_todo` nie wie, czy wywołujący chce ponowić, pominąć czy przerwać program, więc rzuca wyjątek (fail loudly), a `try/except` stoi u wywołującego.

Gdyby `fetch_todo` łapała błąd sama i zwracała `None`, wywołujący nie odróżniłby "nie ma takiego todo" od "serwer padł", a `None["title"]` rzuciłoby `TypeError` daleko od prawdziwej przyczyny. Analogia: pracownik magazynu zgłasza kierownikowi "brak towaru" zamiast po cichu wpisać "brak" i wrócić do pracy.

### Czego `except httpx.HTTPError` nie łapie
| Problem | Wyjątek | Dlaczego nie złapany |
|---|---|---|
| Serwer zwraca 200, ale nie-JSON (np. HTML) | `JSONDecodeError` | to nie jest błąd HTTP |
| Poprawny JSON, ale brak klucza `title` | `KeyError` | problem kształtu danych, nie sieci |
| Program po `except` kończy się kodem 0 | (brak) | harmonogram uzna, że się udało |

> [!TIP]
> 🟢 **Jak sprawdzić, że `except` działa.** Zmień `fetch_todo(1)` na `fetch_todo(99999)` (takiego todo nie ma), uruchom `uv run scripts/fetch_todo.py`. Powinieneś zobaczyć komunikat `Nie udało się pobrać todo: Client error '404 Not Found' ...`. Potem przywróć `1`.

> [!WARNING]
> 🟡 **Na co uważać.**
> - `try` i `except` mają to samo wcięcie, a ich ciała o poziom głębiej.
> - `except` bez konkretnego typu (gołe `except:`) łapie wszystko, także błędy w Twoim kodzie, i je ukrywa. Zawsze podawaj typ.
> - `git branch -d` nie usunie gałęzi, na której stoisz: najpierw `git switch main`.

> [!CAUTION]
> 🔴 **Bezpieczeństwo i koszt.**
> - Komunikat błędu może zawierać adres URL i fragmenty odpowiedzi, więc nie wypisuj go bezmyślnie tam, gdzie widzą go inni.
> - Retry (ponawianie nieudanych żądań) mnoży koszt: liczba prób × cena wywołania (przy LLM tokeny × cena modelu × liczba prób). Zawsze **limit prób** i przerwy między próbami, inaczej awaria serwera zamienia się w lawinę wywołań.

### 🧠 Sprawdź się

**1.** Dlaczego `try/except` stoi u wywołującego, a nie wewnątrz `fetch_todo`?

<details>
<summary>Odpowiedź</summary>

Bo tylko wywołujący wie, co zrobić z błędem (ponowić, pominąć, przerwać). Łapanie wewnątrz funkcji ukrywa przyczynę i zamienia błąd w pozornie poprawne dane (`None`).
</details>

**2.** Jakie dwa rodzaje wyjątków obejmuje `httpx.HTTPError`?

<details>
<summary>Odpowiedź</summary>

`RequestError` (brak odpowiedzi, np. timeout) i `HTTPStatusError` (odpowiedź ze statusem 4xx/5xx po `raise_for_status()`).
</details>

**3.** Co się stanie, gdy serwer zwróci status 200 z HTML-em zamiast JSON-a?

<details>
<summary>Odpowiedź</summary>

`.json()` rzuci `JSONDecodeError`, którego `except httpx.HTTPError` nie złapie, więc program wywali się stosem błędów.
</details>

**🔗 Powiązane:** sekcja 2026-12-17 (fail loudly, wyjątki `httpx`) i 2026-12-19 (osłona `__main__`).
