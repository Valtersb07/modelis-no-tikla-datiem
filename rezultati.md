# Rezultātu interpretācija

## 1. Kas ir šie dati un no kurienes tie nāk?

Darbā izmantota Internet Firewall Data Set datu kopa no UCI Machine Learning Repository. Tā satur tīkla savienojumu datus, piemēram, avota portu, galamērķa portu, pārsūtīto baitu skaitu, pakešu skaitu, savienojuma ilgumu un darbību `Action`.

Kolonna `Action` norāda, kāda darbība veikta ar tīkla savienojumu. Šo kolonnu modelis mēģina prognozēt.

## 2. Kas ar datiem bija nepareizi un ko es ar tiem izdarīju?

Datu sagatavošanas laikā tika pārbaudīti kolonnu nosaukumi, tukšās vērtības, dublikāti un datu tipi. Kolonnu nosaukumiem tika noņemti liekie tukšumi, bet `Action` vērtības tika pārveidotas vienotā teksta formātā.

Pilnībā vienādās rindas tika noņemtas, lai dublikāti neietekmētu modeļa rezultātu. Skaitliskās kolonnas tika pārveidotas par skaitļiem. Trūkstošās skaitliskās vērtības tika aizvietotas ar attiecīgās kolonnas mediānu. Sākotnējais fails netika mainīts, jo sakārtotie dati tika saglabāti jaunā failā `tirs.csv`.

Sākumā bija **[ieraksti skaitli]** rindas, bet pēc tīrīšanas palika **[ieraksti skaitli]** rindas.

## 3. Ko modelis prognozē un cik labi?

Modelis prognozē tīkla savienojuma darbību `Action`, piemēram, vai savienojums ir atļauts vai bloķēts. Izmantots `RandomForestClassifier` modelis.

Modeļa precizitāte bija **0.9981 jeb 99.81%**.

Bāzes līnijas precizitāte bija **0.6549 jeb 65.49%**. Bāzes līnija vienmēr prognozē visbiežāk sastopamo atbildi.

Modelis pārspēja bāzes līniju par **34,32 procentpunktiem**, tāpēc modeļa rezultāts ir būtiski labāks par vienkāršu biežākās atbildes minēšanu. Tomēr precizitāte nenozīmē, ka modelis nekad nekļūdās.

## 4. Ko darītu reālā sistēmā?

Ja modelis prognozētu aizdomīgu tīkla savienojumu, sistēma automātiski nosūtītu brīdinājumu tīkla administratoram. Tehniķis pārbaudītu savienojuma portus, avotu un datu apjomu. Tikai pēc pārbaudes savienojumu vajadzības gadījumā bloķētu.

## 5. Kas notiek, ja modelis kļūdās?

### Nepamatota trauksme

Nepamatota trauksme nozīmē, ka drošs savienojums kļūdaini tiek uzskatīts par bīstamu. Tas var pārtraukt lietotāja darbu, bloķēt piekļuvi mājaslapai vai radīt papildu darbu tīkla administratoram.

### Nepamanīta problēma

Nepamanīta problēma nozīmē, ka bīstams savienojums kļūdaini tiek uzskatīts par drošu. Tas var ļaut ļaunprātīgai programmai piekļūt tīklam vai pārsūtīt kaitīgus datus.

Nepamanīta problēma ir sliktāka, jo tā var izraisīt drošības incidentu un ietekmēt citus datorus vai sistēmas. Tāpēc modeli izmantotu kā palīgrīku un brīdinājumu avotu, nevis kā vienīgo lēmuma pieņēmēju.

## 6. Ko ar šo modeli nedrīkst darīt?

Ar šo modeli nedrīkst automātiski bloķēt katru savienojumu, kuru tas klasificē kā aizdomīgu. Modelis dažreiz var kļūdīties, un šāda darbība var pārtraukt svarīgus tīkla pakalpojumus. Gala lēmumu vajadzētu pārbaudīt tīkla administratoram.

## Pašvērtējums

Man izdevās sagatavot tīkla datus, izveidot klasifikācijas modeli un salīdzināt tā rezultātu ar bāzes līniju.

Man neizdevās pilnībā izslēgt iespēju, ka modelis dažreiz nepareizi klasificē tīkla savienojumu.

Nākamreiz es pārbaudītu arī citus modeļus un papildus analizētu abas kļūdu kategorijas.
