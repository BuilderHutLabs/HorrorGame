# OSTATKI: plan (notatki robocze, źródło prawdy po utracie kontekstu)

## Pomysł
Horror z perspektywy pierwszej osoby (telefon, pionowo). Pałac Zawilskich w Głuszy. Dwie epoki w jednym miejscu:
TERAZ (ruina, księżyc, mgła) i WTEDY (bal maskowy, ostatki, wtorek 24 lutego 1914, śnieg, setki świec).
Podniesiona latarnia = kula, w której widać i czuć WTEDY (schody całe, drzwi otwarte, staw zamarznięty). Opuszczona = TERAZ.
Światło kończy się (ładunek 16 s, rośnie po każdej części zegara, odnawia się po opuszczeniu).
Turoń: rogaty stwór z zapustów, kłapie drewnianą szczęką. W TERAZ to ciemna, zgarbiona sylwetka z popękaną czaszką, żarem w oczodołach i otwartymi żebrami; słychać kłapanie, dzwonki i kroki kopyt. Światło i hałas go wabią, ciemność i bezruch chronią.

## Prawda (odkrywana stopniowo)
- Hrabia Ambroży Zawilski zatrzymał zegar o 23:57, żeby jego córka Helena (8 lat, suchoty) nie umarła. Dopóki zegar stoi, trwa bal, nikt nie umiera i nikt nie wychodzi. Obyczaj: Turoń pada i wstaje, wtedy może przyjść wiosna. Tamtej nocy padł i nie zdążył wstać.
- Zosia (7 lat), dziecko gracza (gracz wybiera, czy mówi "Mamo", czy "Tato"), nie żyje od lat. Gracz sam wpisał ją do Księgi gości, żeby tańczyła. Co roku w ostatki wraca, spędza z nią noc i do rana zapomina. Kreski na słupie bramy = kolejne zimy (7 + liczba pętli zapisana w localStorage).
- Karteczki i kredowe ostrzeżenia są pisane ręką gracza (ta sama czcionka co dziennik).
- Turoń nie poluje: gasi latarnię, chce dokończyć noc. W finale prowadzi gracza po ciemku, a goni złote światło Hrabiego.
- Helenka (głos z rur głosowych, kołysanka) chce jutra: "Chcę, żeby już było jutro".

## Przebieg
0 Aleja i brama: samochód, wiadomość głosowa Zosi, kreski, aleja, dziedziniec, latarnia na schodach z karteczką, WIELKA FALA (cały pałac rozbłyska), Zosia w drzwiach.
1 Sień: goście zastygli patrzą na drzwi, zegar 23:57, światło gaśnie, ruina, schody tylko WTEDY.
2 Pokój Helenki: rura głosowa, domek dla lalek (żywa mapa, oko w oknie), Turoń wchodzi, kryjówka w szafie. Cel: wskazówka, serce dzwonu, klucz.
3 Wschód: Jadalnia (pierwsza maska, goście otaczają) -> kredens -> Kuchnia (pościg) -> korytarz -> palarnia -> Oranżeria (wskazówka) -> Galeria Luster (Turoń tylko w lustrach, pękające lustra) -> Sień: wskazówka na zegar.
4 Zachód: Biblioteka (regał) -> Galeria Portretów (postacie wychodzą z ram, na przemian TERAZ/WTEDY) -> Kaplica (świece jak tamtej nocy) -> Krypta (serce dzwonu, ciemność, nucenie Helenki, tabliczka "Zofia, lat 7", Księga gości) -> Sień.
5 Ogród: taras -> labirynt -> staw po lodzie 1914 -> altana (klucz, ostatnia wiadomość Zosi) -> powrót po śladach szronu Turonia.
6 Bal: wszystko WTEDY, maska z Twoim imieniem, walc z Zosią, prośba Hrabiego. Trzeba samemu zgasić latarnię. Turoń widoczny TERAZ, prowadzi. Złote światło goni. Wieża zegarowa: wybór.
Zakończenia: A Popielec (zegar bije dwanaście, wiosna, zawilce, "Usunąć wiadomość?"), B Karnawał (zostajesz, pętla, +1 kreska), C jak A, gdy zdjęto 12 masek.
Znajdźki: 12 masek (goście WTEDY; zdjęcie maski uwalnia gościa, każda ma historię).

## Układ (x wschód, z front/południe, y góra; metry)
G=1.6 parter, U=7.6 piętro, B=-2.6 piwnica, teren 0. Księżyc: kierunek do niego (-0.52,0.74,0.42).
Sień |x|<9.4 z[-6,8.8] wys 11.4; galeria U szer 2.2 (lewa, prawa, front). Schody: bieg główny |x|<2, z 2.2->-3.4 (+3.0), podest z[-6,-3.4], biegi boczne |x| 2.4->7.2 (+3.0). Zegar na ścianie z=-6, środek y=10.2.
Jadalnia x[10,21.3] z[-0.6,8.8]; Kredens x[10,21.3] z[-8.8,-1.2]; Biblioteka x[-21.3,-10] z[-1.2,8.8] dwie kondygnacje; Gabinet x[-21.3,-10] z[-8.8,-1.8].
Przedsionek |x|<9.4 z[-8.9,-6.6]; Sala balowa |x|<12.5 z[-25.3,-10.2] wys 10.4.
Galeria Luster x[22.7,41.3] z[3,8.4]; Oranżeria x[42,60] z[-6,12]; Galeria Portretów x[-41.3,-22.7]; Kaplica x[-60,-42] z[-6,12], krypta pod nią.
Piętro: Pokój Helenki x[10,21.3] z[-0.6,8.8]; Sypialnia Hrabiny x[10,21.3] z[-8.8,-1.2]; Pracownia zegarmistrza x[-21.3,-10] z[-8.8,-1.8]; wieża nad środkiem.
Kuchnia x[10,21.3] z[-8.8,8.8] y=B; korytarz pod Galerią Luster.
Dziedziniec z[9.5,50], fontanna (0,30), aleja z[50,128], brama z=128. Ogród na północ: taras z[-32,-26], labirynt x[-55,-18] z[-70,-30], staw (0,-75) r 26, wyspa z altaną.

## Technika
- tools/: generator (Python/numpy) -> piekarz światła (C++/Embree) -> paczki stref (.json: gzip w base64, i lightmapa .jpg). Światło wypiekane w 3 kanałach: R księżyc, G niebo, B świece (WTEDY).
- Powierzchnie płaskie: lightmapa; detale i meble: światło w wierzchołkach. Dynamiczne: sondy.
- Runtime: three.js r170, własne shadery (epoka mieszana kulą latarni), poświata, ziarno.
- Tekstury KTX2 (Basis ETC1S). Dźwięk: prawdziwe próbki (VCSL/VSCO CC0, ESC-50 klipy CC0), muzyka renderowana z partytury.
- Surowe zasoby poza repo: /home/user/w (bl = venv z bpy 5.2.6, src/ = makehuman, mpfb2, basisu, vcsl, vsco, esc).


## Zasady gry (ustalone)
- "W ŚWIETLE STOJĄ. PO CIEMKU IDĄ." Światło latarni zatrzymuje gości w maskach, ale wabi Turonia. Ciemność chowa przed Turoniem, ale goście wtedy idą. Turoń słyszy bieg, szkło i drzwi: nasłuchuje, przychodzi, węszy, szuka. Po ciemku wyczuwa tylko ruch z bliska. Można kucać, stać bez ruchu, schować się (szafy, konfesjonał, pranie, dziury w żywopłotach), rzucić kieliszek albo uciec do tykającego zegara, przy którym nikt nie łapie. Kto chowa się na jego oczach, tego wyciąga.
- Karteczki ręką gracza: "Podnieś ją, gdy nie ma drogi. Zgaś ją, gdy usłyszysz kłapanie.", "TU ZAWSZE SKRĘCAM ŹLE", "W ŚWIETLE STOJĄ. PO CIEMKU IDĄ.", "NIE PATRZ NA NICH DWA RAZY".
- Latarnia 16 s, odnawia się ~14 s po opuszczeniu, po częściach zegara 22/28/34 s. Zgaśnięcie na podłodze tylko-WTEDY = upadek i powrót na ostatni pewny grunt. Złapanie = zdmuchnięta latarnia, pobudka przy ostatnim tykającym zegarze.
- Wybór na starcie: Zosia mówi do Ciebie [Mama] [Tata].
- Poczta głosowa: "Mamo/Tato? Tu jest bal. Taki prawdziwy. Wszyscy mają maski… Przyjedziesz po mnie? Pan mówi, że do północy zdążysz."
- Hrabia (złota maska słońca): "Nareszcie. Proszę wejść, tylko proszę zamknąć za sobą drzwi. Zimno wpada.", "Proszę zostać. Północ nikomu jeszcze nie wyszła na dobre.", "Zabawny jest, prawda? Kłapie i kłapie."
- Helenka: "Chcę, żeby już było jutro.", "Jak ktoś tańczy, to nie słyszy, jak się go woła."
- 12 masek: bociani lekarz, kozioł, niedźwiedź, wrona, księżyc, kot, lis zegarmistrz, sowa, paw, łabędzia panna młoda 1946 ("Czekam na niego. Mówił, że wróci po wojnie."), motyl, Śmierć. Uwolniony: "Dziękuję. Która godzina?". Szepty po złapaniu: "Idź do domu.", "Śpij.", "Nie patrz."
- Zakończenia: A "Popielec" (12 uderzeń, "Już jest jutro?", "Nie musisz już po mnie przyjeżdżać.", świt, zawilce, "Czy usunąć wiadomość?" [Zachowaj]/[Usuń]); B "Karnawał" (zostajesz, pętla, kreska +1); C = A i wszystkie maski.
- Portrety: atlas paint1 2048² 4×2 całe postacie: (0,0) Hrabina, (1,0) Hrabia, dalej galeria pt0..5 = (2,0) lekarz,(3,0) kozioł,(0,1) niedźwiedź,(1,1) księżyc,(2,1) sowa,(3,1) Śmierć; paint2 te same pola, puste tła; paint3 4×2 popiersia: wrona, kot, lis, paw | łabędź, (1,1) Ty od tyłu z latarnią, (2,1) Helenka z lalką.

## Dom rusza się sam (src/duchy.js)
- Reżyser: po 20-28 s w rozdziale, potem co 26-50 s wybiera zdarzenie pasujące do miejsca. Nigdy w trakcie rozmów, scen, pościgu Turonia ani gdy gość jest bliżej niż 3,6 m. Spokojna gra: rzadziej, bez skoku w twarz.
- Zdarzenia: gora (kroki piętro wyżej w rytmie Twoich), drzwi (uchylają się i czekają), trzask, pukanie, dziecko, wydech, kaszel, kulig, palce, swiece (kandelabr zapala się sam), oczy, cien (ktoś na skraju światła, coraz bliżej). Próba w konsoli: `__du.force('oczy')`.
- Zasada: rzeczy ruszają, kiedy nikt nie patrzy, a w świetle zamierają (lalki, bujany fotel, konik, portrety). Portrety wychodzą z ram w 4. rozdziale i już nie wracają: to goście, którzy czekają na balu.
- Stałe miejsca: huśtawka na dziedzińcu (węzeł gracza), telefon Zosi wibruje drugi raz po przeczytaniu kartki, krzesło przy stole ("Usiądź": uczta z Hrabią), dzwonek HELENKA i Zosia ze świeczką na końcu korytarza, piłka schodząca po schodach, których już nie ma, akord organów, globus i książka z baśnią, fortepian w ruinie (walc, potem nuty), zegary w pracowni.
- Rzeczy do obejrzenia dodaje tabela LOOK; teksty są w `N` w text.js. Kartka zatrzymuje grę.

## Rzeczy do ręki (src/rece.js, src/rzeczy.js)
- `X.note(id)` pokazuje rzecz w dłoni, gdy jest ona w tabeli `RZ`; inaczej zwykłą kartkę. Palcem albo myszą się obraca, dwoma palcami albo kółkiem przybliża, "Odwróć" i "Odłóż" działają też klawiszami. Gra w tym czasie stoi.
- Przód i tył to rysunki na płótnie (pismo ręczne z `assets/f`) albo obrazy z `assets/r/` (robi je `tools/rece.py`). Maska to twarz wycięta z postaci, w środku wyklejona papierem z podpisem właściciela. Po zdjęciu maski gość znika, a maska trafia do dłoni.
- Na niskim ekranie (telefon bokiem) rzecz jest wyżej, żeby podpis się zmieścił.

## Biblioteka i wieża
- Schody biblioteki są proste i szerokie: z z=1,16 od x=-13 do -20, galeria na 7,0 z barierką dookoła. Na końcu balkon z lunetą (-18,2; 8,1), przy szafce katalog gości (-11,2; 8,2).
- Luneta (`src/luneta.js`): ktoś przy bramie podchodzi z każdym mrugnięciem, aż stoi po drugiej stronie szkła. Przycisk latarni pokazuje, jak goście i Turoń wchodzili w 1914. Za drugim razem przy bramie macha Zosia.
- Schody w wieży są kręcone: `spi()` i `push()` w world.js trzymają gracza między słupem a barierką, a kamera sama się obraca. Wyjście na strychu ma własną barierkę.
- Podłoga pod stopami to osobne prostokąty; próby `schody.js`, `rog.js` i `wieza2.js` obchodzą galerię, rogi sal i strych i liczą wypadnięcia.

## Goście (src/chars.js, tools/ppl.py, tools/cast.py)
- Mają szkielet i kilka póz; w ciemności widać bladą, popękaną maskę, żar w oczach i brak kogokolwiek w środku. W świetle stoją.
- Pod lodem stawu leżą płasko (`LOD` w gl.js spłaszcza wszystko, co wystaje ponad taflę), a szron topnieje wokół latarni.

## Wznowienie pracy w nowej sesji
- Skrypty mają na stałe wpisane ścieżki. Najprościej: `ln -s <katalog repo> /home/user/ostatki` i `mkdir -p /home/user/w/{log,sh,snd,tmp,mask}`, a potem `cp tools/proby/* /home/user/w/`.
- Próby: `cd /home/user/w && ./wszystkie.sh` (wszystkie rozdziały, dwa boty naraz, wyniki w `log/`). Jeden rozdział: `node g.js 8153 m '#ch=3' c3.js` (`m` telefon, `d` komputer). Start gry od rozdziału: adres z `#ch=4`, ogród i bal od środka z `#ch=5&b=2`.
- Zdjęcia: `VF=vk4.json node g.js 8153 m '#ch=3' views.js`, zestawienie `python sheet.py wynik 6 .6 nazwa1 nazwa2`. Zdarzenie na żądanie w konsoli: `__du.force('oczy')`.
- Wypiek światła: `bakeq.sh .3 <strefy>` na próbę, `bakeall.sh 1.0 4 <strefy>` na gotowo. Nigdy dwa naraz, bo wszystkie zapisują `assets/mats.json`. Potrzebne: Python z bpy, numpy, scipy, Pillow i kompilator C++ z Embree.
- Surowce do pobrania od nowa: VCSL i VSCO 2 CE (nuty i próbki), ESC-50 (tylko klipy CC0), siatka MakeHuman, ruch z bazy CMU, modele Poly Haven (`tools/dltex.py`).
- Strona: GitHub Pages z tego repozytorium. Plik `.nojekyll` jest potrzebny.
