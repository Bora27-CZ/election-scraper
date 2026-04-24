# Projekt 3: Election Scraper

Tento projekt slouží k extrahování výsledků z parlamentních voleb v roce 2017. Odkaz k prohlédnutí výsledků najdete zde: https://volby.cz/pls/ps2017nss/ps3?xjazyk=CZ

## Instalace knihoven

Knihovny, které jsou použity v kódu, jsou uloženy v souboru requirements.txt. Pro instalaci doporučuji použít nové virtuální prostředí a s nainstalovaným manažerem balíčků spustit následovně:

pip install -r requirements.txt

## Spuštění programu

Spuštění souboru main.py v rámci příkazového řádku požaduje dva povinné argumenty:

python main.py <odkaz-uzemniho-celku> <vysledny-soubor>

Následně se vám stáhnou výsledky jako soubor s příponou .csv.

## Ukázka projektu

Výsledky hlasování pro okres Prostějov:

1. argument: https://volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=12&xnumnuts=7103
2. argument: vysledky_prostejov.csv

Průběh stahování:

STAHUJI DATA Z VYBRANEHO URL: https://volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=12&xnumnuts=7103
HOTOVO! Ulozeno do vysledky_prostejov.csv

Částečný výstup:

code,location,registered,envelopes,valid,...
589268,Alojzov,205,145,144,29,0,0,9,0,5,17,4,1,1,0,0,0,5,32,0,0,6,0,0,1,1,15,0
589454,Bedihošť,834,527,524,51,0,0,28,1,13,123,2,2,14,1,0,0,6,140,0,0,26,0,0,0,0,82,1

