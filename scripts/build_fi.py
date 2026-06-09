#!/usr/bin/env python3
"""Generate Finnish index.html landing pages for Finland geo."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from comments_fi import apply_post_replacements
TRANSLATIONS_PATH = Path(__file__).resolve().parent / "translations_fi.json"

DOCTORS = {
    "pippa": {
        "name": "Pippa Laukka",
        "name_partitive": "Pippa Laukkaa",
        "name_allative": "Pippa Laukalle",
        "name_illative": "Pippa Laukkaan",
        "name_genitive": "Pippa Laukan",
        "vocative": "Tohtori Laukka",
        "title_with": "tohtori Pippa Laukan",
        "intro": "Pippa Laukka, 54-vuotias patologian anatomi, jolla on 27 vuoden kokemus",
        "my_name": "Nimeni on Pippa Laukka. Olen tehnyt ruumiinavauksia 27 vuoden ajan",
        "doctor_ref": "Tohtori Laukka",
        "doctor_ref_gen": "tohtori Laukan",
        "could_not_save": "Tohtori Laukka ei voinut pelastaa vaimoaan. Hän oli kuoleman partaalla.",
        "discovery": "Yönä 24. toukokuuta 2024 suorittaessaan tavanomaista ruumiinavausta tohtori Laukka teki löydön, joka muutti kaiken.",
        "meeting": "Tapasimme tohtori Laukan hänen toimistossaan Helsingin patologian anatomian laitoksella kuullaksemme tämän tarinan",
        "interview_q": "— Tohtori Laukka, kertokaa, mistä kaikki alkoi?",
        "testimonial_valentina": "«Kun Pippa Laukka kertoi minulle löydöstään, olin hämmästynyt. Outoa, että hänen työnsä antoi mahdollisuuden nähdä tämän ongelman toiselta puolelta. Kävin lääkäreillä kaksi vuotta ja kuulin erilaisia versioita, mutta tunsin heti, että tämä on totta».",
        "testimonial_galina": "«Olen äärettömän kiitollinen Pippa Laukalle. Hän tuki minua koko hoidon ajan. Hän on suuri ihminen, kirjaimen kokoinen ihminen. Hän on auttanut monia naisia kulkemaan tätä tietä. Epätoivoni sai minut luottamaan Pippa Laukkaan, enkä kadu sekuntiakaan, että valitsin tämän tien».",
        "testimonial_anastasia_1": "«Tämä on todellinen vallankumous virtsarakon tulehduksen hoidossa. Pippa Laukka on aikamme sankari. Hänen löytönsä auttoi minua paranemaan».",
        "testimonial_anastasia_2": "«Pippa Laukka on elävä legenda. Olen varma, että vuosien mittaan tämä menetelmä pelastaa miljoonia naisia virtsarakon tulehduksesta. Näin suuret asiat syntyvät henkilökohtaisen tarinan kautta».",
        "testimonial_anastasia_3": "«Pippa Laukka, olen äärettömän kiitollinen, että pelastitte minut virtsarakon tulehduksesta. Nyt tunnen olevani oikea nainen».",
        "testimonial_anastasia_4": "«Pippa Laukka on suuri ihminen. Hänen menetelmänsä ansiosta tunnen itseni itsevarmemmaksi kuin nuorena. Elämme mieheni kanssa toista nuoruutta».",
        "signature_title": "Patologian anatomi, ihminen, joka voitti kuoleman vaimonsa virtsarakossa.",
        "i_pathologist": "Olen patologian anatomi. En myy toivoa. Annan vain faktat, jotka olen nähnyt silmilläni ruumiinsalin valossa.",
        "i_pathologist_degrees": "Minä, patologian anatomi kahdella tohtorin tutkinnolla, seisoin oven takana ja kuuntelin, kuinka nainen, jota rakastan, kärsii.",
        "i_pathologist_footer": "Olen patologian anatomi. Ihminen, joka on nähnyt silmillään kaikki kauhut. Ihminen, jonka vaimo kärsi tästä kamalasta sairaudesta.",
    },
    "tapani": {
        "name": "Tapani Kiminkinen",
        "name_partitive": "Tapani Kiminkistä",
        "name_allative": "Tapani Kiminkiselle",
        "name_illative": "Tapani Kiminkiseen",
        "name_genitive": "Tapani Kiminkisen",
        "vocative": "Tohtori Kiminkinen",
        "title_with": "tohtori Tapani Kiminkisen",
        "intro": "Tapani Kiminkinen, 54-vuotias patologian anatomi, jolla on 27 vuoden kokemus",
        "my_name": "Nimeni on Tapani Kiminkinen. Olen tehnyt ruumiinavauksia 27 vuoden ajan",
        "doctor_ref": "Tohtori Kiminkinen",
        "doctor_ref_gen": "tohtori Kiminkisen",
        "could_not_save": "Tohtori Kiminkinen ei voinut pelastaa vaimoaan. Hän oli kuoleman partaalla.",
        "discovery": "Yönä 24. toukokuuta 2024 suorittaessaan tavanomaista ruumiinavausta tohtori Kiminkinen teki löydön, joka muutti kaiken.",
        "meeting": "Tapasimme tohtori Kiminkisen hänen toimistossaan Helsingin patologian anatomian laitoksella kuullaksemme tämän tarinan",
        "interview_q": "— Tohtori Kiminkinen, kertokaa, mistä kaikki alkoi?",
        "testimonial_valentina": "«Kun Tapani Kiminkinen kertoi minulle löydöstään, olin hämmästynyt. Outoa, että hänen työnsä antoi mahdollisuuden nähdä tämän ongelman toiselta puolelta. Kävin lääkäreillä kaksi vuotta ja kuulin erilaisia versioita, mutta tunsin heti, että tämä on totta».",
        "testimonial_galina": "«Olen äärettömän kiitollinen Tapani Kiminkiselle. Hän tuki minua koko hoidon ajan. Hän on suuri mies, kirjaimen kokoinen ihminen. Hän on auttanut monia naisia kulkemaan tätä tietä. Epätoivoni sai minut luottamaan Tapani Kiminkiseen, enkä kadu sekuntiakaan, että valitsin tämän tien».",
        "testimonial_anastasia_1": "«Tämä on todellinen vallankumous virtsarakon tulehduksen hoidossa. Tapani Kiminkinen on aikamme sankari. Hänen löytönsä auttoi minua paranemaan».",
        "testimonial_anastasia_2": "«Tapani Kiminkinen on elävä legenda. Olen varma, että vuosien mittaan tämä menetelmä pelastaa miljoonia naisia virtsarakon tulehduksesta. Näin suuret asiat syntyvät henkilökohtaisen tarinan kautta».",
        "testimonial_anastasia_3": "«Tapani Kiminkinen, olen äärettömän kiitollinen, että pelastitte minut virtsarakon tulehduksesta. Nyt tunnen olevani oikea nainen».",
        "testimonial_anastasia_4": "«Tapani Kiminkinen on suuri mies. Hänen menetelmänsä ansiosta tunnen itseni itsevarmemmaksi kuin nuorena. Elämme mieheni kanssa toista nuoruutta».",
        "signature_title": "Patologian anatomi, ihminen, joka voitti kuoleman vaimonsa virtsarakossa.",
        "i_pathologist": "En ole urologi. En myy toivoa. Annan vain faktat, jotka olen nähnyt silmilläni ruumiinsalin valossa.",
        "i_pathologist_degrees": "Minä, patologian anatomi kahdella tohtorin tutkinnolla, seisoin oven takana ja kuuntelin, kuinka nainen, jota rakastan, kärsii.",
        "i_pathologist_footer": "Olen patologian anatomi. Ihminen, joka on nähnyt silmillään kaikki kauhut. Ihminen, jonka vaimo kärsi tästä kamalasta sairaudesta.",
    },
}


def apply_doctor(content: str, doctor: dict) -> str:
    for key, value in doctor.items():
        content = content.replace(f"{{{{{key}}}}}", value)
    return content


def build(doctor_key: str, output: Path) -> None:
    doctor = DOCTORS[doctor_key]
    with open(ROOT / "index.html", encoding="utf-8") as f:
        content = f.read()

    with open(TRANSLATIONS_PATH, encoding="utf-8") as f:
        translations: dict[str, str] = json.load(f)

    for src, dst in sorted(translations.items(), key=lambda item: len(item[0]), reverse=True):
        content = content.replace(src, dst)

    content = apply_doctor(content, doctor)
    content = apply_post_replacements(content)
    content = content.replace(
        "Interviu su daktaru Vasilijumi Čaika apie lėtinį cistitą ir Cystolax",
        f"Haastattelu {doctor['title_with']} kanssa kroonisesta virtsarakon tulehduksesta ja Optocontrolista",
    )
    output.write_text(content, encoding="utf-8")
    print(f"Wrote {output} ({doctor['name']})")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("doctor", choices=sorted(DOCTORS.keys()))
    parser.add_argument("-o", "--output", default=str(ROOT / "index.html"))
    args = parser.parse_args()
    build(args.doctor, Path(args.output))


if __name__ == "__main__":
    main()
