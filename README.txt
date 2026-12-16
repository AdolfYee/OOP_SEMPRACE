# Telegram Media Archive Bot

Osobní Telegram bot napsaný v Pythonu, který slouží jako rychlý soukromý archiv fotek a videí. Umožňuje ukládat média pod vlastními klíčovými slovy (popisky) a kdykoliv je znovu vyvolat pouhým napsáním daného popisku.

## Hlavní funkce

*Ukládání fotek a videí:** Pošli botovi fotku nebo video s popiskem (*caption*) a bot si záznam uloží.
*Okamžité vyvolání:** Napiš uložený popisek jako běžnou zprávu a bot ti pošle odpovídající fotku nebo video zpět.
*Oddělení uživatelů a soukromí:** Bot reaguje výhradně v soukromých chatech a každý uživatel má vlastní izolovaný prostor (stejné popisky u dvou různých uživatelů se navzájem neovlivňují).
* Automatická správa databáze:** Při spuštění se databázová tabulka automaticky vytvoří (včetně kontroly a doplnění schématu ze starší verze).

## Příkazy bota

/start Spustí bota a zobrazí základní přehled 
/help` Zobrazí podrobný návod k používání 

## Jak bota používat

1. Otevři aplikaci **Telegram**.
2. Do vyhledávání napiš ID bota **[@cvut_opp_bot](https://t.me/cvut_opp_bot)** a otevři s ním soukromý chat.
3. Spusť příkaz `/start` pro zahájení komunikace a `/help` pro zobrazení podrobného návodu.
4. Pošli botovi fotku nebo video a do pole **Popisek** napiš klíčové slovo (např. `rozvrh` nebo `heslo wifi`).
5. Kdykoliv budeš soubor potřebovat znovu, napiš do chatu pouze daný popisek (`rozvrh`).
6. Pokud pošleš nový soubor se stejným popiskem, původní záznam se automaticky nahradí novým.


## Návod na spuštění (pro majitele bota)

Před prvním spuštěním je potřeba mít nainstalovaný **Python 3.10+**, knihovnu `python-telegram-bot` (`pip install python-telegram-bot`) a v kódu nastavený `TOKEN` od [@BotFather](https://t.me/BotFather) spolu s cestou k databázi `DATABASE`.

Samotné spuštění v terminálu (příkazovém řádku):

1. **Napiš `cd` a místo, kde se složka s botem nachází**, například:
  
   cd Desktop
  
2. **Napiš `cd` a konkrétní složku, ve které se nachází Python soubor s kódem**, například:
  
   cd TelegramBot
   
3. **Spusť bota** (nahraď `file.name.py` skutečným názvem tvého souboru):
   
   python file.name.py
   ```

Po úspěšném spuštění se v terminálu vypíše `Bot spuštěn!`