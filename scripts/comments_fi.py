"""Finnish replacements for comment blocks and cleanup."""

import re

POST_REPLACEMENTS = [
    (
        "Intymus gyvenimas žlugo. Ji dažnai negalėjo susivaldyti skausmo lovoje su manimi, ir mūsų seksas virto kankynėmis.",
        "Intiimi elämä romahti. Hän ei usein voinut hallita kipua sängyssä kanssani, ja seksistämme tuli kidutusta.",
    ),
    (
        "Ačiū hintaan šį straipsnį! Mano mama metų metais kentėjo nuo šlapimo nelaikymo ir nuolatinio\n\t\t\t\t\t\t\t\t\t\t\t\t\tdegimo. Jai buvo gėda išeiti iš namų. Tilasin jai",
        "Kiitos tästä artikkelista! Äitini kärsi vuosien ajan virtsankarkuruudesta ja jatkuvasta polttavasta tunteesta. Hän häpesi lähteä kotoa. Tilasin hänelle",
    ),
    (
        "ir jau po kelių dienų ji pradėjo jaustis daug geriau.\n\t\t\t\t\t\t\t\t\t\t\t\t\tDabar ji neturi pratekėjimų ir normaliai eina į tualetą.\n\t\t\t\t\t\t\t\t\t\t\t\t\tTai tikras palengvėjimas!",
        "ja jo muutaman päivän kuluttua hän alkoi voida paljon paremmin. Nyt hänellä ei ole vuotoja eikä hän käy vessassa normaalisti. Se on todellinen helpotus!",
    ),
    (
        "«<a href=\"#\" style=\"color: skyblue;\">Optocontrol</a>» tikrai veikia! Dalyvavau bandomojoje grupėje, ir rezultatai\n\t\t\t\t\t\t\t\t\t\t\t\t\tmane nustebino. Turėjau kasdienius pratekėjimus, net negalėjau\n\t\t\t\t\t\t\t\t\t\t\t\t\tjuoktis be baimės. Jau po dviejų savaičių problema visiškai\n\t\t\t\t\t\t\t\t\t\t\t\t\tišnyko. Dabar vėl galiu gyventi ramiai!",
        "«<a href=\"#\" style=\"color: skyblue;\">Optocontrol</a>» todella toimii! Osallistuin koehenkilöryhmään, ja tulokset yllättivät minut. Minulla oli päivittäisiä vuotoja, en edes voinut nauraa pelkäämättä. Jo kahden viikon kuluttua ongelma hävisi kokonaan. Nyt voin taas elää rauhallisesti!",
    ),
    (
        "Ystäväni kertoi minulle tuotteesta <a href=\"#\" style=\"color: skyblue;\">Optocontrol</a>. Iš pradžių netikėjau. Bet kai\n\t\t\t\t\t\t\t\t\t\t\t\t\tpamačiau, kaip ji galėjo vaikščioti su manimi nesustodama\n\t\t\t\t\t\t\t\t\t\t\t\t\tkas 5 minutes eiti į tualetą, nusprendžiau išbandyti.\n\t\t\t\t\t\t\t\t\t\t\t\t\tBuvau šokiruota! Jau pirmą savaitę neturėjau jokių\n\t\t\t\t\t\t\t\t\t\t\t\t\tpratekėjimų, net naktį.",
        "Ystäväni kertoi minulle tuotteesta <a href=\"#\" style=\"color: skyblue;\">Optocontrol</a>. Aluksi en uskonut. Mutta kun näin, kuinka hän saattoi kävellä kanssani pysähtymättä vessaan 5 minuutin välein, päätin kokeilla. Olin järkyttynyt! Jo ensimmäisellä viikolla minulla ei ollut vuotoja, edes yöllä.",
    ),
    (
        "«<a href=\"#\" style=\"color: skyblue;\">Optocontrol</a>» neįtikėtinas! Metų metais bijojau prarasti kelis lašus\n\t\t\t\t\t\t\t\t\t\t\t\t\tčiaudant ar pakeldama ką nors sunkaus. 45 metų jaučiausi\n\t\t\t\t\t\t\t\t\t\t\t\t\tsena. Naudoju šį preparatą jau mėnesį ir nuoširdžiai galiu pasakyti,\n\t\t\t\t\t\t\t\t\t\t\t\t\tkad mano gyvenimas visiškai pasikeitė!",
        "«<a href=\"#\" style=\"color: skyblue;\">Optocontrol</a>» uskomaton! Vuosien ajan pelkäsin menettäväni muutaman pisaran aivistaessani tai nostaessani jotain painavaa. 45-vuotiaana tunsin olevani vanha. Olen käyttänyt tätä valmistetta jo kuukauden ja voin vilpittömästi sanoa, että elämäni on muuttunut täysin!",
    ),
    (
        "Tilasin <a href=\"#\" style=\"color: skyblue;\">Optocontrol</a> praėjusį mėnesį akcijos metu ir vis dar negaliu patikėti\n\t\t\t\t\t\t\t\t\t\t\t\t\trezultatais. Daugiau nenaudoju įklotinių kasdien, neturiu\n\t\t\t\t\t\t\t\t\t\t\t\t\tnemalonaus kvapo ir miegu visą naktį, nepabundama. Aš\n\t\t\t\t\t\t\t\t\t\t\t\t\tatgavau kontrolę ir pasitikėjimą savimi. Nuoširdžiai rekomenduoju!",
        "Tilasin <a href=\"#\" style=\"color: skyblue;\">Optocontrol</a> viime kuussa kampanjan aikana enkä vieläkään voi uskoa tuloksia. En enää käytä siteitä päivittäin, minulla ei ole epämiellyttävää hajua ja nukun koko yön heräämättä. Sain hallinnan ja itseluottamuksen takaisin. Suosittelen vilpittömästi!",
    ),
    (
        "Tai tikrai veikia. Rekomenduoju nuoširdžiai. Nusprendžiau išbandyti po\n\t\t\t\t\t\t\t\t\t\t\t\t\ttos, kai perskaičiau šį straipsnį. Rezultatas: pilna kontrolė,\n\t\t\t\t\t\t\t\t\t\t\t\t\tjokių pratekėjimų, jokios baimės! Anksčiau tekdavo naudotis\n\t\t\t\t\t\t\t\t\t\t\t\t\tįklotinėmis kasdien. Dabar einu kursą su pilnu pasitikėjimu!",
        "Se todella toimii. Suosittelen vilpittömästi. Päätin kokeilla luettuani tämän artikkelin. Tulos: täysi hallinta, ei vuotoja, ei pelkoa! Aiemmin jouduin käyttämään siteitä päivittäin. Nyt suoritan kurssin täydellä luottamuksella!",
    ),
    (
        "Pradėjau naudoti prieš dvi dienas. Spaudimo pojūtis išnyko,\n\t\t\t\t\t\t\t\t\t\t\t\t\tjaučiuosi daug lengviau ir ramiau. Poveikis jau pastebimas!\n\t\t\t\t\t\t\t\t\t\t\t\t\tParašysiu dar kartą, kai baigsiu kursą.",
        "Aloin käyttää kahta päivää sitten. Paineen tunne hävisi, tunnen oloni paljon kevyemmäksi ja rauhallisemmaksi. Vaikutus on jo havaittavissa! Kirjoitan uudelleen, kun olen suorittanut kurssin loppuun.",
    ),
    (
        "Pirkau seseriai. Ji nuolat hintaanimta darbu ir negalėjo pati\n\t\t\t\t\t\t\t\t\t\t\t\t\tsusitvarkyti su problema. Kol kas rezultatai tiesiog nuostabūs: nebėra\n\t\t\t\t\t\t\t\t\t\t\t\t\tpratekėjimų, ji normaliai eina į tualetą ir yra neįtikėtinai\n\t\t\t\t\t\t\t\t\t\t\t\t\tlaiminga.",
        "Ostin siskolleni. Hän on jatkuvasti kiireinen töissä eikä voinut itse selviytyä ongelmasta. Toistaiseksi tulokset ovat yksinkertaisesti upeita: ei enää vuotoja, hän käy vessassa normaalisti ja on uskomattoman onnellinen.",
    ),
    (
        "Nuoširdžiai ačiū! Mūsų mieste net nėra urologo, o šeimos gydytojas negalėjo\n\t\t\t\t\t\t\t\t\t\t\t\t\tman padėti. Radau informaciją apie šį preparatą ir hintaansakiau\n\t\t\t\t\t\t\t\t\t\t\t\t\tjį. Pasisekė pasinaudoti akcija! Rezultatas neįtikėtinas!\n\t\t\t\t\t\t\t\t\t\t\t\t\tRekomenduoju visoms moterims!",
        "Vilpitön kiitos! Kaupungissamme ei edes ole urologia, eikä terveyskeskuksen lääkäri voinut auttaa minua. Löysin tietoa tästä valmisteesta ja tilasin sen. Sain onneksi hyödyntää kampanjan! Tulos on uskomaton! Suosittelen kaikille naisille!",
    ),
    (
        "Mielos merginos, linkiu jums tokios pat džiaugsmo, kaip man. Po mėnesio visiškai\n\t\t\t\t\t\t\t\t\t\t\t\t\tpamiršau pratekėjimus ir nuolatinę baimę. Nuoširdžiai ačiū šio preparato kūrėjams\n\t\t\t\t\t\t\t\t\t\t\t\t\tir komandai, kuri padarė šią kampaniją įmanoma!\n\t\t\t\t\t\t\t\t\t\t\t\t\tLinkiu didelės sėkmės visoms moterims!",
        "Rakkaat naiset, toivon teille samanlaista iloa kuin minulla. Kuukauden kuluttua unohdin kokonaan vuodot ja jatkuvan pelon. Vilpitön kiitos tämän valmisteen tekijöille ja tiimille, joka teki tämän kampanjan mahdolliseksi! Toivotan suurta menestystä kaikille naisille!",
    ),
    (
        "Erittäin tyytyväinen <a href=\"#\" style=\"color: skyblue;\">Optocontrol</a>. Jaučiuosi puikiai, geriau miegu, išnyko skausmai\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tpilvo apačioje, o degimo pojūtis jau praeityje. Ir svarbiausia:\n\t\t\t\t\t\t\t\t\t\t\t\t\t\teinu į tualetą kasdien be jokių sunkumų! Tikrai veiksmingas\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tpreparatas!",
        "Erittäin tyytyväinen <a href=\"#\" style=\"color: skyblue;\">Optocontrol</a>-tuotteeseen. Voin erinomaisesti, nukun paremmin, alavatsakivut hävisivät ja polttava tunne on jo menneisyydessä. Ja tärkeintä: käyn vessassa päivittäin ilman vaikeuksia! Todella tehokas valmiste!",
    ),
    (
        "Perskaičiau atsiliepimus ir supratau, kad man irgi reikia šio preparato.\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tUžsakysiu jau šiandien.",
        "Luin arvostelut ja ymmärsin, että tarvitsen minäkin tätä valmistetta. Tilaan jo tänään.",
    ),
    (
        "Paskutiniais mėnesiais turėjau dažnus pratekėjimus ir nuolatinį degimo pojūtį.\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tAtrodė, niekas nepadeda. Ystäväni kertoi minulle tuotteesta\n\t\t\t\t\t\t\t\t\t\t\t\t\t\t<a href=\"#\" style=\"color: skyblue;\">Optocontrol</a> — ir jau netrukus po kurso pradžios diskomfortas\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tišnyko, o kontrolė visiškai sugrįžo.",
        "Viime kuukausina minulla oli usein vuotoja ja jatkuva polttava tunne. Näytti siltä, ettei mikään auta. Ystäväni kertoi minulle tuotteesta <a href=\"#\" style=\"color: skyblue;\">Optocontrol</a> — ja jo pian kurssin alun jälkeen epämukavuus hävisi ja hallinta palasi täysin.",
    ),
    (
        "Naudoju kasdien 😊 Prieš tris savaites turėjau pratekėjimus\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tbeveik kasdien, o šiandien galiu ramiai eiti į darbą\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tbe baimės! Taigi taip, tai tikrai veikia! 💧",
        "Käytän päivittäin 😊 Kolme viikkoa sitten minulla oli vuotoja melkein joka päivä, ja tänään voin mennä rauhallisesti töihin pelkäämättä! Eli kyllä, se todella toimii! 💧",
    ),
    (
        "Ačiū hintaan naudingus patarimus! Labai svarbu, kad moterys, kenčiančios nuo šios\n\t\t\t\t\t\t\t\t\t\t\t\t\tproblemos, galėtų tai perskaityti ir shintaaninoti ką nors naujo. Turėjau\n\t\t\t\t\t\t\t\t\t\t\t\t\tšlapimo nelaikymą daugiau nei 15 metų, lankiausi pas dešimtis gydytojų\n\t\t\t\t\t\t\t\t\t\t\t\t\tir bandžiau daug gydymo metodų. Be abejo, hintaansakysiu\n\t\t\t\t\t\t\t\t\t\t\t\t\tšį preparatą. Tikiuosi, kad jis ir man padės.",
        "Kiitos hyödyllisistä neuvoista! On erittäin tärkeää, että naiset, jotka kärsivät tästä ongelmasta, voivat lukea tämän ja oppia jotain uutta. Minulla oli virtsankarkuruus yli 15 vuotta, kävin kymmenillä lääkäreillä ja kokeilin monia hoitomenetelmiä. Epäilemättä tilaan tämän valmisteen. Toivon, että se auttaa minuakin.",
    ),
    (
        "Turėjau sunkų šlapimo nelaikymą ir nuolatinį diskomfortą, bet dėl Optocontrol\n\t\t\t\t\t\t\t\t\t\t\t\t\tvisiškai atsikračiau problemos. Turėjau praeiti visą\n\t\t\t\t\t\t\t\t\t\t\t\t\tkursą iki galo, nes mano atvejis buvo sudėtingas, bet mano organizmas\n\t\t\t\t\t\t\t\t\t\t\t\t\tvisiškai atsistatė. Rekomenduoju visoms moterims, net profilaktikai!\n\t\t\t\t\t\t\t\t\t\t\t\t\tŠlapimo pūslės sveikatai nėra nieko geresnio.",
        "Minulla oli vakava virtsankarkuruus ja jatkuva epämukavuus, mutta Optocontrolin ansiosta pääsin ongelmasta kokonaan eroon. Minun piti suorittaa koko kurssi loppuun, koska tapaukseni oli vaikea, mutta elimistöni palautui täysin. Suosittelen kaikille naisille, jopa ennaltaehkäisyyn! Virtsarakon terveydelle ei ole mitään parempaa.",
    ),
    (
        "Anksčiau ir aš turėjau problemų su šlapimo pūsle, bet niekada negirdėjau\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tapie šį preparatą. Dabar tikrai jį įsiminsiu — niekada\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tnežinai, kada jis gali prireikti.",
        "Aiemminkin minulla oli ongelmia virtsarakon kanssa, mutta en koskaan ollut kuullut tästä valmisteesta. Muistan sen nyt varmasti — ei koskaan tiedä, milloin sitä saattaa tarvita.",
    ),
    (
        "Niekada nebūčiau pagalvojusi, kad pati susidursiu su šia problema... Nežinojau,\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tką daryti, kol atsirado pratekėjimai ir degimo pojūtis.\n\t\t\t\t\t\t\t\t\t\t\t\t\t\t<a href=\"#\" style=\"color: skyblue;\">Optocontrol</a> man labai padėjo — jau kelis mėnesius neturiu\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tjokių simptomų ir miegu ramiai, be streso.",
        "En olisi koskaan voinut kuvitella kohtaavani itse tämän ongelman... En tiennyt, mitä tehdä, kunnes ilmestyi vuotoja ja polttava tunne. <a href=\"#\" style=\"color: skyblue;\">Optocontrol</a> auttoi minua paljon — jo useita kuukausia minulla ei ole ollut oireita ja nukun rauhallisesti, ilman stressiä.",
    ),
    (
        "Mano mama daug metų kentėjo nuo šlapimo nelaikymo. Buvome neviltyje,\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tbet hintaansakiau šį preparatą. Tai buvo mūsų paskutinė viltis — ir\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tjis suveikė! Jau po savaitės pratekėjimai visiškai išnyko,\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tir dabar ji vėl jaučiasi laisva ir laiminga. Nuoširdžiai\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tačiū!",
        "Äitini kärsi virtsankarkuruudesta monta vuotta. Olimme epätoivossa, mutta tilasin tämän valmisteen. Se oli viimeinen toivomme — ja se toimi! Jo viikon kuluttua vuodot hävisivät kokonaan, ja nyt hän tuntee olonsa jälleen vapaaksi ja onnelliseksi. Vilpitön kiitos!",
    ),
    (
        "Patvirtinu: poveikis pastebimas jau nuo pirmų dienų — mažiau spaudimo, daugiau kontrolės\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tir vidinės ramybės. Einu pilną kursą tiksliai taip,\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tkaip nurodyta instrukcijoje.",
        "Vahvistan: vaikutus on havaittavissa jo ensimmäisistä päivistä — vähemmän painetta, enemmän hallintaa ja sisäistä rauhaa. Suoritan koko kurssin täsmälleen ohjeiden mukaisesti.",
    ),
    (
        "Naudojau jį mėnesį. Anksčiau turėjau nuolatinį diskomfortą\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tir kasdienius pratekėjimus, o dabar normaliai einu į tualetą\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tir galiu juoktis be baimės. Vėl jaučiuosi moterimi!\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tJau hintaansakiau dar vieną pakuotę.",
        "Käytin sitä kuukauden. Aiemmin minulla oli jatkuvaa epämukavuutta ja päivittäisiä vuotoja, nyt käyn vessassa normaalisti ja voin nauraa pelkäämättä. Tunnen oloni jälleen naiseksi! Tilasin jo toisen pakkauksen.",
    ),
    (
        "Minäkin tilasin «<a href=\"#\" style=\"color: skyblue;\">Optocontrol</a>» ir buvau maloniai nustebinta akcija ir greitu pristatymu\n\t\t\t\t\t\t\t\t\t\t\t\t\t\t— jis atėjo vos per 2 dienas! Naudoju jį jau mėnesį,\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tlaikydamasi gydytojo rekomendacijų, ir rezultatai neįtikėtini:\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tšlapimo nelaikymas visiškai išnyko, o degimo pojūtis praeityje.\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tNegaliu patikėti, koks veiksmingas šis preparatas!",
        "Minäkin tilasin «<a href=\"#\" style=\"color: skyblue;\">Optocontrol</a>» ja olin iloisesti yllättynyt kampanjasta ja nopeasta toimituksesta — se saapui vain 2 päivässä! Olen käyttänyt sitä jo kuukauden lääkärin suositusten mukaisesti, ja tulokset ovat uskomattomat: virtsankarkuruus hävisi kokonaan ja polttava tunne on menneisyyttä. En voi uskoa, kuinka tehokas tämä valmiste on!",
    ),
    (
        "«Optocontrol»\n\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\tuż",
        "«Optocontrol»\n\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\thintaan",
    ),
    (
        "«Cystolax»\n\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\tuż",
        "«Optocontrol»\n\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\thintaan",
    ),
    ("Cystolax", "Optocontrol"),
    ("140 EUR", "140 euroa"),
    ("29 EUR", "29 euroa"),
    ("GAUTI", "HANKI"),
]


def apply_post_replacements(content: str) -> str:
    for src, dst in POST_REPLACEMENTS:
        content = content.replace(src, dst)

    regex_replacements = [
        (r"Nuoširdžiai ačiū! Mūsų mieste net nėra urologo, o šeimos gydytojas negalėjo\s+man padėti\. Radau informaciją apie šį preparatą ir hintaansakiau\s+jį\. Pasisekė pasinaudoti akcija! Rezultatas neįtikėtinas!\s+Rekomenduoju visoms moterims!",
         "Vilpitön kiitos! Kaupungissamme ei edes ole urologia, eikä terveyskeskuksen lääkäri voinut auttaa minua. Löysin tietoa tästä valmisteesta ja tilasin sen. Sain onneksi hyödyntää kampanjan! Tulos on uskomaton! Suosittelen kaikille naisille!"),
        (r"Mielos merginos, linkiu jums tokios pat džiaugsmo, kaip man\. Po mėnesio visiškai\s+pamiršau pratekėjimus ir nuolatinę baimę\. Nuoširdžiai ačiū šio preparato kūrėjams\s+ir komandai, kuri padarė šią kampaniją įmanoma!\s+Linkiu didelės sėkmės visoms moterims!",
         "Rakkaat naiset, toivon teille samanlaista iloa kuin minulla. Kuukauden kuluttua unohdin kokonaan vuodot ja jatkuvan pelon. Vilpitön kiitos tämän valmisteen tekijöille ja tiimille, joka teki tämän kampanjan mahdolliseksi! Toivotan suurta menestystä kaikille naisille!"),
        (r"Ačiū hintaan naudingus patarimus! Labai svarbu, kad moterys, kenčiančios nuo šios\s+problemos, galėtų tai perskaityti ir shintaaninoti ką nors naujo\. Turėjau\s+šlapimo nelaikymą daugiau nei 15 metų, lankiausi pas dešimtis gydytojų\s+ir bandžiau daug gydymo metodų\. Be abejo, hintaansakysiu\s+šį preparatą\. Tikiuosi, kad jis ir man padės\.",
         "Kiitos hyödyllisistä neuvoista! On erittäin tärkeää, että naiset, jotka kärsivät tästä ongelmasta, voivat lukea tämän ja oppia jotain uutta. Minulla oli virtsankarkuruus yli 15 vuotta, kävin kymmenillä lääkäreillä ja kokeilin monia hoitomenetelmiä. Epäilemättä tilaan tämän valmisteen. Toivon, että se auttaa minuakin."),
        (r"Turėjau sunkų šlapimo nelaikymą ir nuolatinį diskomfortą, bet dėl Optocontrol\s+visiškai atsikračiau problemos\. Turėjau praeiti visą\s+kursą iki galo, nes mano atvejis buvo sudėtingas, bet mano organizmas\s+visiškai atsistatė\. Rekomenduoju visoms moterims, net profilaktikai!\s+Šlapimo pūslės sveikatai nėra nieko geresnio\.",
         "Minulla oli vakava virtsankarkuruus ja jatkuva epämukavuus, mutta Optocontrolin ansiosta pääsin ongelmasta kokonaan eroon. Minun piti suorittaa koko kurssi loppuun, koska tapaukseni oli vaikea, mutta elimistöni palautui täysin. Suosittelen kaikille naisille, jopa ennaltaehkäisyyn! Virtsarakon terveydelle ei ole mitään parempaa."),
        (r"Anksčiau ir aš turėjau problemų su šlapimo pūsle, bet niekada negirdėjau\s+apie šį preparatą\. Dabar tikrai jį įsiminsiu — niekada\s+nežinai, kada jis gali prireikti\.",
         "Aiemminkin minulla oli ongelmia virtsarakon kanssa, mutta en koskaan ollut kuullut tästä valmisteesta. Muistan sen nyt varmasti — ei koskaan tiedä, milloin sitä saattaa tarvita."),
        (r"Niekada nebūčiau pagalvojusi, kad pati susidursiu su šia problema\.\.\. Nežinojau,\s+ką daryti, kol atsirado pratekėjimai ir degimo pojūtis\.\s+<a href=\"#\" style=\"color: skyblue;\">Optocontrol</a> man labai padėjo — jau kelis mėnesius neturiu\s+jokių simptomų ir miegu ramiai, be streso\.",
         "En olisi koskaan voinut kuvitella kohtaavani itse tämän ongelman... En tiennyt, mitä tehdä, kunnes ilmestyi vuotoja ja polttava tunne. <a href=\"#\" style=\"color: skyblue;\">Optocontrol</a> auttoi minua paljon — jo useita kuukausia minulla ei ole ollut oireita ja nukun rauhallisesti, ilman stressiä."),
        (r"Mano mama daug metų kentėjo nuo šlapimo nelaikymo\. Buvome neviltyje,\s+bet hintaansakiau šį preparatą\. Tai buvo mūsų paskutinė viltis — ir\s+jis suveikė! Jau po savaitės pratekėjimai visiškai išnyko,\s+ir dabar ji vėl jaučiasi laisva ir laiminga\. Nuoširdžiai\s+ačiū!",
         "Äitini kärsi virtsankarkuruudesta monta vuotta. Olimme epätoivossa, mutta tilasin tämän valmisteen. Se oli viimeinen toivomme — ja se toimi! Jo viikon kuluttua vuodot hävisivät kokonaan, ja nyt hän tuntee olonsa jälleen vapaaksi ja onnelliseksi. Vilpitön kiitos!"),
        (r"Patvirtinu: poveikis pastebimas jau nuo pirmų dienų — mažiau spaudimo, daugiau kontrolės\s+ir vidinės ramybės\. Einu pilną kursą tiksliai taip,\s+kaip nurodyta instrukcijoje\.",
         "Vahvistan: vaikutus on havaittavissa jo ensimmäisistä päivistä — vähemmän painetta, enemmän hallintaa ja sisäistä rauhaa. Suoritan koko kurssin täsmälleen ohjeiden mukaisesti."),
        (r"Naudojau jį mėnesį\. Anksčiau turėjau nuolatinį diskomfortą\s+ir kasdienius pratekėjimus, o dabar normaliai einu į tualetą\s+ir galiu juoktis be baimės\. Vėl jaučiuosi moterimi!\s+Jau hintaansakiau dar vieną pakuotę\.",
         "Käytin sitä kuukauden. Aiemmin minulla oli jatkuvaa epämukavuutta ja päivittäisiä vuotoja, nyt käyn vessassa normaalisti ja voin nauraa pelkäämättä. Tunnen oloni jälleen naiseksi! Tilasin jo toisen pakkauksen."),
    ]
    for pattern, replacement in regex_replacements:
        content = re.sub(pattern, replacement, content, flags=re.MULTILINE)

    return content
