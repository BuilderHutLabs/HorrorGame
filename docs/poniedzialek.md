# Poniedziałek: „Imiona” (projekt i stan prac)

Plan scena po scenie przyjęty 2026-12-30. W niedzielę szukało się rzeczy, w poniedziałek szuka się imion.
Dwa straszydła (niedźwiedź, wrona) zapomniały, kim były. Prawdziwe imię je uwalnia, błędne rozjusza.

## Zasady nocy
- Rozdziały: 5 zmierzch i swobodne szukanie (`pon.js`), 6 dyżur, 7 ranek. `G.noc` 0 niedziela / 1 poniedziałek, `G.wol` rozdział ze
  swobodnym chodzeniem (2, 5), `G.str` dyżur (3, 6). Wspólne zachowanie domu (Turoń, Hrabia, niedźwiedź, nafta, podłogi) jest w `dom.js`.
- Błędne imię: straszydło wrzeszczy i ściąga Turonia, świecy nie zabiera od razu.
- Światło Hrabiego kłamie: wizytówka czytana przy nim pokazuje fałszywe imię (złoty atrament). Prawdę mówią cienie na ścianie.
- Wrona powtarza tylko to, co już padło. Za długo oświetlona kracze i ściąga Turonia.

## Łańcuch dowodów
maska → cecha (cień w świetle Hrabiego, tabliczka pod portretem w galerii, sposób chodzenia) → numerek (kieszenie w szatni) →
miejsce przy stole → imię na wizytówce (czytelne tylko w świetle lampy, więc przychodzi Hrabia).

| kto | cecha | szatnia | stół |
|---|---|---|---|
| niedźwiedź | koniuszy, kuleje na lewą nogę, laska | 7: laska na haku, recepta na lewe kolano | miejsce 7: Leon Bartnik |
| wrona | opiekunka dzieci | 12: dwie dziecięce rękawiczki różnej wielkości | miejsce 12: Aniela Dunin |
| gracz | | 19: ten sam płaszcz, osiemnaście razy | miejsce 19 |
| dziecko | | płaszczyk bez numerka | |
Pozostałe numerki (3, 9, 15…) to fałszywe tropy. Na „Szalonych dniach” numery i imiona losowe (`f.im`).

## Sceny
1. Zmierzch, pracownia: jedno tyknięcie zegara, list Hrabiego pod drzwiami, w nazwisku brakuje litery.
2. Sień: goście stoją inaczej, jeden zajmuje miejsce, gdzie gracza ostatnio złapano (`f.zl`). Fotel na obrazie pusty.
3. Szatnia: zejście pod prawym biegiem schodów w sieni, strefa `szat`. Płaszcze rozstępują się przed graczem i przed kimś, kogo nie widać.
4. Fałszywa Helenka: „Tu jestem! Tutaj!” (he12) z głębi szatni. Kto pójdzie za głosem, spotka wronę.
5. Imię niedźwiedzia. Zdejmuje maskę, mówi jedno zdanie prawdy i gaśnie; zostaje laska.
6. Błazen w fotelu na środku pustej sali balowej: tylko przy zgaszonej lampie, jedno pytanie z trzech na całą grę.
7. Imię wrony. „Szukałam obojga. Znalazłam jedno.” Oddaje klucz do nakręcania zegara (`knak`).
8. Wnętrze zegara (wieża nad strychem, strefa `tow`, drzwi `att`): podpis z 1914 roku, Hrabia w jedynych drzwiach, ucieczka po ciemku.
9. Dyżur: trzy wejścia (drzwi, krata, przejście za zegarem), dwie figurki Turonia, rura potrafi skłamać.
10. Rano: taca na klucz (oddać albo zatrzymać), w kieszeni numerki 19 i 19a.

## Stan: cała noc gotowa (2026-12-30)
Przechodzi od zmierzchu do ranka na trzech poziomach, na telefonie i na komputerze, około 9 minut dla kogoś, kto zna drogę.
Nie sprawdzono na prawdziwym telefonie ani dźwięku na słuch.

- **Moduły**: `pon.js` (cały wieczór), `imiona.js` (kto, numer, imię, fałszywe warianty, losowanie na „Szalonych dniach”), `imie.js` (kartki z imionami,
  wypowiadanie imienia, cienie, uwolnienie niedźwiedzia, maska na podłodze), `wrona.js` (głosy, krakanie, uwolnienie), `szatnia.js` (płaszcze i korytarz,
  który się rozstępuje), `blazen.js`, `wieza.js` (zegar, napis, pościg Hrabiego), `dyzurp.js` (dyżur i ranek), `dom.js` (dom wspólny dla obu nocy).
- **Cienie prawdy** (`imie.js`, `zBoku`): Hrabia staje obok gracza tak, żeby cień padł na ścianę do 6,6 m za straszydłem, z boku i nie na okno (`OKNA`).
  Dopóki cienia nie było, straszydła wybierają miejsca ze ścianą blisko za plecami (`D_.sciana`). Postać odbija się, żeby laska albo dziecko nie chowały się
  za straszydłem, a lampa w ręce gracza opuszcza się na ten czas (`L.nis`).
- **Flagi zapisu**: `nr` numerki straszydeł, `ks` przeszukane kieszenie, `kar` zabrane wizytówki, `im` jak przeczytano (z:1 kłamstwo), `cmb`/`cmw` cień widziany,
  `imb`/`imw` uwolnieni, `kn` klucz, `mech` zegar nakręcony, `pdp` napis przeczytany, `uch` po ucieczce, `pyt` pytanie do błazna, `hak`, `lsk`, `szm` dyżur.
  Po nocy `noc2` = {lat, who, kla, pyt, imb, rek, zyc, naf, eq}: z tego ma ruszyć wtorek (`kla` klucz oddany Hrabiemu, `pyt` które pytanie, `imb` czy wolny niedźwiedź).
- **Tytuł**: zawsze można wybrać noc, wyróżniona jest następna.

## Próby
- Cała noc: `REA=1.6 GZ=9 SE=600 LI=700 T=420 N=220 VP=320x200 WY=0|1 timeout 430 n/f.sh 8114 d 5 <poziom> '{}' n/pn.js`; `OD` etap startu, `DO` etap końca,
  `BEAR=0` bez uwalniania niedźwiedzia, `ZDJ=1` zdjęcia.
- Pojedyncze: `p1`–`p9` (pobudka, widoki, kieszenie, fałszywy głos, stół, imiona, cienie, uwolnienie, klucz i maska), `wr1`–`wr6` i `cb1` (wrona i cienie w naturalnych
  miejscach), `bl1`–`bl3` (błazen), `wz1`–`wz5` (wieża, ucieczka, złapanie, zamykanie drzwi za sobą), `dz1`–`dz7` (dyżur i ranek), `rek1` (rękawiczka), `po1` (półmisek),
  `so2` (sobowtór z lampą), `tyt2` (ekran tytułowy po każdej nocy).
- Bot w `pn` i `cala` jest wieczorem nieśmiertelny, ale na końcu wypisuje `ZŁAPAŁBY` (kto, gdzie i kiedy). W dyżurze ginie naprawdę (`GOD=1` to wyłącza).
  Z nieuwolnionym niedźwiedziem dyżur da się przejść, gdy odciąga się go krótkim światłem od dźwigni albo haczyka, opuszcza lampę i omija go z daleka.
- Przed wgraniem: `tools/paczka.py`, a potem te same próby na paczce (`DIR_=<katalog> n/fd.sh …`). Składanie kodu w jeden plik wyłapuje też błędy, których nie widzi `chk.sh`.

