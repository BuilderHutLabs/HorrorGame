// Teksty pierwszej nocy. Kwestie mówione: id: [kto, tekst]; {a|b} = wersja dla zegarmistrzyni | dla zegarmistrza
export const WHO={zosia:'',hel:'Helenka'};
export const T={
hel1:['hel','Halo? Tu Helenka. Mów cicho, bo on słucha.'],
hel2:['hel','Masz dziś inny płaszcz. Ten jest ładniejszy.'],
he2:['hel','Tata chce, żeby zegar stał. A ja bym chciała, żeby już było jutro.'],
he3:['hel','Brakuje długiej wskazówki. Przyniesiesz?'],
he9:['hel','Idzie po nią. Zamknij się i czekaj do rana.'],
he12:['hel','Tu jestem! Tutaj!'],
he13:['hel','Nie śpisz? To dobrze. Ja też już nie śpię.'],
he14:['hel','Kogut! Słyszysz? Jest rano!'],
he15:['hel','Tu mnie nie ma. Stąd tylko mnie słychać.'],
zo1:['zosia','{Mamo|Tato}?'],
};
const H=s=>`<p class="me">${s}</p>`,G=(w,a,b)=>w==='t'?b:a;
// dziennik: [tytuł, treść, klasa]. Tylko to, co jest napisane na kartce
export const N={
ogloszenie:()=>['Ogłoszenie','<h3>Potrzebny zegarmistrz</h3><p>Na trzy noce. Od niedzieli do wtorku. Zapłata z góry.</p><p>Pałac Zawilskich w Głuszy.</p>'+H('Nie jedź.'),'print'],
ogl33:()=>['Ogłoszenie z walizki','<h3>Potrzebny zegarmistrz</h3><p>Na trzy noce. Od niedzieli do wtorku. Zapłata z góry.</p><p>Pałac Zawilskich w Głuszy.</p>'+H('Nie jedź.')+H('I tak pojedziesz.'),'print'],
list:w=>['List',`<p>${G(w,'Szanowna Pani','Szanowny Panie')},</p><p>proszę wybaczyć, że nie witam osobiście.</p><p>Zegar w sieni stoi i ma stać do wtorku. Za to płacę.</p><p>Klucz do pracowni wisi w kuchni, na tablicy. Po północy pracownię się rygluje.</p><p>Jeden z gości nie widzi. Proszę go nie wołać.</p>${H('ale słyszy')}<p>Z rur w ścianach słychać czasem głosy. Nie odpowiadamy.</p><p>Lampy nie gasimy.</p>${H('Zgaś, kiedy on patrzy.')}<p>Kolację podano. Miejsce dziewiętnaste.</p><p><i>Zawilski</i></p>`,'print'],
hakh:()=>['Karteczka z gwiazdą',H('Wyd. do stołu. Miejsce 19.'),''],
hakb:()=>['Karteczka z księżycem',H('Wzięła panienka.'),''],
karnet:w=>['Karnet balowy',H('17. Mazur: Zawilski. 18. Walc: Zawilski. 19. Ostatni: '+(w==='t'?'zegarmistrz. Nie zdążył.':'zegarmistrzyni. Nie zdążyła.'))+H('Gdy orkiestra milknie, nikt się nie rusza.'),''],
filce:()=>['Kartka z butów',H('W nich mnie nie słyszy. 1921'),''],
futeral:()=>['Kwit z futerału',H('Wydano: długą wskazówkę. Gabinet.'),''],
plan:()=>['Plan domu',H('Góra: pracownia, schody, mój pokój, Mama.')+H('Dół: Tata, książki, sień, jadalnia.')+H('Pod spodem: kuchnia.')+H('Zosia śpi u Mamy.'),''],
wizytowka:w=>['Karteczka przy talerzu',`<h3>${G(w,'Zegarmistrzyni','Zegarmistrz')}</h3><p>miejsce 19</p>`,'print'],
zosia:()=>['Karteczka przy stoliku lalek','<h3>Zosia</h3>','print'],
ksiega:w=>{const z=G(w,'zegarmistrzyni','zegarmistrz');return['Księga z gabinetu',`<p>Zegar w sieni nie chodzi. Dopilnowano.</p>`+[['1915–1917','Fredro, '+z],['1918–1920','Fredro'],['1921, 1922','Fredr'],['1923, 1924','Fred'],['1925, 1926','Fre'],['1927, 1928','Fr'],['1929, 1930','F'],['1931–1933',z],['1934',z[0].toUpperCase()+z.slice(1)]].map(([a,b])=>`<p class="old">${a}</p>`+H(b)).join(''),'print'];},
dzwignia:()=>['Kartka przy dźwigni',H('Zamyka tylko jedno naraz.')+H('Słuchaj, skąd idzie.'),''],
kucharka:w=>['Zeszyt kucharki',`<p class="old">Niedziela: żurek. Poniedziałek: karp. Wtorek: pączki.</p><p class="old">${G(w,'Zegarmistrzyni je','Zegarmistrz je')} zawsze to samo i zawsze się dziwi, skąd wiemy.</p>`,'print'],
gazeta33:()=>['Gazeta','<p class="old">Niedziela, 26 lutego 1933</p><h3>Potrzebny zegarmistrz</h3><p>Na trzy noce. Od niedzieli do wtorku. Zapłata z góry.</p><p>Pałac Zawilskich w Głuszy.</p>'+H('Przyjadę.'),'print'],
teatrzyk:()=>['Teatrzyk Helenki','<p class="old">Akt drugi będzie jutro.</p>','print'],
};
export const tx=(t,w)=>t.replace(/\{([^|}]*)\|([^}]*)\}/g,(_,a,b)=>w==='t'?b:a);
