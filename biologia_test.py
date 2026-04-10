import tkinter as tk
from tkinter import messagebox, filedialog
import random
import os

# ============================================================
# BANKA OTÁZOK - všetky otázky sú z dokumentu biológia
# Všetky možnosti sú rovnako dlhé a špecifické.
# ============================================================

OTAZKY = [
    # --- DEDIČNOSŤ ---
    (
        "Čo presne z biologického hľadiska znamená pojem gén?",
        ["Základná fyziologická jednotka energetického metabolizmu, presný úsek vnútornej mitochondrie", 
         "Základná štruktúrovaná jednotka genetickej informácie, presný úsek nukleovej kyseliny", 
         "Základná mikroskopická jednotka povrchovej bunkovej steny, presný úsek zloženej celulózy"],
        1
    ),
    (
        "V akej presnej bunkovej štruktúre je bezpečne uložená genetická informácia?",
        ["Nachádza sa presne izolovaná vo vonkajšej ochrannej polopriepustnej bunkovej membráne", 
         "Nachádza sa rozptýlená a neusporiadane plávajúca vo voľnej tekutej bunkovej cytoplazme", 
         "Nachádza sa bezpečne sústredená a voľne chránená priamo vo vnútri malého bunkového jadra"],
        2
    ),
    (
        "Akým biologickým procesom sa presne prenáša genetická informácia z rodičov na ich potomkov?",
        ["Zabezpečuje ho výhradne zložitý systém prenosu mikroskopickými rozmnožovacími pohlavnými bunkami", 
         "Zabezpečuje ho rýchly vnútorný obeh prostredníctvom prúdenia bohatej a veľmi výživnej krvnej plazmy", 
         "Zabezpečuje ho priama plynulá respiračná fyziologická výmena obohateného dýchaného vzdušného kyslíka"],
        0
    ),
    (
        "Ktorými primárnymi javmi a významnými mechanizmami sa vo svojej podstate zaoberá odbor genetika?",
        ["Sústreďuje sa na skúmanie princípov určujúcich zložitú dedičnosť a trvalú biologickú premenlivosť", 
         "Sústreďuje sa na pozorovanie postupného historického biologického rastu a vývoja raného embrya", 
         "Sústreďuje sa na podrobnú teoretickú katalogizáciu a triedenie nájdených i žijúcich organizmov"],
        0
    ),
    (
        "Ktorá významná historická postava vedy je oficiálne a dlhodobo považovaná za zakladateľa genetiky?",
        ["Mimoriadne významný a vo svete uznávaný dôležitý anglický bádateľ a prírodovedec Charles Darwin", 
         "Významný a vo svete mimoriadne uznávaný rehoľník, biológ a prírodovedec Johann Gregor Mendel", 
         "Mimoriadne významný a veľmi známy dôležitý prelomový francúzsky dlhoročný chemik Louis Pasteur"],
        1
    ),
    (
        "Akým bežným charakteristickým tvarom sa obvykle prejavujú mikroskopické vnútorné chromozómy?",
        ["Prejavujú sa spravidla veľmi symetrickým, mimoriadne presne stavaným ohraničeným guľovitým tvarom", 
         "Prejavujú sa spravidla veľmi úzkym tyčinkovitým, prípadne ojedinelým ohnutým a kruhovitým tvarom", 
         "Prejavujú sa spravidla voľným rôznorodým, štrukturálne asymetrickým a hranatým kockovitým tvarom"],
        1
    ),
    (
        "Kde presne v anatomickej štruktúre typickej bunky sú dlhodobo a pravidelne umiestnené chromozómy?",
        ["Sú náhodne rozptýlené vo voľných nepravidelných otvorených štruktúrach v bunkovej tekutej cytoplazme", 
         "Sú pevne štrukturálne zabudované a nehybne plne zviazané priamo v povrchovej bunkovej membráne", 
         "Sú konštantne priamo zviazané a mimoriadne bezpečne fyzicky umiestnené v jadre samotnej bunky"],
        2
    ),
    (
        "Aké konkrétne kľúčové látky a makromolekuly primárne určujú fyziologickú štruktúru u chromozómov?",
        ["Chromozómy fyziologicky z väčšej časti zvyčajne tvoria veľmi silné rastlinné tuky a zložité cukry", 
         "Chromozómy fyziologicky preukázateľne tvoria najmä bielkoviny a presné nukleové kyseliny (DNA, RNA)", 
         "Chromozómy fyziologicky na svoje zloženie rovnako potrebujú zväčša iba lipidy a dostupné vitamíny"],
        1
    ),
    (
        "Čo presne chemicky definuje všeobecne populárna a celosvetovo vo vede známa a dôležitá skratka DNA?",
        ["Skratka presne definuje zložitú mimoriadne geneticky nosnú dôležitú a významnú deoxyribonukleovú kyselinu", 
         "Skratka odborne popisuje predovšetkým výživnú, i energeticky dôležitú voľnú deoxyglukózovú kyselinu", 
         "Skratka presne nazýva známu a bezfarebnú obyčajnú bežnú a trvalo spomínanú chemickú dihydronukleovú kyselinu"],
        0
    ),
    (
        "Na aký vizuálny geometrický alebo iný architektonický priestorový útvar sa veľmi podobá štruktúra molekuly DNA?",
        ["Charakterovo svojim vzhľadom pripomína iba zložito a jednoliaty nepretržitý a priamy rovný nekonečný reťazec", 
         "Svojím vzhľadom výnimočne nápadne v mikroskope pripomína nádhernú priestorovo špirálovitú spojenú dvojzávitnicu", 
         "Presným tvarom svojich atómov dokonale vo fyzickom mikroskope pripomína bezchybne rovinný veľmi hladký kruh"],
        1
    ),

    # --- PRENOS GENETICKÝCH INFORMÁCIÍ ---
    (
        "Z koľkých kompletných párov dôležitých chromozómov presne pozostáva chromozómová výbava zdravého jedinca človeka?",
        ["Tento mimoriadne dôležitý počet odborne presne zahŕňa výhradne 22 stálych párov (čo fyziologicky udáva 44 chromozómov)", 
         "Tento mimoriadne charakteristický počet u človeka plne predstavuje presne 23 párov (čo odborne udáva spolu celkovo 46 chromozómov)", 
         "Tento pre život dôležitý preskúmaný biologický počet veľmi pevne predstavuje limitne 24 párov (čo logicky celkovo udáva 48 chromozómov)"],
        1
    ),
    (
        "Do akej miery a z akého preukázateľného genetického pôvodného zdroja obvykle pochádzajú chromozómy v každom jednom páre?",
        ["Pre zaistenie bezchybného materinského prenosu bez ohľadu na pohlavie naisto oba v páre pochádzajú preukázateľne výhradne len od matky", 
         "Z dôvodu evolučnej rozmanitosti preukázateľne hneď jeden konkrétny chromozóm v danom páre pochádza priamo od otca a druhý zasa vždy od matky", 
         "S cieľom dominantného prenosu sily a schopností sa geneticky zaistí to, že okamžite preukázateľne obidva v páre pochádzajú výhradne iba od otca"],
        1
    ),
    (
        "Aký primárny dôležitý vzťah reprezentuje presný pomer i konkrétny konečný celkový počet zastúpených chromozómov pre dcérske i materské bunky?",
        ["Dcérske bunky majú kvôli intenzívnemu zabezpečeniu počiatočného rýchleho bunkového rastu významne odlišný a vždy jednoznačne niekoľkonásobne vyšší a väčší počet", 
         "V rámci dokonalého prenosu známych biologických informácií zachovávajú dcérske bunky vo svojom delení preukázateľne konštantný a vždy prísne zhodný rovnaký počet", 
         "Dcérske bunky majú zámerne kvôli malému vývojovému počiatočnému štádiu prítomne radikálne a preukázateľne vždy iba okrajovo veľmi zmenšený, redukovaný polovičný počet"],
        1
    ),
    (
        "Aký významný sprievodný dej obvykle vždy pravidelne nastáva priam počiatočne a voľne pri procese a bežnom mikroskopickom prenose genetických dôležitých informácií?",
        ["S cieľom zachovať úložný jadrový fyziologický voľný priestor novým vyvíjajúcim bunkám zákonite postupne nasleduje celkový rozpad prítomných starších pôvodných vlákien DNA", 
         "Vzhľadom na priamu dôležitosť pri bezchybnom kopírovaní sady vždy fyziologicky bezpochyby nutne nasleduje dôležité systematické a komplexné identické zdvojenie replikácie DNA", 
         "Postupným logickým náročným plnohodnotným opotrebovaním vyčerpaného genetického deleného materiálu nevyhnutne nasleduje dlhodobé a i kritické výrazné fyzické zmenšenie jadra"],
        1
    ),
    (
        "Okrem bežných buniek, akým presným počtom opakovaní redukčných fáz sa delia v človeku priamo zrejúce citlivé funkčné dôležité pohlavné bunky?",
        ["Pri svojom pomerne priamom rýchlom procese bežnej bunky sa systematicky plynulo jednoducho redukčne a obvykle plnohodnotne fyziologicky procesne takmer výhradne delia presne iba jedenkrát", 
         "Z dôvodu striktného plnohodnotne požadovaného úbytku genetických zásobných štruktúr pred predpokladaným plánovaným splynutím postupujú nezvyčajné redukčné delenie mimoriadne presne až dvakrát", 
         "V snahe logického ušetrenia drahocennej mimoriadne vzácnej získanej voľnej vnútornej dôležitej energie prejavujú celkovú potrebu preukázateľného a prísne riadeného štruktúrnej minimalizácie delenia presne trikrát"],
        1
    ),
    (
        "Aká významná logická kvantitatívna a dôležitá číselná zmena sa vo vzťahu cielene udiava s počtom chromozómov počas presného a delenia živobytotvorných pohlavných buniek?",
        ["Z mimoriadne biologicky prirodzene i dôležitého udržateľného logického dôvodu dlhodobého zotrvačného biologického zachovania informácie pre trvalú budúcnosť zostáva tento nemenne rovnaký", 
         "Kvôli fyziologicky prísne plánovanému záverečnému stretnutiu s odlišným kompatibilným vonkajším jedincom, tento počet zotrvačne trvale cielene v procese zmenšuje po dlhšom priamom procese priamo na zdravú polovicu", 
         "Pre dlhodobo úspešný a spoľahlivý dynamický neprerušený fyzický i veľmi zložitý prenos veľkého zdravého materiálu sa v útrobách preukázateľne z dôvodu zálohy veľmi bezodkladne počet ich génov obratom rýchlo zdvojnásobuje"],
        1
    ),

    # --- DEDIČNOSŤ A PREMENLIVOSŤ ---
    (
        "Ako sa komplexne v genetickej a biologickej odbornej sfére mimoriadne definuje a inak presnejšie popisuje vžitý ustálený výraz premenlivosť?",
        ["Jednoznačne vyjadruje fyziologickú i genetickú dlhodobú prísnu voľne danú trvalú obmedzujúcu a hlboko zakorenenú nehybnú neschopnosť druhových rodupríbuzných organizmov pružne a včasne a zložito sa v priebehu vyvíjať či premenlivo a občasne akokoľvek i málo meniť", 
         "Termín definuje významnú význačnú trvalo nevyhnutnú i plne dôležitú úžasnú silne preukázateľnú adaptívnu evolučnú a prítomnú schopnosť rozličných biologických jedincov, ktorí pochádzajú z rovnakého druhu, navzájom sa od seba líšiť unikátnymi znakmi a vlastnosťami", 
         "Pomenováva okrajovú bezpredmetnú fyziologickú vlastnosť prechodne dočasnej výhradne prejavovej biologicky vyčlenenej voľnej neobmedzujúcej premennej jedinečnej fyzickej nestabilnej i dočasnej premenlivej logickej i neprejavenej zriedkavej okrajovej meniteľnej dočasnej rýchlej neúplnej drobnej povrchovej vo vývoji neschopnej zmeny"],
        1
    ),
    (
        "Ktorý odborný akademický termín sa najčastejšie používa na označenie nededičnej premenlivosti vyvolanej prostredím?",
        ["V zmysle trvalej zmeny genetického materiálu sa takáto vnútorná zmena trvalo narušujúca prítomný genóm najbežnejšie pomenúva termínom genetická mutácia", 
         "Na označenie vonkajších bežných povrchových neprítomných a nestálych odoziev bežne vyvolaných prostredím slúži vedecký medzinárodný termín modifikácia", 
         "Pri vysvetľovaní radikálnejších generačných prispôsobivých foriem výskytu dlhých časových epoch najšpecifickejšie zapadá vo fyziológii termín evolúcia"],
        1
    ),
    (
        "Ktorý z nasledujúcich faktorov v prostredí preukázateľne vyvoláva dedičnú premenlivosť prostredníctvom mutácie génov?",
        ["Normálna bežná trvalá dýchateľná vonkajšia voľná vzdušná zmes s prítomnosťou vyváženého množstva kyslíka potrebného pre život buniek", 
         "Rôzne nebezpečné fyzikálne faktory ako ultrafialové a rádioaktívne žiarenie alebo chemické látky v potrave, vode a liekoch", 
         "Bežná a prirodzená prechodná zmena vonkajšej vlhkosti a tlaku vzduchu, ktorá nespôsobuje žiadne trvalé zmeny v štruktúre DNA"],
        1
    ),
    (
        "Čo je podstatou biologického procesu známeho ako šľachtenie rastlín a živočíchov?",
        ["Cielené a zámerné vzájomné kríženie vybraných jedincov s cieľom získania úplne nových odrôd rastlín a plemien zvierat s lepšími vlastnosťami", 
         "Prirodzený a náhodný proces výberu silnejších jedincov v divokej prírode bez akéhokoľvek zásahu človeka do ich reprodukčného cyklu", 
         "Laboratórne klonovanie identických kópií organizmov zo somatických buniek bez potreby pohlavného rozmnožovania alebo genetickej rekombinácie"],
        0
    )
]


class BiologiaTestApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Biológia – Testovanie vedomostí")
        self.root.geometry("900x700")
        self.root.configure(bg="#1a1a2e")
        self.root.resizable(False, False)

        # Fonty
        self.font_title = ("Segoe UI", 22, "bold")
        self.font_question = ("Segoe UI", 13, "bold")
        self.font_btn = ("Segoe UI", 12)
        self.font_score = ("Segoe UI", 16, "bold")
        self.font_small = ("Segoe UI", 11)

        # Farby
        self.bg = "#1a1a2e"
        self.fg = "#e0e0e0"
        self.accent = "#0f3460"
        self.correct_color = "#2ecc71"
        self.wrong_color = "#e74c3c"
        self.btn_bg = "#16213e"
        self.btn_hover = "#0f3460"
        self.highlight = "#e94560"

        # Stav
        self.aktualne_otazky = []
        self.index_otazky = 0
        self.skore = 0
        self.odpovede_log = []  
        self.odpoved_vybrana = False

        self._vytvor_hlavne_menu()

    def _vytvor_hlavne_menu(self):
        self._vycisti()

        frame = tk.Frame(self.root, bg=self.bg)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="🧬 Biológia", font=self.font_title, bg=self.bg, fg=self.highlight).pack(pady=(0, 5))
        tk.Label(frame, text="Test vedomostí", font=("Segoe UI", 16), bg=self.bg, fg=self.fg).pack(pady=(0, 5))
        tk.Label(frame, text="20 otázok • A / B / C", font=self.font_small, bg=self.bg, fg="#888").pack(pady=(0, 30))

        btn = tk.Button(
            frame, text="▶  Začať test", font=self.font_btn, bg=self.highlight, fg="white",
            activebackground="#c0392b", activeforeground="white", relief="flat",
            cursor="hand2", padx=30, pady=10, command=self._zacat_test
        )
        btn.pack()

    def _zacat_test(self):
        # Ak je zoznam kratší, vezme sa plný počet, čo je ok.
        self.aktualne_otazky = random.sample(OTAZKY, min(20, len(OTAZKY)))
        self.index_otazky = 0
        self.skore = 0
        self.odpovede_log = []
        self._zobraz_otazku()

    def _zobraz_otazku(self):
        self._vycisti()
        self.odpoved_vybrana = False

        otazka_text, moznosti, spravna = self.aktualne_otazky[self.index_otazky]

        top = tk.Frame(self.root, bg=self.accent, height=50)
        top.pack(fill="x")
        top.pack_propagate(False)

        pocet = len(self.aktualne_otazky)
        tk.Label(top, text=f"Otázka {self.index_otazky + 1} / {pocet}", font=self.font_small, bg=self.accent, fg="white").pack(side="left", padx=20)
        tk.Label(top, text=f"Skóre: {self.skore}", font=self.font_small, bg=self.accent, fg=self.correct_color).pack(side="right", padx=20)

        progress_frame = tk.Frame(self.root, bg="#0d1117", height=6)
        progress_frame.pack(fill="x")
        progress_frame.pack_propagate(False)
        pct = (self.index_otazky) / pocet
        bar = tk.Frame(progress_frame, bg=self.highlight, height=6, width=int(900 * pct))
        bar.place(x=0, y=0, height=6)

        q_frame = tk.Frame(self.root, bg=self.bg, padx=40, pady=20)
        q_frame.pack(fill="x")

        tk.Label(q_frame, text=otazka_text, font=self.font_question, bg=self.bg, fg="white", wraplength=800, justify="left").pack(anchor="w")

        self.btn_odpovede = []
        labels = ["A", "B", "C"]
        odp_frame = tk.Frame(self.root, bg=self.bg, padx=40)
        odp_frame.pack(fill="x", pady=10)

        for i, moznost in enumerate(moznosti):
            btn = tk.Button(
                odp_frame,
                text=f"{labels[i]})  {moznost}",
                font=self.font_btn,
                bg=self.btn_bg,
                fg=self.fg,
                activebackground=self.btn_hover,
                activeforeground="white",
                relief="flat",
                anchor="w",
                justify="left",
                wraplength=760,
                padx=20,
                pady=15,
                cursor="hand2",
                command=lambda idx=i: self._odpovedat(idx)
            )
            btn.pack(fill="x", pady=8)
            self.btn_odpovede.append(btn)

        self.feedback_label = tk.Label(self.root, text="", font=self.font_small, bg=self.bg, fg=self.fg, wraplength=800)
        self.feedback_label.pack(pady=(10, 5))

        self.btn_dalej = tk.Button(
            self.root, text="Ďalšia otázka  ▶", font=self.font_btn, bg=self.accent, fg="white",
            activebackground=self.btn_hover, activeforeground="white", relief="flat",
            cursor="hand2", padx=20, pady=8, command=self._dalsia_otazka
        )

    def _odpovedat(self, zvoleny_index):
        if self.odpoved_vybrana:
            return
        self.odpoved_vybrana = True

        otazka_text, moznosti, spravna = self.aktualne_otazky[self.index_otazky]
        labels = ["A", "B", "C"]

        if zvoleny_index == spravna:
            self.skore += 1
            self.btn_odpovede[zvoleny_index].configure(bg=self.correct_color, fg="white")
            self.feedback_label.configure(text="✅  Správna odpoveď!", fg=self.correct_color)
            self.odpovede_log.append((otazka_text, moznosti[zvoleny_index], True, moznosti[spravna]))
        else:
            self.btn_odpovede[zvoleny_index].configure(bg=self.wrong_color, fg="white")
            self.btn_odpovede[spravna].configure(bg=self.correct_color, fg="white")
            self.feedback_label.configure(
                text=f"❌  Nesprávne!\nSprávna odpoveď je:\n{labels[spravna]}) {moznosti[spravna]}",
                fg=self.wrong_color
            )
            self.odpovede_log.append((otazka_text, moznosti[zvoleny_index], False, moznosti[spravna]))

        for btn in self.btn_odpovede:
            btn.configure(state="disabled", cursor="arrow")

        self.btn_dalej.pack(pady=(5, 0))

    def _dalsia_otazka(self):
        self.index_otazky += 1
        if self.index_otazky >= len(self.aktualne_otazky):
            self._zobraz_vysledky()
        else:
            self._zobraz_otazku()

    def _zobraz_vysledky(self):
        self._vycisti()

        frame = tk.Frame(self.root, bg=self.bg)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="📊  Výsledky testu", font=self.font_title, bg=self.bg, fg=self.highlight).pack(pady=(0, 15))

        pocet = len(self.aktualne_otazky)
        pct = int(self.skore / pocet * 100) if pocet > 0 else 0
        if pct >= 80:
            hodnotenie = "Výborne! 🎉"
            farba = self.correct_color
        elif pct >= 50:
            hodnotenie = "Dobre 👍"
            farba = "#f39c12"
        else:
            hodnotenie = "Treba preopakovať učivo 📚"
            farba = self.wrong_color

        tk.Label(frame, text=f"{self.skore} / {pocet}  ({pct} %)", font=("Segoe UI", 28, "bold"), bg=self.bg, fg=farba).pack(pady=(0, 5))
        tk.Label(frame, text=hodnotenie, font=self.font_score, bg=self.bg, fg=farba).pack(pady=(0, 30))

        btn_frame = tk.Frame(frame, bg=self.bg)
        btn_frame.pack()

        tk.Button(
            btn_frame, text="🔄  Nový test", font=self.font_btn, bg=self.accent, fg="white",
            activebackground=self.btn_hover, activeforeground="white", relief="flat",
            cursor="hand2", padx=20, pady=10, command=self._zacat_test
        ).pack(side="left", padx=10)

        tk.Button(
            btn_frame, text="🏠  Hlavné menu", font=self.font_btn, bg=self.btn_bg, fg="white",
            activebackground=self.btn_hover, activeforeground="white", relief="flat",
            cursor="hand2", padx=20, pady=10, command=self._vytvor_hlavne_menu
        ).pack(side="left", padx=10)

        tk.Button(
            btn_frame, text="📄  Uložiť do Wordu", font=self.font_btn, bg="#27ae60", fg="white",
            activebackground="#219a52", activeforeground="white", relief="flat",
            cursor="hand2", padx=20, pady=10, command=self._ulozit_do_wordu
        ).pack(side="left", padx=10)

    def _ulozit_do_wordu(self):
        try:
            from docx import Document
            from docx.shared import Pt, RGBColor
        except ImportError:
            messagebox.showerror("Chyba", "Knižnica python-docx nie je nainštalovaná.\nSpustite: pip install python-docx")
            return

        cesta = filedialog.asksaveasfilename(
            defaultextension=".docx",
            filetypes=[("Word dokument", "*.docx")],
            initialfile=f"biologia_test_{self.skore}.docx",
            title="Uložiť test ako Word dokument"
        )
        if not cesta:
            return

        doc = Document()
        nadpis = doc.add_heading("Biológia – Test vedomostí", level=1)
        for run in nadpis.runs:
            run.font.color.rgb = RGBColor(0x0f, 0x34, 0x60)

        pocet = len(self.aktualne_otazky)
        pct = int(self.skore / pocet * 100) if pocet > 0 else 0
        doc.add_paragraph(f"Skóre: {self.skore} / {pocet}  ({pct} %)")
        doc.add_paragraph("")

        labels = ["A", "B", "C"]

        for i, (otazka_text, moja_odpoved, spravne, spravna_odpoved) in enumerate(self.odpovede_log):
            povodna = self.aktualne_otazky[i]
            moznosti = povodna[1]

            p = doc.add_paragraph()
            run = p.add_run(f"{i + 1}. {otazka_text}")
            run.bold = True
            run.font.size = Pt(12)

            for j, moznost in enumerate(moznosti):
                p2 = doc.add_paragraph(f"    {labels[j]})  {moznost}")
                p2.paragraph_format.space_after = Pt(2)

            if spravne:
                vysl = doc.add_paragraph()
                run = vysl.add_run(f"    ✓ Tvoja odpoveď: {moja_odpoved} – SPRÁVNE")
                run.font.color.rgb = RGBColor(0x27, 0xAE, 0x60)
                run.bold = True
            else:
                vysl = doc.add_paragraph()
                run = vysl.add_run(f"    ✗ Tvoja odpoveď: {moja_odpoved} – NESPRÁVNE")
                run.font.color.rgb = RGBColor(0xE7, 0x4C, 0x3C)
                run.bold = True

                vysl2 = doc.add_paragraph()
                run2 = vysl2.add_run(f"    → Správna odpoveď: {spravna_odpoved}")
                run2.font.color.rgb = RGBColor(0x27, 0xAE, 0x60)

            doc.add_paragraph("")

        doc.save(cesta)
        messagebox.showinfo("Uložené", f"Test bol uložený do:\n{cesta}")

    def _vycisti(self):
        for widget in self.root.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = BiologiaTestApp(root)
    root.mainloop()
