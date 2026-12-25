# Ostatki

**[Zagraj](https://builderhutlabs.github.io/HorrorGame/)**, najlepiej wieczorem i w słuchawkach.

Horror z perspektywy pierwszej osoby, w przeglądarce, po polsku. Działa na telefonie (pion) i na komputerze.

Dzwoni Zosia. Jest na balu w pałacu, którego nie ma od ponad stu lat. Pałac Zawilskich istnieje w dwóch czasach naraz:
dziś to ruina, a w świetle latarni wciąż trwa ostatni wtorek karnawału 1914 roku. Bal trwa, dopóki stoi zegar.

- Podniesiona latarnia odsłania tamtą noc: całe schody, zamarznięty staw, zapalone świece.
- Goście w maskach w świetle stoją. Po ciemku idą.
- Turoń idzie do światła i do hałasu. Zdradzają go kłapanie szczęki, dzwonki i żar w oczodołach. Można mu się schować,
  stanąć po ciemku bez ruchu, uciec albo rzucić kieliszek, żeby poszedł do brzęku.
- Przy tykającym zegarze nikt Cię nie dosięgnie.
- Rzeczy bierze się do ręki i obraca. Z tyłu bywa coś dopisane.
- Dom rusza się sam: drzwi się uchylają, lalki odwracają głowy, fortepian gra, dopóki nie podejdziesz.
- 7 rozdziałów, 14 miejsc, 12 masek do znalezienia, 3 zakończenia.

## Sterowanie

| | Telefon | Komputer |
|---|---|---|
| Chodzenie | lewy kciuk, do końca to bieg | WASD, Shift to bieg |
| Rozglądanie | prawy kciuk | mysz |
| Latarnia | przycisk z płomieniem | F albo spacja |
| Użyj | przycisk na środku | E |
| Kucanie | przycisk ze strzałkami | C |
| Rzut kieliszkiem | przycisk z kieliszkiem | Q |
| Dziennik | przycisk w rogu | J albo Esc |

Gra zapisuje się sama na początku każdego rozdziału, a w ogrodzie i na balu także w środku. Gdy coś Cię złapie, budzisz się
przy ostatnim tykającym zegarze i możesz tam spokojnie odetchnąć. W dzienniku są ustawienia: jasność, głośność,
większe napisy, pełny ekran i spokojna gra (mniej strachu, wolniejsze potwory).

## Uruchomienie

To zwykłe pliki statyczne, bez budowania. Wymagany jest WebGL 2 i serwer HTTP:

    python3 -m http.server 8000

Potem otwórz `http://localhost:8000`. Strona na GitHub Pages jest budowana z gałęzi `gh-pages`, katalog `/ (root)`;
jej zawartość jest taka sama jak na `main`.

## Jak to jest zrobione

- `src/` to gra: silnik obrazu na Three.js z własnymi shaderami, dźwięk w WebAudio, scenariusz w `story*.js`, teksty w `text.js`.
- `tools/` to generator: Python buduje geometrię pałacu, ogrodu, przedmiotów i postaci, a program w C++ (Embree) wypieka światło
  osobno dla księżyca, nieba i świec. Wynik trafia do `assets/`. Narzędzia nie są potrzebne do grania.
- `tools/proby/` to automatyczny gracz, który przechodzi rozdziały i robi zdjęcia.
- `docs/PLAN.md` to notatki o fabule i zasadach. Uwaga, zdradza zakończenia.

## Źródła i licencje

Wszystkie użyte zasoby pozwalają na taką publikację.

- Meble, przedmioty i część tekstur: [Poly Haven](https://polyhaven.com), CC0.
- Instrumenty: [VCSL](https://github.com/sgossner/VCSL) i [VSCO 2 CE](https://github.com/sgossner/VSCO-2-CE), CC0. Muzyka i utwory są napisane do tej gry.
- Odgłosy: wybrane klipy CC0 ze zbioru [ESC-50](https://github.com/karolpiczak/ESC-50) oraz synteza.
- Głosy są syntetyczne: [Piper](https://github.com/OHF-Voice/piper1-gpl), polskie modele gosia, darkman i mc_speech (dane CC0), przetworzone.
- Sylwetki: siatka bazowa [MakeHuman](http://www.makehumancommunity.org), CC0. Stroje i maski są zrobione do tej gry.
- Ruch postaci: [CMU Graphics Lab Motion Capture Database](http://mocap.cs.cmu.edu), powstała ze środków NSF EIA-0196217.
- Silnik: [Three.js](https://threejs.org), MIT (`vendor/three-LICENSE.txt`).
- Pisma: Cinzel, Cormorant i Caveat, SIL Open Font License (`assets/f/OFL-*.txt`), przycięte do znaków potrzebnych w grze.
