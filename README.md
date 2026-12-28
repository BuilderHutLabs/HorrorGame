# Ostatki: trzy noce

Horror z perspektywy pierwszej osoby, w przeglądarce, po polsku. Działa na telefonie (pion) i na komputerze, najlepiej w słuchawkach.

To nowa, osobna wersja gry, na gałęzi `trzy-noce`. Dotychczasowa gra jest na gałęzi `main`
i pod adresem [builderhutlabs.github.io/HorrorGame](https://builderhutlabs.github.io/HorrorGame/).

Rok 1934. „Potrzebny zegarmistrz na trzy noce”, od niedzieli do wtorku. Pałac jest ruiną, a w świetle lampy wciąż trwa bal
z 1914 roku. Gotowa jest **niedziela**; poniedziałek i wtorek dopiero powstaną.

- Lampa pokazuje tamtą noc: całe schody, zapalone świece, gości przy stole. Kto świeci za długo, zostaje zauważony.
- Turoń jest ślepy i milczy, ale słyszy kroki, bieg i drzwi. Można stanąć bez ruchu, schować się albo zamknąć mu drzwi przed nosem.
- Drzwi otwiera się i zamyka samemu, niektóre na klucz. Znalezione rzeczy trafiają do kieszeni, można je obejrzeć z obu stron.
- Noc kończy dyżur w pracowni: jedna dźwignia i dwa wejścia.
- Trzy poziomy: Opowieść, Trzy świece i Szalone dni.

## Sterowanie

| | Telefon | Komputer |
|---|---|---|
| Chodzenie | lewy kciuk, do końca to bieg | WASD, Shift to bieg |
| Rozglądanie | prawy kciuk | mysz |
| Lampa | przycisk z płomieniem | F albo spacja |
| Użyj | przycisk na środku | E |
| Kucanie | przycisk ze strzałkami | C |
| Podpowiedź | znak zapytania | H |

Gra zapisuje się sama przez cały czas, także przy wyjściu z karty.

## Uruchomienie

To zwykłe pliki statyczne, bez budowania. Wymagany jest WebGL 2 i serwer HTTP:

    python3 -m http.server 8000

Potem otwórz `http://localhost:8000`.

## Jak to jest zrobione

- `src/` to gra: silnik obrazu na Three.js z własnymi shaderami, dźwięk w WebAudio, scenariusz w `story.js`, `poczatek.js`, `noc.js`, `strych.js` i `dyzur.js`, teksty w `text.js`.
- `tools/` to generator: Python buduje geometrię pałacu, ogrodu, przedmiotów i postaci, a program w C++ (Embree) wypieka światło
  osobno dla księżyca, nieba i świec. Wynik trafia do `assets/`. Narzędzia nie są potrzebne do grania.
- `tools/proby/` to automatyczny gracz, który przechodzi rozdziały i robi zdjęcia.
- `tools/proby/noc/` to to samo dla niedzieli: pojedyncze próby i cała noc jednym ciągiem (`n/cala.js`).
- `docs/niedziela2.md` to notatki o niedzieli, `docs/PLAN.md` o dawnej grze i narzędziach. Uwaga, zdradzają fabułę.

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
