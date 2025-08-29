# Mbank konwerter

NIEOFICJALNY konwerter CSV z zestawieniem operacji na koncie mbanku na inne formaty (obecnie tylko JSON).

## Dlaczego?
Jako że mBank uparcie nie chce generować zestawień dla klientów indywidualnych (i małych firm jak się też okazuje) w czytelnym cyfrowo formacie, tylko w archaicznym CSV. Napisałem skrypt czytający te wypociny i przekształcający je w JSON'a którego dużo łatwiej użyć później do czegokolwiek innego.

## Użycie
Logujemy się do swojego konta w mBanku, wybieramy Finanse -> Zestawienie operacji (WAŻNE Zestawienie a nie Listę), wybieramy okres i format CSV. Plik zapisujemy lokalnie i poddajemy konwersji do UTF-8:

```
iconv -f CP1250 -t utf-8 zestawienie.csv > zestawienie_utf.csv
```
Tak, mBank NADAL (2025.08) używa kodowania CP1250...

 A następnie konwertujemy już do JSON'a

```
./mbank-konwerter.py <nazwa_pliku.csv>
```
Skrypt wygeneruje dane na standardowe wyjście.

## Wymagania
Skrypt wymaga pythona w wersji 3.10 lub wyższej. 

## ToDo
1. Automatyczna konwersja do UTF-8
1. Czytanie danych z STDIN
1. Czyszczenie danych - obecnie pola typu "Opis operacji" zawierają dużo niepotrzebnych spacji itp. Jest to prawdopodobnie kolejna zaszłość i archaiczny sposób generowania danych.
1. Export do innych formatów niż JSON, np YAML, XML czy nawet jako gotowy plik Ledger
1. Mapowanie pól nagłówka na inne nazwy, obecnie skrypt przerzuca nazwy kolumn 1:1
1. Zwiększyć uniwersalność skryptu, obecnie działa tylko z polskimi plikami.

# mBank converter

UNOFFICIAL CSV converter with a summary of mBank account transactions into other formats (currently only JSON).

## Why?
Since mBank stubbornly refuses to generate statements for individual customers (and small businesses, as it turns out) in a digitally readable format, only in the archaic CSV format. I wrote a script that reads this garbage and converts it to JSON, which is much easier to use later for anything else.

## Usage
Log in to your mBank account, select Finance -> Summary of transactions (IMPORTANT Summary, not List), select the period and CSV format. We save the file locally and convert it to UTF-8:

```
iconv -f CP1250 -t utf-8 summary.csv > summary_utf.csv
```
Yes, mBank STILL (2025.08) uses CP1250 encoding...

And then we convert it to JSON.

```
./mbank-konverter.py <filename.csv>
```
The script will generate data to standard output.

## Requirements
The script requires Python version 3.10 or higher.

## ToDo
1. Automatic conversion to UTF-8
1. Reading data from STDIN
1. Data cleaning - currently, fields like "Operation description" contain a lot of unnecessary spaces, etc. This is probably another legacy and archaic way of generating data. 1. Export to formats other than JSON, such as YAML, XML, or even as a pre-made Ledger file.
1. Mapping header fields to other names; currently, the script renames columns 1:1.
1. Increase the universality of the script, currently it only works with Polish files.
