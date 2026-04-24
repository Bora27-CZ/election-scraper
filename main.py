"""
projekt_3.py: třetí projekt do Engeto Online Python Akademie
author: Barbora Blazenková
email: barborablazenkova@icloud.com
discord: barbora_16262
"""

import sys
import csv
import requests
from bs4 import BeautifulSoup

def ziskej_soup(url: str):
    odpoved = requests.get(url)
    return BeautifulSoup(odpoved.text, "html.parser")

def ziskej_seznam_obci(url_okresu: str) -> list:
    soup = ziskej_soup(url_okresu)
    seznam = []
    radky = soup.find_all("tr")
    for radek in radky:
        cislo_td = radek.find("td", {"class": "cislo"})
        if cislo_td:
            kod = cislo_td.text
            nazev = radek.find_all("td")[1].text
            link = "https://volby.cz/pls/ps2017nss/" + cislo_td.find("a")["href"]
            seznam.append({"code": kod, "location": nazev, "link": link})
    return seznam

def ziskej_data_obce(url_obce: str) -> dict:
    soup = ziskej_soup(url_obce)
    data = {
        "registered": soup.find("td", {"headers": "sa2"}).text.replace('\xa0', ''),
        "envelopes": soup.find("td", {"headers": "sa3"}).text.replace('\xa0', ''),
        "valid": soup.find("td", {"headers": "sa6"}).text.replace('\xa0', '')
    }
    tabulky_stran = soup.find_all("table", {"class": "table"})[1:]
    for tabulka in tabulky_stran:
        radky = tabulka.find_all("tr")[2:]
        for radek in radky:
            bunky = radek.find_all("td")
            if len(bunky) > 2:
                nazev_strany = bunky[1].text
                hlasy = bunky[2].text.replace('\xa0', '')
                data[nazev_strany] = hlasy
    return data

def main():
    if len(sys.argv) != 3:
        print("Chyba: Zadej URL a nazev souboru!")
        sys.exit(1)
    url_vstup = sys.argv[1]
    soubor_vystup = sys.argv[2]
    print(f"STAHUJI DATA Z: {url_vstup}")
    obce = ziskej_seznam_obci(url_vstup)
    vsechny_vysledky = []
    for obec in obce:
        detail = ziskej_data_obce(obec["link"])
        radek = {"code": obec["code"], "location": obec["location"]}
        radek.update(detail)
        vsechny_vysledky.append(radek)
    with open(soubor_vystup, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=vsechny_vysledky[0].keys())
        writer.writeheader()
        writer.writerows(vsechny_vysledky)
    print(f"HOTOVO! Ulozeno do {soubor_vystup}")

if __name__ == "__main__":
    main()