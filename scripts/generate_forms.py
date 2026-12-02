#!/usr/bin/env python3
"""
Generates src/data/pokemonForms.ts containing:
1. All 28 Unown alphabet forms (A-Z, !, ?) with official Pokémon GO normal & shiny icons.
2. Complete catalog of Regional Forms (Alola, Galar, Hisui, Paldea) and Multi-Form Pokémon
   (Spinda, Castform, Burmy, Wormadam, Cherrim, Shellos, Gastrodon, Rotom, Basculin,
    Deerling, Sawsbuck, Flabébé/Floette/Florges, Furfrou, Pumpkaboo/Gourgeist, Oricorio,
    Lycanroc, Squawkabilly, Tatsugiri, Deoxys, Forces of Nature, etc.) with official icons.
"""
import csv
import json
from pathlib import Path

SPANISH_LANG_ID = "7"
ENGLISH_LANG_ID = "9"

def main():
    files = set(json.load(open("/tmp/pogo_addr_files.json")))

    es_names = {}
    en_names = {}
    with open("/tmp/pokemon_species_names.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            sid = int(row["pokemon_species_id"])
            if row["local_language_id"] == SPANISH_LANG_ID:
                es_names[sid] = row["name"]
            elif row["local_language_id"] == ENGLISH_LANG_ID:
                en_names[sid] = row["name"]

    def icon_pair(filename: str):
        normal = filename if filename in files else None
        shiny_fn = filename.replace(".icon.png", ".s.icon.png")
        shiny = shiny_fn if shiny_fn in files else None
        return normal, shiny

    # 1. All 28 Unown forms
    unown_letters = [
        ("A", "A", "pm201.fUNOWN_A.icon.png"),
        ("B", "B", "pm201.fUNOWN_B.icon.png"),
        ("C", "C", "pm201.fUNOWN_C.icon.png"),
        ("D", "D", "pm201.fUNOWN_D.icon.png"),
        ("E", "E", "pm201.fUNOWN_E.icon.png"),
        ("F", "F", "pm201.fUNOWN_F.icon.png"),
        ("G", "G", "pm201.fUNOWN_G.icon.png"),
        ("H", "H", "pm201.fUNOWN_H.icon.png"),
        ("I", "I", "pm201.fUNOWN_I.icon.png"),
        ("J", "J", "pm201.fUNOWN_J.icon.png"),
        ("K", "K", "pm201.fUNOWN_K.icon.png"),
        ("L", "L", "pm201.fUNOWN_L.icon.png"),
        ("M", "M", "pm201.fUNOWN_M.icon.png"),
        ("N", "N", "pm201.fUNOWN_N.icon.png"),
        ("O", "O", "pm201.fUNOWN_O.icon.png"),
        ("P", "P", "pm201.fUNOWN_P.icon.png"),
        ("Q", "Q", "pm201.fUNOWN_Q.icon.png"),
        ("R", "R", "pm201.fUNOWN_R.icon.png"),
        ("S", "S", "pm201.fUNOWN_S.icon.png"),
        ("T", "T", "pm201.fUNOWN_T.icon.png"),
        ("U", "U", "pm201.fUNOWN_U.icon.png"),
        ("V", "V", "pm201.fUNOWN_V.icon.png"),
        ("W", "W", "pm201.fUNOWN_W.icon.png"),
        ("X", "X", "pm201.fUNOWN_X.icon.png"),
        ("Y", "Y", "pm201.fUNOWN_Y.icon.png"),
        ("Z", "Z", "pm201.fUNOWN_Z.icon.png"),
        ("EXCLAMATION", "!", "pm201.fUNOWN_EXCLAMATION_POINT.icon.png"),
        ("QUESTION", "?", "pm201.fUNOWN_QUESTION_MARK.icon.png"),
    ]
    unown_data = []
    for uid, label, fn in unown_letters:
        ic, sh = icon_pair(fn)
        unown_data.append({"id": uid, "label": label, "icon": ic, "shiny": sh})

    # 2. Regional Forms (dex, list of (formId, label, regionTag, filename))
    REGIONAL_SPECS = [
        (19, [("kanto", "Kanto", "kanto", "pm19.icon.png"), ("alola", "Alola", "alola", "pm19.fALOLA.icon.png")]),
        (20, [("kanto", "Kanto", "kanto", "pm20.icon.png"), ("alola", "Alola", "alola", "pm20.fALOLA.icon.png")]),
        (26, [("kanto", "Kanto", "kanto", "pm26.icon.png"), ("alola", "Alola", "alola", "pm26.fALOLA.icon.png")]),
        (27, [("kanto", "Kanto", "kanto", "pm27.icon.png"), ("alola", "Alola", "alola", "pm27.fALOLA.icon.png")]),
        (28, [("kanto", "Kanto", "kanto", "pm28.icon.png"), ("alola", "Alola", "alola", "pm28.fALOLA.icon.png")]),
        (37, [("kanto", "Kanto", "kanto", "pm37.icon.png"), ("alola", "Alola", "alola", "pm37.fALOLA.icon.png")]),
        (38, [("kanto", "Kanto", "kanto", "pm38.icon.png"), ("alola", "Alola", "alola", "pm38.fALOLA.icon.png")]),
        (50, [("kanto", "Kanto", "kanto", "pm50.icon.png"), ("alola", "Alola", "alola", "pm50.fALOLA.icon.png")]),
        (51, [("kanto", "Kanto", "kanto", "pm51.icon.png"), ("alola", "Alola", "alola", "pm51.fALOLA.icon.png")]),
        (52, [("kanto", "Kanto", "kanto", "pm52.icon.png"), ("alola", "Alola", "alola", "pm52.fALOLA.icon.png"), ("galar", "Galar", "galar", "pm52.fGALARIAN.icon.png")]),
        (53, [("kanto", "Kanto", "kanto", "pm53.icon.png"), ("alola", "Alola", "alola", "pm53.fALOLA.icon.png")]),
        (58, [("kanto", "Kanto", "kanto", "pm58.icon.png"), ("hisui", "Hisui", "hisui", "pm58.fHISUIAN.icon.png")]),
        (59, [("kanto", "Kanto", "kanto", "pm59.icon.png"), ("hisui", "Hisui", "hisui", "pm59.fHISUIAN.icon.png")]),
        (74, [("kanto", "Kanto", "kanto", "pm74.icon.png"), ("alola", "Alola", "alola", "pm74.fALOLA.icon.png")]),
        (75, [("kanto", "Kanto", "kanto", "pm75.icon.png"), ("alola", "Alola", "alola", "pm75.fALOLA.icon.png")]),
        (76, [("kanto", "Kanto", "kanto", "pm76.icon.png"), ("alola", "Alola", "alola", "pm76.fALOLA.icon.png")]),
        (77, [("kanto", "Kanto", "kanto", "pm77.icon.png"), ("galar", "Galar", "galar", "pm77.fGALARIAN.icon.png")]),
        (78, [("kanto", "Kanto", "kanto", "pm78.icon.png"), ("galar", "Galar", "galar", "pm78.fGALARIAN.icon.png")]),
        (79, [("kanto", "Kanto", "kanto", "pm79.icon.png"), ("galar", "Galar", "galar", "pm79.fGALARIAN.icon.png")]),
        (80, [("kanto", "Kanto", "kanto", "pm80.icon.png"), ("galar", "Galar", "galar", "pm80.fGALARIAN.icon.png")]),
        (83, [("kanto", "Kanto", "kanto", "pm83.icon.png"), ("galar", "Galar", "galar", "pm83.fGALARIAN.icon.png")]),
        (88, [("kanto", "Kanto", "kanto", "pm88.icon.png"), ("alola", "Alola", "alola", "pm88.fALOLA.icon.png")]),
        (89, [("kanto", "Kanto", "kanto", "pm89.icon.png"), ("alola", "Alola", "alola", "pm89.fALOLA.icon.png")]),
        (100, [("kanto", "Kanto", "kanto", "pm100.icon.png"), ("hisui", "Hisui", "hisui", "pm100.fHISUIAN.icon.png")]),
        (101, [("kanto", "Kanto", "kanto", "pm101.icon.png"), ("hisui", "Hisui", "hisui", "pm101.fHISUIAN.icon.png")]),
        (103, [("kanto", "Kanto", "kanto", "pm103.icon.png"), ("alola", "Alola", "alola", "pm103.fALOLA.icon.png")]),
        (105, [("kanto", "Kanto", "kanto", "pm105.icon.png"), ("alola", "Alola", "alola", "pm105.fALOLA.icon.png")]),
        (110, [("kanto", "Kanto", "kanto", "pm110.icon.png"), ("galar", "Galar", "galar", "pm110.fGALARIAN.icon.png")]),
        (122, [("kanto", "Kanto", "kanto", "pm122.icon.png"), ("galar", "Galar", "galar", "pm122.fGALARIAN.icon.png")]),
        (128, [
            ("kanto", "Kanto", "kanto", "pm128.icon.png"),
            ("paldea-combat", "Paldea (Combate)", "paldea", "pm128.fPALDEA_COMBAT.icon.png"),
            ("paldea-blaze", "Paldea (Ardiente)", "paldea", "pm128.fPALDEA_BLAZE.icon.png"),
            ("paldea-aqua", "Paldea (Acuática)", "paldea", "pm128.fPALDEA_AQUA.icon.png"),
        ]),
        (144, [("kanto", "Kanto", "kanto", "pm144.icon.png"), ("galar", "Galar", "galar", "pm144.fGALARIAN.icon.png")]),
        (145, [("kanto", "Kanto", "kanto", "pm145.icon.png"), ("galar", "Galar", "galar", "pm145.fGALARIAN.icon.png")]),
        (146, [("kanto", "Kanto", "kanto", "pm146.icon.png"), ("galar", "Galar", "galar", "pm146.fGALARIAN.icon.png")]),
        (157, [("johto", "Johto", "johto", "pm157.icon.png"), ("hisui", "Hisui", "hisui", "pm157.fHISUIAN.icon.png")]),
        (194, [("johto", "Johto", "johto", "pm194.icon.png"), ("paldea", "Paldea", "paldea", "pm194.fPALDEA.icon.png")]),
        (199, [("johto", "Johto", "johto", "pm199.icon.png"), ("galar", "Galar", "galar", "pm199.fGALARIAN.icon.png")]),
        (211, [("johto", "Johto", "johto", "pm211.icon.png"), ("hisui", "Hisui", "hisui", "pm211.fHISUIAN.icon.png")]),
        (215, [("johto", "Johto", "johto", "pm215.icon.png"), ("hisui", "Hisui", "hisui", "pm215.fHISUIAN.icon.png")]),
        (222, [("johto", "Johto", "johto", "pm222.icon.png"), ("galar", "Galar", "galar", "pm222.fGALARIAN.icon.png")]),
        (263, [("hoenn", "Hoenn", "hoenn", "pm263.icon.png"), ("galar", "Galar", "galar", "pm263.fGALARIAN.icon.png")]),
        (264, [("hoenn", "Hoenn", "hoenn", "pm264.icon.png"), ("galar", "Galar", "galar", "pm264.fGALARIAN.icon.png")]),
        (503, [("teselia", "Teselia", "teselia", "pm503.icon.png"), ("hisui", "Hisui", "hisui", "pm503.fHISUIAN.icon.png")]),
        (549, [("teselia", "Teselia", "teselia", "pm549.icon.png"), ("hisui", "Hisui", "hisui", "pm549.fHISUIAN.icon.png")]),
        (554, [("teselia", "Teselia", "teselia", "pm554.icon.png"), ("galar", "Galar", "galar", "pm554.fGALARIAN.icon.png")]),
        (555, [("teselia", "Teselia", "teselia", "pm555.icon.png"), ("galar", "Galar", "galar", "pm555.fGALARIAN.icon.png")]),
        (562, [("teselia", "Teselia", "teselia", "pm562.icon.png"), ("galar", "Galar", "galar", "pm562.fGALARIAN.icon.png")]),
        (570, [("teselia", "Teselia", "teselia", "pm570.icon.png"), ("hisui", "Hisui", "hisui", "pm570.fHISUIAN.icon.png")]),
        (571, [("teselia", "Teselia", "teselia", "pm571.icon.png"), ("hisui", "Hisui", "hisui", "pm571.fHISUIAN.icon.png")]),
        (618, [("teselia", "Teselia", "teselia", "pm618.icon.png"), ("galar", "Galar", "galar", "pm618.fGALARIAN.icon.png")]),
        (628, [("teselia", "Teselia", "teselia", "pm628.icon.png"), ("hisui", "Hisui", "hisui", "pm628.fHISUIAN.icon.png")]),
        (705, [("kalos", "Kalos", "kalos", "pm705.icon.png"), ("hisui", "Hisui", "hisui", "pm705.fHISUIAN.icon.png")]),
        (706, [("kalos", "Kalos", "kalos", "pm706.icon.png"), ("hisui", "Hisui", "hisui", "pm706.fHISUIAN.icon.png")]),
        (713, [("kalos", "Kalos", "kalos", "pm713.icon.png"), ("hisui", "Hisui", "hisui", "pm713.fHISUIAN.icon.png")]),
        (724, [("alola", "Alola", "alola", "pm724.icon.png"), ("hisui", "Hisui", "hisui", "pm724.fHISUIAN.icon.png")]),
    ]

    # 3. Non-regional multi-form Pokémon (visual checklist — does NOT modify Pokémon GO code)
    OTHER_FORMS_SPECS = [
        (327, [(f"p{i}", f"Motivo #{i}", f"pm327.f0{i-1}.icon.png") for i in range(1, 10)]),
        (351, [
            ("normal", "Normal", "pm351.icon.png"),
            ("sol", "Sol", "pm351.fSUNNY.icon.png"),
            ("lluvia", "Lluvia", "pm351.fRAINY.icon.png"),
            ("hielo", "Hielo", "pm351.fSNOWY.icon.png"),
        ]),
        (386, [
            ("normal", "Normal", "pm386.icon.png"),
            ("ataque", "Ataque", "pm386.fATTACK.icon.png"),
            ("defensa", "Defensa", "pm386.fDEFENSE.icon.png"),
            ("velocidad", "Velocidad", "pm386.fSPEED.icon.png"),
        ]),
        (412, [
            ("planta", "Tronco Planta", "pm412.fBURMY_PLANT.icon.png"),
            ("arena", "Tronco Arena", "pm412.fBURMY_SANDY.icon.png"),
            ("basura", "Tronco Basura", "pm412.fBURMY_TRASH.icon.png"),
        ]),
        (413, [
            ("planta", "Tronco Planta", "pm413.fWORMADAM_PLANT.icon.png"),
            ("arena", "Tronco Arena", "pm413.fWORMADAM_SANDY.icon.png"),
            ("basura", "Tronco Basura", "pm413.fWORMADAM_TRASH.icon.png"),
        ]),
        (421, [
            ("encapuchado", "Encapuchado", "pm421.fOVERCAST.icon.png"),
            ("soleado", "Soleado", "pm421.fSUNNY.icon.png"),
        ]),
        (422, [
            ("oeste", "Mar Oeste (Rosa)", "pm422.fWEST_SEA.icon.png"),
            ("este", "Mar Este (Azul)", "pm422.fEAST_SEA.icon.png"),
        ]),
        (423, [
            ("oeste", "Mar Oeste (Rosa)", "pm423.fWEST_SEA.icon.png"),
            ("este", "Mar Este (Azul)", "pm423.fEAST_SEA.icon.png"),
        ]),
        (479, [
            ("normal", "Normal", "pm479.icon.png"),
            ("calor", "Calor", "pm479.fHEAT.icon.png"),
            ("lavado", "Lavado", "pm479.fWASH.icon.png"),
            ("frio", "Frío", "pm479.fFROST.icon.png"),
            ("ventilador", "Ventilador", "pm479.fFAN.icon.png"),
            ("corte", "Corte", "pm479.fMOW.icon.png"),
        ]),
        (487, [
            ("modificada", "Forma Modificada", "pm487.fALTERED.icon.png"),
            ("origen", "Forma Origen", "pm487.fORIGIN.icon.png"),
        ]),
        (492, [
            ("tierra", "Forma Tierra", "pm492.fLAND.icon.png"),
            ("cielo", "Forma Cielo", "pm492.fSKY.icon.png"),
        ]),
        (550, [
            ("roja", "Raya Roja", "pm550.fRED_STRIPED.icon.png"),
            ("azul", "Raya Azul", "pm550.fBLUE_STRIPED.icon.png"),
            ("blanca", "Raya Blanca", "pm550.fWHITE_STRIPED.icon.png"),
        ]),
        (585, [
            ("primavera", "Primavera", "pm585.fSPRING.icon.png"),
            ("verano", "Verano", "pm585.fSUMMER.icon.png"),
            ("otono", "Otoño", "pm585.fAUTUMN.icon.png"),
            ("invierno", "Invierno", "pm585.fWINTER.icon.png"),
        ]),
        (586, [
            ("primavera", "Primavera", "pm586.fSPRING.icon.png"),
            ("verano", "Verano", "pm586.fSUMMER.icon.png"),
            ("otono", "Otoño", "pm586.fAUTUMN.icon.png"),
            ("invierno", "Invierno", "pm586.fWINTER.icon.png"),
        ]),
        (592, [
            ("macho", "Macho (Azul)", "pm592.icon.png"),
            ("hembra", "Hembra (Rosa)", "pm592.g2.icon.png"),
        ]),
        (593, [
            ("macho", "Macho (Azul)", "pm593.icon.png"),
            ("hembra", "Hembra (Rosa)", "pm593.g2.icon.png"),
        ]),
        (641, [("avatar", "Forma Avatar", "pm641.fINCARNATE.icon.png"), ("totem", "Forma Tótem", "pm641.fTHERIAN.icon.png")]),
        (642, [("avatar", "Forma Avatar", "pm642.fINCARNATE.icon.png"), ("totem", "Forma Tótem", "pm642.fTHERIAN.icon.png")]),
        (645, [("avatar", "Forma Avatar", "pm645.fINCARNATE.icon.png"), ("totem", "Forma Tótem", "pm645.fTHERIAN.icon.png")]),
        (649, [
            ("normal", "Normal", "pm649.icon.png"),
            ("piro", "PiroROM", "pm649.fBURN.icon.png"),
            ("hidro", "HidroROM", "pm649.fDOUSE.icon.png"),
            ("electro", "FulgoROM", "pm649.fSHOCK.icon.png"),
            ("crio", "CrioROM", "pm649.fCHILL.icon.png"),
        ]),
        (668, [
            ("macho", "Macho", "pm668.icon.png"),
            ("hembra", "Hembra", "pm668.g2.icon.png"),
        ]),
        (669, [
            ("roja", "Flor Roja", "pm669.fRED.icon.png"),
            ("amarilla", "Flor Amarilla", "pm669.fYELLOW.icon.png"),
            ("naranja", "Flor Naranja", "pm669.fORANGE.icon.png"),
            ("azul", "Flor Azul", "pm669.fBLUE.icon.png"),
            ("blanca", "Flor Blanca", "pm669.fWHITE.icon.png"),
        ]),
        (670, [
            ("roja", "Flor Roja", "pm670.fRED.icon.png"),
            ("amarilla", "Flor Amarilla", "pm670.fYELLOW.icon.png"),
            ("naranja", "Flor Naranja", "pm670.fORANGE.icon.png"),
            ("azul", "Flor Azul", "pm670.fBLUE.icon.png"),
            ("blanca", "Flor Blanca", "pm670.fWHITE.icon.png"),
        ]),
        (671, [
            ("roja", "Flor Roja", "pm671.fRED.icon.png"),
            ("amarilla", "Flor Amarilla", "pm671.fYELLOW.icon.png"),
            ("naranja", "Flor Naranja", "pm671.fORANGE.icon.png"),
            ("azul", "Flor Azul", "pm671.fBLUE.icon.png"),
            ("blanca", "Flor Blanca", "pm671.fWHITE.icon.png"),
        ]),
        (676, [
            ("salvaje", "Forma Salvaje", "pm676.fNATURAL.icon.png"),
            ("corazon", "Corte Corazón", "pm676.fHEART.icon.png"),
            ("estrella", "Corte Estrella", "pm676.fSTAR.icon.png"),
            ("rombo", "Corte Rombo", "pm676.fDIAMOND.icon.png"),
            ("senorita", "Corte Señorita", "pm676.fDEBUTANTE.icon.png"),
            ("dama", "Corte Dama", "pm676.fMATRON.icon.png"),
            ("caballero", "Corte Caballero", "pm676.fDANDY.icon.png"),
            ("aristocrata", "Corte Aristócrata", "pm676.fLA_REINE.icon.png"),
            ("kabuki", "Corte Kabuki", "pm676.fKABUKI.icon.png"),
            ("faraon", "Corte Faraón", "pm676.fPHARAOH.icon.png"),
        ]),
        (678, [
            ("macho", "Macho", "pm678.icon.png"),
            ("hembra", "Hembra", "pm678.g2.icon.png"),
        ]),
        (710, [
            ("pequeno", "Pequeño", "pm710.fSMALL.icon.png"),
            ("normal", "Normal", "pm710.fAVERAGE.icon.png"),
            ("grande", "Grande", "pm710.fLARGE.icon.png"),
            ("extragrande", "Extragrande", "pm710.fSUPER.icon.png"),
        ]),
        (711, [
            ("pequeno", "Pequeño", "pm711.fSMALL.icon.png"),
            ("normal", "Normal", "pm711.fAVERAGE.icon.png"),
            ("grande", "Grande", "pm711.fLARGE.icon.png"),
            ("extragrande", "Extragrande", "pm711.fSUPER.icon.png"),
        ]),
        (741, [
            ("apasionado", "Estilo Apasionado", "pm741.fBAILE.icon.png"),
            ("animado", "Estilo Animado", "pm741.fPOMPOM.icon.png"),
            ("placido", "Estilo Plácido", "pm741.fPAU.icon.png"),
            ("refinado", "Estilo Refinado", "pm741.fSENSU.icon.png"),
        ]),
        (745, [
            ("diurno", "Forma Diurna", "pm745.fMIDDAY.icon.png"),
            ("nocturno", "Forma Nocturna", "pm745.fMIDNIGHT.icon.png"),
            ("crepuscular", "Forma Crepuscular", "pm745.fDUSK.icon.png"),
        ]),
        (849, [
            ("aguda", "Forma Aguda", "pm849.fAMPED.icon.png"),
            ("grave", "Forma Grave", "pm849.fLOW_KEY.icon.png"),
        ]),
        (854, [
            ("falsificada", "Forma Falsificada", "pm854.fPHONY.icon.png"),
            ("genuina", "Forma Genuina", "pm854.fANTIQUE.icon.png"),
        ]),
        (855, [
            ("falsificada", "Forma Falsificada", "pm855.fPHONY.icon.png"),
            ("genuina", "Forma Genuina", "pm855.fANTIQUE.icon.png"),
        ]),
        (876, [
            ("macho", "Macho", "pm876.icon.png"),
            ("hembra", "Hembra", "pm876.g2.icon.png"),
        ]),
        (902, [
            ("macho", "Macho (Rojo)", "pm902.icon.png"),
            ("hembra", "Hembra (Blanco)", "pm902.g2.icon.png"),
        ]),
        (905, [("avatar", "Forma Avatar", "pm905.fINCARNATE.icon.png"), ("totem", "Forma Tótem", "pm905.fTHERIAN.icon.png")]),
        (916, [
            ("macho", "Macho", "pm916.icon.png"),
            ("hembra", "Hembra", "pm916.g2.icon.png"),
        ]),
        (925, [
            ("cuatro", "Familia de Cuatro", "pm925.fFAMILY_OF_FOUR.icon.png"),
            ("tres", "Familia de Tres", "pm925.fFAMILY_OF_THREE.icon.png"),
        ]),
        (931, [
            ("verde", "Plumaje Verde", "pm931.fGREEN.icon.png"),
            ("azul", "Plumaje Azul", "pm931.fBLUE.icon.png"),
            ("amarillo", "Plumaje Amarillo", "pm931.fYELLOW.icon.png"),
            ("blanco", "Plumaje Blanco", "pm931.fWHITE.icon.png"),
        ]),
        (978, [
            ("curvada", "Forma Curvada", "pm978.fCURLY.icon.png"),
            ("languida", "Forma Lánguida", "pm978.fDROOPY.icon.png"),
            ("recta", "Forma Recta", "pm978.fSTRETCHY.icon.png"),
        ]),
        (982, [
            ("dos", "Forma Binodular", "pm982.fTWO_SEGMENT.icon.png"),
            ("tres", "Forma Trinodular", "pm982.fTHREE_SEGMENT.icon.png"),
        ]),
    ]

    groups = []
    for dex, variants in REGIONAL_SPECS:
        sp_name = es_names.get(dex) or en_names.get(dex) or f"Pokémon #{dex}"
        v_list = []
        for fid, label, reg_tag, fn in variants:
            ic, sh = icon_pair(fn)
            v_list.append({
                "id": f"f-{dex}-{fid}",
                "l": label,
                "r": reg_tag,
                "i": ic,
                "s": sh,
            })
        groups.append({
            "d": dex,
            "p": sp_name,
            "k": "regional",
            "v": v_list,
        })

    for dex, variants in OTHER_FORMS_SPECS:
        sp_name = es_names.get(dex) or en_names.get(dex) or f"Pokémon #{dex}"
        v_list = []
        for fid, label, fn in variants:
            ic, sh = icon_pair(fn)
            v_list.append({
                "id": f"f-{dex}-{fid}",
                "l": label,
                "i": ic,
                "s": sh,
            })
        groups.append({
            "d": dex,
            "p": sp_name,
            "k": "form",
            "v": v_list,
        })

    groups.sort(key=lambda g: (0 if g["k"] == "regional" else 1, g["d"]))

    out_path = Path("/home/Blitzex/.gemini/antigravity/scratch/pogo-trade-sync/src/data/pokemonForms.ts")
    ts = (
        "// Auto-generated catalog of all 28 Unown letters + Regional & Multi-Form Pokémon with official PoGO icons\n"
        "export interface UnownLetterDef {\n"
        "  id: string;\n"
        "  label: string;\n"
        "  iconFile: string | null;\n"
        "  shinyIconFile: string | null;\n"
        "}\n\n"
        "export type FormGroupKind = 'regional' | 'form';\n\n"
        "export interface PokemonFormVariant {\n"
        "  id: string;\n"
        "  label: string;\n"
        "  /** Region keyword (kanto, alola, galar, hisui, paldea, johto...) for regional forms */\n"
        "  regionTag?: string;\n"
        "  iconFile: string | null;\n"
        "  shinyIconFile: string | null;\n"
        "}\n\n"
        "export interface PokemonFormGroup {\n"
        "  dexId: number;\n"
        "  pokemonName: string;\n"
        "  kind: FormGroupKind;\n"
        "  variants: PokemonFormVariant[];\n"
        "}\n\n"
        "const POGO_ASSETS_BASE =\n"
        "  'https://raw.githubusercontent.com/PokeMiners/pogo_assets/master/Images/Pokemon%20-%20256x256/Addressable%20Assets/';\n\n"
        "export function getFormAssetUrl(iconFile: string | null, shinyIconFile: string | null, shiny = false): string | null {\n"
        "  const file = shiny ? (shinyIconFile ?? iconFile) : iconFile;\n"
        "  return file ? `${POGO_ASSETS_BASE}${encodeURIComponent(file)}` : null;\n"
        "}\n\n"
        f"const RAW_UNOWN = {json.dumps(unown_data, ensure_ascii=False, separators=(',', ':'))};\n\n"
        "export const UNOWN_ALPHABET: UnownLetterDef[] = RAW_UNOWN.map((u) => ({\n"
        "  id: u.id,\n"
        "  label: u.label,\n"
        "  iconFile: u.icon,\n"
        "  shinyIconFile: u.shiny,\n"
        "}));\n\n"
        "interface RawFormVariant {\n"
        "  id: string;\n"
        "  l: string;\n"
        "  r?: string;\n"
        "  i: string | null;\n"
        "  s: string | null;\n"
        "}\n\n"
        "interface RawFormGroup {\n"
        "  d: number;\n"
        "  p: string;\n"
        "  k: FormGroupKind;\n"
        "  v: RawFormVariant[];\n"
        "}\n\n"
        f"const RAW_FORM_GROUPS: RawFormGroup[] = {json.dumps(groups, ensure_ascii=False, separators=(',', ':'))};\n\n"
        "export const POKEMON_FORM_GROUPS: PokemonFormGroup[] = RAW_FORM_GROUPS.map((g) => ({\n"
        "  dexId: g.d,\n"
        "  pokemonName: g.p,\n"
        "  kind: g.k,\n"
        "  variants: g.v.map((v) => ({\n"
        "    id: v.id,\n"
        "    label: v.l,\n"
        "    regionTag: v.r,\n"
        "    iconFile: v.i,\n"
        "    shinyIconFile: v.s,\n"
        "  })),\n"
        "}));\n"
    )
    out_path.write_text(ts, encoding="utf-8")
    total_v = sum(len(g["v"]) for g in groups)
    reg_g = sum(1 for g in groups if g["k"] == "regional")
    oth_g = sum(1 for g in groups if g["k"] == "form")
    print(f"Generated 28 Unown + {len(groups)} form species ({reg_g} regional, {oth_g} multi-form) = {total_v} total variants")

if __name__ == "__main__":
    main()
