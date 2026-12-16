TELEGRAM MEDIA ARCHIVE BOT

Osobní Telegram bot napsaný v Pythonu, který slouží jako rychlý soukromý archiv fotek a videí. Umožňuje ukládat média pod vlastními klíčovými slovy (popisky) a kdykoliv je znovu vyvolat pouhým napsáním daného popisku.


HLAVNÍ FUNKCE

- Ukládání fotek a videí: Pošli botovi fotku nebo video s popiskem a bot si záznam uloží.
- Okamžité vyvolání: Napiš uložený popisek jako běžnou zprávu a bot ti pošle odpovídající fotku nebo video zpět.
- Oddělení uživatelů a soukromí: Bot reaguje výhradně v soukromých chatech a každý uživatel má vlastní izolovaný prostor (stejné popisky u dvou různých uživatelů se navzájem neovlivňují).
- Automatická správa databáze: Při spuštění se databázová tabulka automaticky vytvoří (včetně kontroly a doplnění schématu ze starší verze).


PŘÍKAZY BOTA

/start - spustí bota a zobrazí základní přehled
/help  - zobrazí podrobný návod k používání


JAK BOTA POUŽÍVAT

1. Otevři aplikaci Telegram.
2. Do vyhledávání napiš ID bota @cvut_opp_bot (https://t.me/cvut_opp_bot) a otevři s ním soukromý chat.
3. Spusť příkaz /start pro zahájení komunikace a /help pro zobrazení podrobného návodu.
4. Pošli botovi fotku nebo video a do pole Popisek napiš klíčové slovo (např. "rozvrh" nebo "heslo wifi").
5. Kdykoliv budeš soubor potřebovat znovu, napiš do chatu pouze daný popisek ("rozvrh").
6. Pokud pošleš nový soubor se stejným popiskem, původní záznam se automaticky nahradí novým.



NÁVOD NA SPUŠTĚNÍ (pro majitele bota)

Před prvním spuštěním je potřeba mít nainstalovaný Python 3.10+ a knihovnu python-telegram-bot:

    python -m pip install python-telegram-bot

Token získáš od @BotFather (https://t.me/BotFather). Bot ho čte z proměnné prostředí BOT_TOKEN, takže token není uložený v kódu. Cesta k databázi se nastavuje v konstantě DATABASE.

1. Přejdi v terminálu do složky s botem, například:

    cd Desktop/TelegramBot

2. Nastav token.

    Windows (PowerShell):
    $env:BOT_TOKEN="tvuj_token"

    macOS / Linux:
    export BOT_TOKEN="tvuj_token"

3. Spusť bota:

    python bot_oop.py

Po úspěšném spuštění se v terminálu vypíše: Bot spuštěn!


TESTY

Projekt obsahuje základní testy v souboru test_bot.py, napsané pomocí knihovny pytest.

Spuštění testů:

    python -m pip install pytest python-telegram-bot
    python -m pytest -v

Co testy ověřují:
- test_save_and_find: uložený soubor lze znovu najít
- test_not_found: neexistující popisek vrátí None
- test_same_caption_replaces_old: nový soubor se stejným popiskem nahradí starý
- test_users_are_separate: uživatel nevidí soubory jiného uživatele
- test_inheritance: Photo a Video dědí z Media
- test_polymorphism: metoda send() se chová podle třídy objektu

Testy používají dočasnou databázi a falešnou zprávu, takže nepotřebují token ani nepracují se skutečnými daty.



