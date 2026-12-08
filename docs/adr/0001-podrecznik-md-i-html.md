# ADR 0001: Podręcznik w Markdown, HTML generowany

- Status: przyjęta
- Data: 2026-12-05 (spisana 2026-12-08)

## Kontekst
Podręcznik aktualizuję po każdej sesji i czytam przy powtórkach.

## Opcje
1. Tylko `.md`: najprościej, ale mniej przyjemne w czytaniu.
2. `.md` jako źródło, HTML generowany: czysty diff i ładna strona, ale skrypt do utrzymania.
3. Ręczny HTML: ładnie bez skryptu, ale żmudna edycja i nieczytelny diff.

## Kryteria
1. Przejrzystość w czytaniu, łatwiejsze zapamiętywanie na powtórkach.
2. Łatwa aktualizacja i czytelny diff.

## Decyzja
Opcja 2. Źródłem jest `docs/podrecznik.md`, `docs/podrecznik.html` jest w `.gitignore`.

## Konsekwencje
- Po każdej zmianie `.md`: zapisać i uruchomić `uv run scripts/build_handbook.py`.
- HTML nie ma na GitHubie, po sklonowaniu repo trzeba go wygenerować.
- Skrypt i jego zależności trzeba utrzymywać.