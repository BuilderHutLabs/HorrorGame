# Niedziela od nowa (2026-12-27)

Po ocenie gracza: mniej podpowiedzi, bez przemowy, mroczniej, zagadkowo, elementy w stylu Granny i FNAF,
ekwipunek, klucze, drzwi do otwierania i zamykania, rzeczy dobrze widoczne, goście nie przeszkadzają w szukaniu,
Turoń bez klaskania i bez mówienia.

## Zasady
- Nic nie tłumaczy tego, co gracz sam widzi. Żadnych „myśli”. Tylko podpowiedzi o klawiszach, każda raz.
- Głos: tylko dziecko z rury (rzadko) i jeden szept „Mamo / Tato?”. Hrabia i Turoń nie mówią wcale.
- Trop zawsze jest rzeczą w świecie: list, plan, karteczka, lalka, zegary.
- Pomoc tylko na żądanie (H albo dotknięcie znaku zapytania), sama z siebie tylko na poziomie „Opowieść”.

## Dwa zagrożenia o przeciwnych regułach
- **Turoń słyszy.** Ślepy. Chodzi po całym domu po grafie punktów (src/turon.js), zostawia otwarte drzwi.
  Co 8–14 s staje i nasłuchuje: rzężenie, głowa w górę; wtedy każdy ruch niesie się dwa razy dalej. Kto stoi, tego nie ma.
  Zamknięte drzwi tłumią hałas i zatrzymują go na chwilę, zaryglowane na dłużej.
- **Hrabia widzi światło.** Po ok. 8 s podniesionej lampy staje w głębi sali; rusza się, gdy nikt na niego nie patrzy.
  Opuszczona lampa: znika od razu.

## Przebieg
0. **Podjazd**: ogłoszenie w rękach (na odwrocie „Nie jedź.”), krótkie dojście, świeca w oknach, drzwi uchylone, 19 kresek przy drzwiach.
1. **Sień**: na stoliku pali się lampa, obok list Hrabiego z zasadami i dopiskami innym pismem (tym samym, co „Nie jedź.”).
   Drzwi zatrzaskują się dopiero, gdy gracz jest daleko w środku; nie da się wyjść.
   Pierwsze podniesienie lampy: cały bal stoi bez ruchu, twarzami do gracza, Hrabia na podeście. Potem świece gasną.
2. **Noc** (jeden rozdział, stan w `G.f`, kolejność wynika z kluczy):
   kuchnia, tablica z kluczami → klucz do pracowni; pierwszy raz Turoń nad głową i na schodach →
   pracownia (baza: łóżko, lalka Zosia, plan domu, domek dla lalek pokazuje, gdzie on jest, rura go odciąga) →
   jadalnia w świetle: wszystkie miejsca zajęte poza jednym, pod kloszem klucz do pokoju dziecinnego →
   pokój Helenki: cztery lalki i puste krzesło z kartką „Zosia”; posadzić lalkę z pracowni → szept → szafa się otwiera, klucz do biblioteki →
   biblioteka, gabinet: szafka z tarczą zegara zamiast zamka, ustawić godzinę, na której stoją wszystkie zegary (23:57) →
   długa wskazówka i księga najmu (od 1915 co rok ta sama ręka, a w nazwisku coraz mniej liter) → dom się budzi, pościg: na galerię biblioteki,
   odryglować drzwi nad przepaścią, przejść po podłodze, która jest tylko w świetle → pracownia.
3. **Dyżur**: dźwignia zamyka drzwi albo klatkę na strych; domek, dzwonki, rura; do świtu.
4. **Rano**: gazeta sprzed roku z dopiskiem „Przyjadę.”, dzwoneczek w kieszeni.

Śmierć: pobudka w pracowni (przed jej otwarciem w sieni), maska leży za każdym razem bliżej; trzecia: patrzy się przez maskę na bal.
Zapis: ciągły (przedmioty, drzwi, ostatnie spokojne miejsce), także przy wyjściu z karty.

## Poprawki z 2026-12-28
- Strych (src/strych.js): wchodzi się przez otwartą kratę kręconymi schodami. Rząd walizek 1915–1932, walizka 1933 daje się otworzyć
  (świeca zapasowa, ogłoszenie), obok obrys kredą „1934”. Podczas dyżuru kto wejdzie na schody, tego Turoń łapie z góry.
- Maska w pracowni: do obejrzenia i do przyłożenia do twarzy (trzy razy, Hrabia za każdym razem bliżej).
- Domek dla lalek: widok przesuwa się palcem albo myszą, widać figurkę gracza i Turonia.
- Zegar w gabinecie: `lockMove` nie schodzi poniżej zera, więc po powrocie z zapisu wszystko daje się użyć.

## Poprawki z 2026-12-28, wieczór (po drugiej ocenie)
- Księga: podpis „Fredro, zegarmistrz(yni)” traci z roku na rok litery (Fredr, Fred, Fre, Fr, F), od 1931 zostaje sam zawód.
- Pościg po wskazówce (src/noc.js `ucieczka`): łomot w drzwi trwa 19/15/11 s zależnie od poziomu; Turoń wpada i idzie za **ostatnim hałasem**,
  nie za graczem. Po nieudanym szukaniu omija tę salę przez 75/50/28 s (`T.omija` w src/turon.js), więc nie krąży w kółko.
  Kryjówki: pod stołem i pod biurkiem (rodzaj `blat` w src/szpara.js), szafa w gabinecie. Kieliszki do rzucenia na stole i na biurku.
  Drugie wyjście, górą z galerii, zaznacza świeca, która zapala się razem z pierwszym łomotem.
- Dyżur: od pierwszej w nocy (na „Opowieści” od drugiej) figurkę Turonia w domku widać tylko w świetle lampy, po ciemku mignie sam żar oczu.
  Od trzeciej zdarzają się zwody: w pół drogi zawraca i idzie do drugiego wejścia. Raz staje w domku tuż przy figurce gracza.
- Ranek bez muzyki: kogut, ptaki, nagła cisza, gazeta pod drzwiami.

## Narzędzia i próby
- Skrypty mają na stałe wpisane ścieżki `/home/user/noce` (to repozytorium) i `/home/user/w` (katalog roboczy).
  Przygotowanie: `mkdir -p /home/user/w/{log,sh,tmp}`, potem `cp tools/proby/*.js tools/proby/sheet.py /home/user/w/` i `cp -r tools/proby/noc/* /home/user/w/`.
- Składnia modułów: `chk.sh`. Jedna próba: `PRE=x T=85 N=30 n/f.sh <port> <m|d> <rozdział> <poziom> '{flagi}' n/<skrypt>.js`.
  Cała noc: `T=300 N=60 n/f.sh 8371 d 2 1 '{"list":1,"lampa":1}' n/cala.js`.
- Wypiek światła: `bakn.sh 1.0 <wątki> <strefy>`, po nim zawsze `python3 matm.py` (pilnuje wspólnych kolorów z `mats0.json`).
- Poza repozytorium zostają surowce do pobrania od nowa (spis w docs/PLAN.md) i środowisko Pythona z bpy.
