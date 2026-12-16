# Modelis no tīkla datiem

Šajā projektā tiek analizēti tīkla ugunsmūra dati. Tiek izveidots modelis, kas pēc tīkla savienojuma parametriem prognozē savienojuma darbību `Action`.

## Datu kopa

Izmantota datu kopa **Internet Firewall Data Set**. Tā satur informāciju par tīkla savienojumiem, piemēram:

- avota portu;
- galamērķa portu;
- pārsūtīto baitu skaitu;
- nosūtīto un saņemto pakešu skaitu;
- savienojuma ilgumu;
- savienojuma darbību.

Datu avots ir norādīts failā `dati/AVOTS.txt`.

## Projekta mērķis

Projekta mērķis ir izveidot pilnu procesu:

1. nolasīt sākotnējos tīkla datus;
2. pārbaudīt un sakārtot datus;
3. izveidot tīrītu datu failu;
4. apmācīt klasifikācijas modeli;
5. salīdzināt modeli ar bāzes līniju;
6. izvērtēt, vai modeļa prognozi drīkst izmantot reālā sistēmā.

## Failu apraksts

- `dati/firewall.csv` – sākotnējā datu kopa;
- `dati/AVOTS.txt` – saite uz datu kopu un lejupielādes informācija;
- `tirisana.py` – datu tīrīšanas skripts;
- `tirs.csv` – tīrīšanas rezultātā izveidotais fails;
- `modelis.py` – modeļa apmācīšanas un pārbaudes skripts;
- `rezultati.md` – rezultātu interpretācija un pašvērtējums.

## Nepieciešamās bibliotēkas

Darbam nepieciešamas šādas Python bibliotēkas:

- `pandas`;
- `scikit-learn`.

Bibliotēku instalēšanas komanda:

```text
python -m pip install pandas scikit-learn
