# ADR 0001: zostawić duplikat /opt/homebrew/bin w PATH

- Status: przyjęta
- Data: 2026-11-22

## Kontekst
`/opt/homebrew/bin` występuje w `$PATH` dwa razy: na początku (z `brew shellenv` w `~/.zprofile`) i na 13. miejscu (z `/etc/paths.d/homebrew`, dodawane przez `path_helper`). Pierwszy wpis wygrywa, drugi nie ma wpływu na działanie.

## Opcje
1. Nic nie ruszać: zysk zerowy, koszt zerowy.
2. Usunąć `/etc/paths.d/homebrew`: plik systemowy, wymaga `sudo`, ryzyko nieoczekiwanych skutków.
3. Usunąć linię z `~/.zprofile`: tracimy też pozostałe zmienne z `brew shellenv` i pierwszeństwo Homebrew.

## Kryteria
Ryzyko zepsucia środowiska, koszt zmiany, realny zysk.

## Decyzja
Opcja 1: zostawiamy bez zmian.

## Konsekwencje
Lista `$PATH` pozostaje nieco nieczysta. Do ponownego rozważenia, jeśli duplikat kiedyś spowoduje realny problem.