# -*- coding: utf-8 -*-
"""Generator pentru referatul de kinetoterapie (format Word)."""

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def set_cell_font(doc):
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    pf = style.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(6)
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY


def add_page_number_field(paragraph):
    run = paragraph.add_run()
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = "PAGE"
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "end")
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)


def add_toc(paragraph):
    run = paragraph.add_run()
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = 'TOC \\o "1-3" \\h \\z \\u'
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "separate")
    fldChar3 = OxmlElement("w:t")
    fldChar3.text = "Actualizează cuprinsul: click dreapta pe el si alege Update Field."
    fldChar2.append(fldChar3)
    fldChar4 = OxmlElement("w:fldChar")
    fldChar4.set(qn("w:fldCharType"), "end")
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar4)


def enable_update_fields_on_open(doc):
    settings = doc.settings.element
    update = OxmlElement("w:updateFields")
    update.set(qn("w:val"), "true")
    settings.append(update)


def heading(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.name = "Times New Roman"
        run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    return h


def para(doc, text, justify=True):
    p = doc.add_paragraph(text)
    if justify:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p


def bullet(doc, text):
    p = doc.add_paragraph(text, style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p


doc = Document()
set_cell_font(doc)

# margini
for section in doc.sections:
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(3)
    section.right_margin = Cm(2)

# ---------------- PAGINA DE TITLU ----------------
def title_line(text, size, bold=False, space_before=0, space_after=6, caps=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(text.upper() if caps else text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    r.bold = bold
    return p

title_line("Universitatea „………………………………”", 14, bold=True, space_before=12)
title_line("Facultatea de Educație Fizică și Sport", 13)
title_line("Specializarea Kinetoterapie și Motricitate Specială", 13, space_after=36)

title_line("REFERAT", 22, bold=True, space_before=60, space_after=12)
title_line("Aspecte fundamentale ale kinetoterapiei: principii, calități motrice și aplicații clinice în coxartroză și boala Alzheimer", 15, bold=False, space_after=60)

# date student aliniate dreapta
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p.paragraph_format.space_before = Pt(80)
r = p.add_run("Coordonator științific:\nLect. univ. dr. ………………………………\n\nStudent:\n………………………………\nAnul …… , Grupa ……")
r.font.name = "Times New Roman"
r.font.size = Pt(12)

title_line("……………… , 2026", 12, space_before=80)

doc.add_page_break()

# ---------------- CUPRINS ----------------
hc = doc.add_paragraph()
hc.alignment = WD_ALIGN_PARAGRAPH.CENTER
rc = hc.add_run("CUPRINS")
rc.bold = True
rc.font.size = Pt(14)
rc.font.name = "Times New Roman"
doc.add_paragraph()
toc_p = doc.add_paragraph()
add_toc(toc_p)
doc.add_page_break()

# ---------------- INTRODUCERE ----------------
heading(doc, "Introducere", 1)
para(doc,
    "Kinetoterapia ocupă astăzi un loc bine definit în recuperarea medicală, fiind privită nu doar ca o "
    "metodă de tratament, ci ca o disciplină de sine stătătoare, cu fundament teoretic propriu și cu o "
    "practică riguros organizată. Mișcarea, înțeleasă ca mijloc terapeutic, are capacitatea de a influența "
    "deopotrivă funcția musculară, articulară, cardiovasculară și, nu în ultimul rând, starea psihică a "
    "pacientului. Tocmai de aceea, orice program de recuperare pleacă de la o serie de principii care îi "
    "asigură coerența și eficiența.")
para(doc,
    "Lucrarea de față își propune să trateze patru teme care, deși par distincte, se completează reciproc. "
    "Pornim de la principiile care stau la baza intervenției kinetice, continuăm cu rolul calităților "
    "motrice în menținerea și refacerea capacității de mișcare, apoi ne oprim asupra modului în care poate "
    "fi diagnosticată coxartroza, una dintre cele mai frecvente afecțiuni degenerative ale aparatului "
    "locomotor. În final, prezentăm un program kinetic adaptat persoanelor diagnosticate cu boala "
    "Alzheimer, o patologie în care recuperarea motorie are un rol mai important decât se crede de obicei. "
    "Scopul este acela de a oferi o imagine unitară, în care teoria și aplicația practică se susțin reciproc.")

# ---------------- CAPITOLUL 1 ----------------
heading(doc, "1. Principiile kinetoterapiei", 1)
para(doc,
    "Principiile kinetoterapiei reprezintă acele reguli generale care orientează întreaga activitate de "
    "recuperare. Ele nu sunt simple recomandări, ci repere obligatorii, verificate de practica clinică, "
    "fără de care un program de exerciții riscă să fie ineficient sau chiar dăunător. Respectarea lor "
    "asigură atât siguranța pacientului, cât și progresul real al tratamentului.")

heading(doc, "1.1. Principiul precocității", 2)
para(doc,
    "Recuperarea trebuie începută cât mai devreme, imediat ce starea pacientului permite acest lucru. "
    "Cu cât intervenția kinetică este mai precoce, cu atât scad riscurile complicațiilor legate de "
    "imobilizare, cum ar fi atrofia musculară, redoarea articulară sau tulburările circulatorii. În multe "
    "situații, kinetoterapia începe încă din faza acută, evident cu mijloace adaptate și sub supraveghere "
    "atentă.")

heading(doc, "1.2. Principiul individualizării", 2)
para(doc,
    "Nu există două cazuri identice. Vârsta, diagnosticul, stadiul afecțiunii, nivelul de antrenament "
    "anterior și motivația pacientului impun adaptarea permanentă a programului. Un exercițiu potrivit "
    "pentru un sportiv tânăr poate fi total nepotrivit pentru un vârstnic cu mai multe afecțiuni asociate. "
    "Individualizarea presupune o evaluare inițială corectă și reevaluări periodice.")

heading(doc, "1.3. Principiul gradării și progresivității efortului", 2)
para(doc,
    "Efortul se dozează treptat, pornind de la solicitări ușoare și crescând progresiv intensitatea, "
    "durata și complexitatea exercițiilor. Trecerea de la o etapă la alta se face numai după ce pacientul "
    "a asimilat solicitarea anterioară. Această creștere graduală respectă capacitatea de adaptare a "
    "organismului și previne suprasolicitarea.")

heading(doc, "1.4. Principiul continuității", 2)
para(doc,
    "Rezultatele în kinetoterapie apar în timp și se mențin doar prin lucru constant. Întreruperile "
    "frecvente sau abandonarea programului duc la pierderea câștigurilor obținute. Continuitatea presupune "
    "și o bună colaborare între kinetoterapeut și pacient, inclusiv prin exerciții efectuate la domiciliu.")

heading(doc, "1.5. Principiul „să nu faci rău” (fără durere)", 2)
para(doc,
    "Exercițiile nu trebuie să provoace durere. Durerea este un semnal de alarmă, iar depășirea ei poate "
    "agrava leziunea sau poate genera reacții de apărare musculară. Programul se construiește în limitele "
    "tolerate de pacient, urmărind ca disconfortul să rămână minim și să dispară la finalul ședinței.")

heading(doc, "1.6. Principiul conștientizării și participării active", 2)
para(doc,
    "Pacientul nu este un simplu executant, ci un participant activ la propria recuperare. Atunci când "
    "înțelege scopul fiecărui exercițiu și execută mișcările conștient, controlat, rezultatele sunt net "
    "superioare. Implicarea voluntară a pacientului crește eficiența contracției musculare și ajută la "
    "refacerea schemei corecte de mișcare.")

heading(doc, "1.7. Principiul accesibilității și al solicitării optime", 2)
para(doc,
    "Exercițiile trebuie să fie pe înțelesul și pe măsura pacientului. Solicitarea ideală este aceea care "
    "stimulează organismul fără a-l epuiza. Un program prea ușor nu produce efecte, iar unul prea greu "
    "descurajează și poate provoca leziuni. Echilibrul dintre cele două extreme este cheia unei recuperări "
    "reușite.")
para(doc,
    "În concluzie, principiile kinetoterapiei funcționează împreună, ca un sistem. Aplicate corect, ele "
    "transformă mișcarea într-un instrument terapeutic precis, capabil să refacă funcția pierdută și să "
    "redea pacientului independența.")

# ---------------- CAPITOLUL 2 ----------------
heading(doc, "2. Rolul calităților motrice", 1)
para(doc,
    "Calitățile motrice, numite și aptitudini motrice, reprezintă însușirile care stau la baza oricărei "
    "mișcări omenești. Ele condiționează modul în care o persoană se poate deplasa, ridica obiecte, "
    "menține o poziție sau executa gesturi precise. În kinetoterapie, dezvoltarea și refacerea acestor "
    "calități constituie un obiectiv central, pentru că de ele depinde recâștigarea autonomiei. În mod "
    "tradițional se descriu cinci calități motrice de bază: forța, viteza, rezistența, mobilitatea și "
    "coordonarea.")

heading(doc, "2.1. Forța", 2)
para(doc,
    "Forța este capacitatea de a învinge o rezistență prin contracție musculară. Ea are un rol esențial în "
    "stabilizarea articulațiilor, în susținerea posturii și în executarea activităților zilnice, de la "
    "ridicarea de pe scaun până la urcatul scărilor. În recuperare, refacerea forței musculare ajută la "
    "protejarea articulațiilor afectate și la prevenirea căderilor, mai ales la vârstnici.")

heading(doc, "2.2. Viteza", 2)
para(doc,
    "Viteza reprezintă capacitatea de a executa mișcările într-un timp cât mai scurt. Deși în recuperare nu "
    "se urmărește performanța sportivă, viteza de reacție rămâne importantă, pentru că de ea depinde, de "
    "exemplu, capacitatea de a-ți redobândi echilibrul atunci când aluneci. Reeducarea vitezei de reacție "
    "contribuie direct la prevenirea accidentărilor.")

heading(doc, "2.3. Rezistența", 2)
para(doc,
    "Rezistența este capacitatea organismului de a susține un efort un timp îndelungat, fără o scădere "
    "importantă a randamentului. Ea ține atât de funcția musculară, cât și de cea cardiovasculară și "
    "respiratorie. Un pacient cu rezistență bună obosește mai greu, poate parcurge distanțe mai mari și "
    "tolerează mai ușor programele de recuperare. De aceea, antrenamentul aerob este o componentă "
    "frecventă a planurilor kinetice.")

heading(doc, "2.4. Mobilitatea și suplețea", 2)
para(doc,
    "Mobilitatea articulară și suplețea musculară permit efectuarea mișcărilor pe toată amplitudinea lor "
    "normală. Pierderea mobilității, prin redoare sau retracturi, limitează grav funcția și favorizează "
    "instalarea durerii. Exercițiile de întindere și mobilizare articulară urmăresc menținerea sau "
    "refacerea acestei amplitudini, fiind indispensabile în aproape orice program de recuperare.")

heading(doc, "2.5. Coordonarea și echilibrul", 2)
para(doc,
    "Coordonarea este capacitatea de a combina mișcările diferitelor segmente ale corpului într-un act "
    "motor armonios și eficient. Strâns legat de ea este echilibrul, adică menținerea poziției corpului "
    "împotriva forței gravitaționale. Aceste calități depind de buna colaborare dintre sistemul nervos și "
    "cel muscular. Reeducarea lor are o importanță deosebită la pacienții neurologici și la vârstnici, la "
    "care tulburările de echilibru cresc semnificativ riscul de cădere.")
para(doc,
    "Calitățile motrice nu acționează izolat, ci se influențează reciproc. Un gest aparent simplu, cum este "
    "mersul, presupune simultan forță, rezistență, coordonare și echilibru. Tocmai de aceea, un program "
    "kinetic bine gândit nu vizează o singură calitate, ci urmărește dezvoltarea lor armonioasă, în "
    "funcție de nevoile concrete ale pacientului.")

# ---------------- CAPITOLUL 3 ----------------
heading(doc, "3. Diagnosticarea coxartrozei", 1)
para(doc,
    "Coxartroza este artroza articulației coxofemurale, adică a șoldului. Este o afecțiune degenerativă "
    "cronică, ce presupune deteriorarea progresivă a cartilajului articular, însoțită de modificări ale "
    "osului și ale țesuturilor din jur. Fiind una dintre cele mai frecvente cauze de durere și limitare a "
    "mișcării la adult și la vârstnic, diagnosticarea ei corectă și la timp are o importanță majoră pentru "
    "alegerea tratamentului potrivit.")

heading(doc, "3.1. Anamneza", 2)
para(doc,
    "Diagnosticul începe întotdeauna cu discuția dintre medic și pacient. Sunt urmărite cu atenție "
    "caracteristicile durerii, momentul apariției, factorii care o agravează sau o ameliorează, precum și "
    "antecedentele personale și familiale. Durerea din coxartroză este de regulă o durere mecanică, adică "
    "apare la efort, la mers și la sprijin, și se ameliorează în repaus. Localizarea ei tipică este la "
    "nivelul regiunii inghinale, dar poate iradia spre fesă sau spre genunchi, ceea ce uneori derutează.")

heading(doc, "3.2. Examenul clinic", 2)
para(doc,
    "La examinare, medicul evaluează mersul, postura și mobilitatea șoldului. În coxartroză se constată "
    "frecvent o limitare a mișcărilor, primele afectate fiind de obicei rotația internă și extensia. "
    "Apariția durerii la mobilizare, eventualele scurtări ale membrului și mersul șchiopătat completează "
    "tabloul. Se notează amplitudinea fiecărei mișcări și se compară cu partea sănătoasă.")
para(doc,
    "Tot în cadrul examenului clinic se observă semnele caracteristice ale bolii avansate: redoarea "
    "matinală de scurtă durată, dificultatea de a sta pe vine, de a se încălța sau de a urca scările. "
    "Aceste elemente, alături de durere, conturează suspiciunea clinică, ce urmează a fi confirmată "
    "imagistic.")

heading(doc, "3.3. Examenul radiologic", 2)
para(doc,
    "Radiografia de bazin și de șold rămâne investigația de bază în diagnosticarea coxartrozei. Ea este "
    "accesibilă, ieftină și oferă informații clare. Pe radiografie se urmăresc patru semne clasice: "
    "îngustarea spațiului articular, ca expresie a uzurii cartilajului; prezența osteofitelor, adică a "
    "ciocurilor osoase de la marginile articulației; scleroza osului subcondral, vizibilă ca o zonă mai "
    "albă, mai densă; și apariția chisturilor sau geodelor în osul de sub cartilaj.")
para(doc,
    "Pe baza acestor modificări, severitatea bolii se poate încadra în stadii, cea mai cunoscută "
    "clasificare fiind cea Kellgren-Lawrence, care cuprinde patru grade, de la modificări minime până la "
    "afectare severă, cu dispariția aproape completă a spațiului articular.")

heading(doc, "3.4. Investigații suplimentare", 2)
para(doc,
    "În cazurile neclare sau atunci când se suspectează o altă afecțiune, pot fi necesare investigații "
    "suplimentare. Rezonanța magnetică oferă detalii fine despre cartilaj, despre osul subcondral și "
    "despre țesuturile moi din jur, fiind utilă în depistarea precoce a leziunilor. Tomografia computerizată "
    "evaluează foarte bine structura osoasă și ajută la planificarea intervenției chirurgicale. Analizele "
    "de laborator nu confirmă coxartroza, dar sunt importante pentru a o diferenția de afecțiunile "
    "inflamatorii sau infecțioase, cum ar fi poliartrita reumatoidă.")
para(doc,
    "În concluzie, diagnosticul de coxartroză se pune prin coroborarea datelor clinice cu cele imagistice. "
    "Niciuna dintre metode nu este suficientă singură: durerea și limitarea mișcării orientează medicul, "
    "iar radiografia confirmă și stadializează boala, ceea ce permite alegerea unei conduite terapeutice "
    "adecvate, inclusiv a unui program kinetic potrivit.")

# ---------------- CAPITOLUL 4 ----------------
heading(doc, "4. Program kinetic în recuperarea bolnavului cu boala Alzheimer", 1)
para(doc,
    "Boala Alzheimer este o afecțiune neurodegenerativă care duce, în timp, la pierderea progresivă a "
    "memoriei, a capacității de orientare și a funcțiilor cognitive în general. Deși este percepută în "
    "primul rând ca o boală a minții, ea afectează treptat și partea motorie: pacienții devin mai lenți, "
    "mai nesiguri pe picioare, își pierd coordonarea și echilibrul, ceea ce crește mult riscul de cădere. "
    "Tocmai de aceea, kinetoterapia are un rol important, atât pentru menținerea mobilității, cât și "
    "pentru încetinirea declinului general.")

heading(doc, "4.1. Obiectivele programului kinetic", 2)
para(doc, "Un program kinetic adresat acestor pacienți urmărește câteva obiective realiste:")
bullet(doc, "menținerea cât mai mult timp a mobilității și a independenței în activitățile zilnice;")
bullet(doc, "îmbunătățirea echilibrului și a coordonării, pentru prevenirea căderilor;")
bullet(doc, "păstrarea forței musculare și a unei condiții fizice generale bune;")
bullet(doc, "stimularea cognitivă prin mișcare, folosind exerciții care implică și atenția sau memoria;")
bullet(doc, "ameliorarea stării psihice și reducerea agitației sau a apatiei.")

heading(doc, "4.2. Principii de lucru specifice", 2)
para(doc,
    "Lucrul cu pacientul cu Alzheimer presupune câteva adaptări. Ședințele trebuie să fie scurte, "
    "repetate și desfășurate într-un mediu liniștit, familiar, fără factori care distrag atenția. "
    "Comenzile se dau simplu, clar, una câte una, însoțite de demonstrație. Rutina și constanța orelor de "
    "lucru dau pacientului un sentiment de siguranță. Răbdarea, tonul calm și încurajările permanente sunt "
    "la fel de importante ca exercițiile în sine.")

heading(doc, "4.3. Conținutul programului", 2)
para(doc,
    "Programul propriu-zis combină mai multe tipuri de exerciții, dozate în funcție de stadiul bolii și de "
    "capacitatea pacientului.")
bullet(doc,
    "Exerciții de mers și de ritm: mersul pe distanțe scurte, cu schimbări de direcție, urcatul și "
    "coborâtul câtorva trepte, eventual mersul în ritmul muzicii, care stimulează și partea afectivă.")
bullet(doc,
    "Exerciții de echilibru: menținerea poziției stând, transferul greutății de pe un picior pe altul, "
    "mersul pe o linie, toate executate inițial cu sprijin, pentru siguranță.")
bullet(doc,
    "Exerciții de coordonare și de motricitate fină: prinderea și aruncarea unei mingi ușoare, mișcări ale "
    "mâinilor care imită gesturi din viața zilnică, manipularea unor obiecte.")
bullet(doc,
    "Exerciții de mobilitate articulară și întinderi ușoare, pentru a preveni redoarea și retracturile.")
bullet(doc,
    "Exerciții de tip dublă sarcină, în care pacientul merge și, în același timp, numără, denumește "
    "obiecte sau răspunde la întrebări simple, ceea ce antrenează simultan corpul și mintea.")

heading(doc, "4.4. Precauții", 2)
para(doc,
    "Siguranța rămâne pe primul loc. Spațiul de lucru trebuie eliberat de obstacole, încălțămintea să fie "
    "stabilă, iar supravegherea permanentă. Efortul se oprește la primele semne de oboseală, de confuzie "
    "sau de agitație. Pe măsură ce boala avansează, obiectivele se reorientează de la îmbunătățire spre "
    "menținere și apoi spre prevenirea complicațiilor imobilizării, cum ar fi escarele sau pneumonia.")
para(doc,
    "Chiar dacă boala Alzheimer nu poate fi vindecată, un program kinetic adaptat și aplicat constant "
    "aduce beneficii reale: pacientul rămâne mai mult timp activ, riscul de cădere scade, iar calitatea "
    "vieții, atât a bolnavului, cât și a celor care îl îngrijesc, se îmbunătățește.")

# ---------------- CONCLUZII ----------------
heading(doc, "Concluzii", 1)
para(doc,
    "Temele abordate în această lucrare arată, fiecare în felul ei, cât de complexă și de utilă este "
    "kinetoterapia. Principiile pe care se sprijină îi dau coerență și siguranță, iar înțelegerea "
    "calităților motrice oferă terapeutului instrumentele necesare pentru a construi programe eficiente. "
    "Diagnosticarea corectă a unei afecțiuni precum coxartroza este pasul fără de care nu se poate vorbi "
    "de o recuperare bine țintită, iar exemplul programului destinat bolnavului cu Alzheimer demonstrează "
    "că mișcarea își păstrează valoarea terapeutică chiar și acolo unde vindecarea nu este posibilă.")
para(doc,
    "Dincolo de aspectele tehnice, rămâne ideea că în centrul oricărui demers kinetic se află pacientul, "
    "cu nevoile și posibilitățile lui concrete. Adaptarea permanentă, răbdarea și colaborarea dintre "
    "terapeut și pacient sunt, în cele din urmă, ceea ce transformă teoria în rezultate.")

# ---------------- BIBLIOGRAFIE ----------------
heading(doc, "Bibliografie", 1)
biblio = [
    "Sbenghe, T. – Kinetologie profilactică, terapeutică și de recuperare, Editura Medicală, București.",
    "Sbenghe, T. – Recuperarea medicală a sechelelor posttraumatice ale membrelor, Editura Medicală, București.",
    "Cordun, M. – Kinetologie medicală, Editura Axa, București.",
    "Cordun, M. – Kinantropometrie, Editura CD Press, București.",
    "Marcu, V., Dan, M. (coord.) – Kinetoterapie / Physiotherapy, Editura Universității din Oradea.",
    "Dragnea, A., Bota, A. – Teoria activităților motrice, Editura Didactică și Pedagogică, București.",
    "Popescu, R., Trăistaru, R., Badea, P. – Ghid de evaluare clinică și funcțională în recuperarea medicală, Editura Medicală Universitară, Craiova.",
    "Ionescu, A. – Gimnastica medicală, Editura All, București.",
    "Kiss, I. – Fiziokinetoterapia și recuperarea medicală în afecțiunile aparatului locomotor, Editura Medicală, București.",
    "Sidenco, E.L. – Coloana vertebrală și membrul inferior. Evaluarea mioarticulară în kinetoterapie, Editura Fundației România de Mâine, București.",
]
for i, b in enumerate(biblio, start=1):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Cm(1)
    p.paragraph_format.first_line_indent = Cm(-1)
    r = p.add_run(f"{i}. {b}")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

enable_update_fields_on_open(doc)
doc.save("Referat_kinetoterapie.docx")
print("Document salvat: Referat_kinetoterapie.docx")
