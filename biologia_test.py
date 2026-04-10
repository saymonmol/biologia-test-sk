import tkinter as tk
from tkinter import messagebox, filedialog
import random
import os

# ============================================================
# BANKA OTÁZOK - všetky otázky sú z dokumentu biológia
# Všetky možnosti sú rovnako dlhé a špecifické.
# ============================================================

OTAZKY = [
    # --- DEDIČNOSŤ A PRENOS INFORMÁCIÍ ---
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
        "Ktorými primárnymi javmi a mechanizmami sa vo svojej podstate zaoberá odbor genetika?",
        ["Sústreďuje sa na skúmanie princípov určujúcich zložitú dedičnosť a trvalú biologickú premenlivosť", 
         "Sústreďuje sa na pozorovanie postupného historického biologického rastu a vývoja raného embrya", 
         "Sústreďuje sa na podrobnú teoretickú katalogizáciu a triedenie nájdených i žijúcich organizmov"],
        0
    ),
    (
        "Akým bežným charakteristickým tvarom sa obvykle prejavujú mikroskopické vnútorné chromozómy?",
        ["Prejavujú sa spravidla veľmi symetrickým, mimoriadne presne stavaným ohraničeným guľovitým tvarom", 
         "Prejavujú sa spravidla veľmi úzkym tyčinkovitým, prípadne ojedinelým ohnutým a kruhovitým tvarom", 
         "Prejavujú sa spravidla voľným rôznorodým, štrukturálne asymetrickým a hranatým kockovitým tvarom"],
        1
    ),
    (
        "Čo presne chemicky definuje všeobecne populárna a celosvetovo vo vede známa skratka DNA?",
        ["Skratka presne definuje zložitú mimoriadne geneticky nosnú dôležitú a významnú deoxyribonukleovú kyselinu", 
         "Skratka odborne popisuje predovšetkým výživnú, i energeticky dôležitú voľnú deoxyglukózovú kyselinu", 
         "Skratka presne nazýva známu a bezfarebnú obyčajnú bežnú a trvalo spomínanú chemickú dihydronukleovú kyselinu"],
        0
    ),
    (
        "Z koľkých kompletných párov dôležitých chromozómov presne pozostáva výbava zdravého človeka?",
        ["Počet u človeka plne predstavuje presne 22 stálych párov (čo fyziologicky udáva 44 chromozómov)", 
         "Počet u človeka plne predstavuje presne 23 párov (čo odborne udáva spolu celkovo 46 chromozómov)", 
         "Počet u človeka plne predstavuje presne 24 párov (čo logicky celkovo udáva 48 chromozómov)"],
        1
    ),
    (
        "Aký je konečný počet chromozómov v ľudských vyvinutých a zrelých pohlavných bunkách?",
        ["Vyznačujú sa plnou sadou všetkých chromozómov, čo u človeka predstavuje presne 46 kusov", 
         "Vyznačujú sa presne polovičnou sadou chromozómov, čo u človeka predstavuje presne 23 kusov", 
         "Vyznačujú sa redukovanou štvrtinovou sadou chromozómov, čo u človeka predstavuje presne 12 kusov"],
        1
    ),

    # --- DEDIČNOSŤ A PREMENLIVOSŤ ---
    (
        "Ako sa odborne nazýva jav, kedy sa jedinci rovnakého druhu od seba líšia znakmi a vlastnosťami?",
        ["Tento biologický jav nazývame prechodná modifikácia, ktorá nie je zapísaná v génoch jedinca", 
         "Tento biologický jav nazývame premenlivosť, ktorá umožňuje druhu reagovať na podmienky prostredia", 
         "Tento biologický jav nazývame stálosť druhu, ktorá zabezpečuje identický vzhľad všetkých jedincov"],
        1
    ),
    (
        "Čo je podstatou nededičnej premenlivosti, ktorú odborne nazývame aj modifikácia?",
        ["Spôsobuje trvalé a nevratné zmeny v génoch pohlavných buniek, ktoré sa prenášajú na potomkov", 
         "Spôsobuje len dočasné zmeny organizmu (napr. vzhľad), ktoré sa prispôsobujú prostrediu a nededia sa", 
         "Spôsobuje okamžité zdvojenie počtu chromozómov v jadre bunky, čím sa mení druhová vlastnosť"],
        1
    ),
    (
        "Aký vplyv má zvyčajne dedičná premenlivosť (mutácia) na živý organizmus?",
        ["Je pre organizmy takmer vždy prospešná a zabezpečuje im okamžitú ochranu pred predátormi", 
         "Je pre organizmy väčšinou škodlivá až smrteľná, hoci bola základnou podmienkou pre priebeh evolúcie", 
         "Nemá na organizmus absolútne žiadny vplyv, pretože zmeny v génoch sa v praxi nikdy neprejavia"],
        1
    ),
    (
        "Ktoré z nasledujúcich ochorení patrí medzi typické dedične podmienené poruchy človeka?",
        ["Bežné civilizačné ochorenie ako napr. silná obezita spôsobená nesprávnym spôsobom života", 
         "Závažná porucha zrážania krvi nazývaná hemofília, alebo porucha vnímania farieb - farbosleposť", 
         "Infekčné ochorenie dýchacích ciest ako napr. angína spôsobená bakteriálnou nákazou z okolia"],
        1
    ),
    (
        "Čo je hlavnou cieľovou úlohou genetického poradenstva pre mladé rodiny?",
        ["Zabezpečiť okamžitú liečbu akejkoľvek nákazlivej choroby, ktorá sa práve v rodine vyskytla", 
         "Umožniť predpovedať výskyt dedičných chorôb v rodinách a poskytnúť rady, ako im predchádzať", 
         "Zmeniť pomocou liekov genetickú informáciu rodičov tak, aby deti nemali žiadne zlé vlastnosti"],
        1
    ),

    # --- ŽIVOTNÉ PROSTREDIE A EKOLÓGIA ---
    (
        "Ktorá vedecká disciplína sa primárne zaoberá vzájomným pôsobením človeka a ekosystémov?",
        ["Klasická biológia rastlín, ktorá skúma stavbu tiel a životné podmienky machov a papradí", 
         "Moderná environmentalistika, ktorá využíva poznatky ekológie na ochranu životného prostredia", 
         "Geológia, ktorá podrobne skúma zloženie zemskej kôry a vývoj hornín v dávnej minulosti Zeme"],
        1
    ),
    (
        "Čo presne z vedeckého hľadiska skúma a definuje veda nazývaná ekológia?",
        ["Vzťahy medzi organizmami a ich životným prostredím, ako aj vzťahy medzi organizmami navzájom", 
         "Chemické zloženie pôdy a vody v rôznych geografických oblastiach bez ohľadu na živé tvory", 
         "Spôsoby priemyselnej výroby a ich vplyv na ekonomický rast krajín v rozvojových regiónoch"],
        0
    ),
    (
        "Z akých troch základných zložiek sa podľa učebnice skladá životné prostredie človeka?",
        ["Z biologických, bakteriálnych a vírusových zložiek, ktoré určujú zdravotný stav populácie", 
         "Z prírodných (voda), umelých (obydlia) a sociálnych zložiek (ostatní ľudia v okolí)", 
         "Z priemyselných, poľnohospodárskych a dopravných zložiek, ktoré tvoria základ ekonomiky"],
        1
    ),
    (
        "Ktoré zložky prostredia radíme medzi takzvané sociálne zložky životného prostredia?",
        ["Všetky nerastné suroviny a energetické zdroje, ktoré človek využíva na kúrenie a svietenie", 
         "Ostatní ľudia v našom okolí, ako sú napríklad spolužiaci, členovia rodiny alebo spolupracovníci", 
         "Všetky technické vymoženosti a umelo vytvorené stavby vrátane cestných komunikácií a mostov"],
        1
    ),

    # --- FAKTORY OVPLYVŇUJÚCE ŽIVOTNÉ PROSTREDIE ---
    (
        "Čo patrí medzi pozitívne ľudské zásahy do našej okolitej voľnej prírody?",
        ["Nadmerné využívanie chemických postrekov na poliach pre zabezpečenie vyššej úrody plodín", 
         "Plánovaná ochrana prírody a krajiny, výsadba mestských parkov alebo budovanie vetrolamov", 
         "Rozširovanie ťažby nerastných surovín v chránených oblastiach s cieľom získania drahých kovov"],
        1
    ),
    (
        "Aký negatívny environmentálny vplyv má spaľovanie fosílnych palív v elektrárňach?",
        ["Spôsobuje nadmerné hnojenie lesov, ktoré potom rastú oveľa rýchlejšie ako v minulosti", 
         "Vedie k vzniku nebezpečných kyslých dažďov a k posilňovaniu takzvaného skleníkového efektu", 
         "Zapríčiňuje okamžité vyčerpanie všetkých zásob podzemnej vody v okolí priemyselných zón"],
        1
    ),
    (
        "Ktoré z nasledujúcich zdrojov energie považujeme za takmer nevyčerpateľné?",
        ["Zásoby fosílnych palív ako sú ropa, zemný plyn a všetky druhy energetického uhlia", 
         "Prírodná energia Slnka, vetra, tečúcej vody a vnútorná geotermálna energia našej Zeme", 
         "Látky využívané v jadrovej energetike, najmä štiepne materiály získané z hĺbkovej ťažby"],
        1
    ),
    (
        "Čo sú to takzvané civilizačné ochorenia a aká je ich hlavná príčina?",
        ["Choroby spôsobené nesprávnym spôsobom života, znečisteným prostredím a nekvalitnou stravou", 
         "Výhradne dedičné poruchy, ktoré sa prenášajú z generácie na generáciu bez vplyvu prostredia", 
         "Krátkodobé vírusové infekcie, ktoré sa dajú vyliečiť bežne dostupnými antibiotikami v lekárni"],
        0
    ),
    (
        "Ktoré ochorenie radíme do skupiny civilizačných ochorení modernej doby?",
        ["Hemofília a iné vrodené poruchy zrážania krvi, ktoré majú genetický pôvod od rodičov", 
         "Cukrovka, rakovina, obezita alebo rôzne druhy silných alergií na látky v prostredí", 
         "Bežná svalová horúčka po nadmernom cvičení, ktorá po krátkom čase sama úplne ustúpi"],
        1
    ),

    # --- CHRÁNENÉ ÚZEMIA A STAROSTLIVOSŤ ---
    (
        "Čo je to národný park (v podmienkach Slovenskej republiky)?",
        ["Maloplošné územie v meste určené na rekreáciu obyvateľov a kosenie trávy pre zver", 
         "Veľkoplošné chránené územie s ekosystémami nezmenenými človekom, kde je ochrana prvoradá", 
         "Ohradený areál určený na chov ohrozených druhov zvierat za účelom ich predaja do zoo"],
        1
    ),
    (
        "Ktorý z nasledujúcich národných parkov sa nachádza na území Slovenska?",
        ["Národný park Yellowstone s unikátnymi gejzírmi a divokou prírodou v Severnej Amerike", 
         "Tatranský národný park (TANAP), ktorý patrí k našim najvýznamnejším a najstarším parkom", 
         "Národný park Serengeti v Afrike, známy obrovskými migráciami divých kopytníkov"],
        1
    ),
    (
        "Čo je hlavnou charakteristikou chránenej krajinnej oblasti (CHKO)?",
        ["Je to veľmi malé územie o rozlohe niekoľkých metrov štvorcových s jedným vzácnym stromom", 
         "Je to rozsiahlejšie územie s ekosystémami dôležitými na zachovanie celkovej biodiverzity", 
         "Ide o priestor vytvorený človekom na výskum umelej inteligencie a moderných technológií"],
        1
    ),
    (
        "Aký objekt môžeme podľa zákona zaradiť medzi takzvané prírodné pamiatky?",
        ["Veľké priemyselné haly, ktoré boli postavené v minulom storočí a stále slúžia výrobe", 
         "Maloplošný ekosystém alebo prírodný objekt, ako napríklad vzácna jaskyňa alebo skala", 
         "Moderné nákupné centrá postavené v blízkosti riek s cieľom zvýšenia cestovného ruchu"],
        1
    ),
    (
        "Čo je to takzvaná Červená kniha v kontexte ochrany prírody?",
        ["Učebnica dejepisu pre stredné školy, ktorá popisuje krvavé udalosti v dejinách Európy", 
         "Publikácia so zoznamom ohrozených, zriedkavých, vzácnych alebo inak významných druhov", 
         "Zoznam všetkých poľovníckych revírov a predpisov pre odstrel lesnej zveri v krajine"],
        1
    ),
    (
        "Ktorý z týchto živočíchov patrí medzi chránené druhy na území Slovenska?",
        ["Bežný potkan hnedý a myš domová, ktoré sa vyskytujú v blízkosti ľudských sídlisk", 
         "Orol skalný, rys ostrovid alebo korytnačka močiarna, ktorej počet vo voľnej prírode klesá", 
         "Holub domáci a vrabec domový, ktoré nie sú zákonom osobitne chránené ako vzácne druhy"],
        1
    ),
    (
        "Čo je to chránený areál (napr. Brezová stráň)?",
        ["Obrovské územie siahajúce cez niekoľko okresov, kde je úplne zakázaný akýkoľvek pohyb", 
         "Maloplošné územie s biocentrami regionálneho významu, ako je napríklad park či arborétum", 
         "Priestor určený na ťažbu bazaltu a iných kameňov pre potreby stavebného priemyslu"],
        1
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
        tk.Label(frame, text="Kompletný test (Genetika + Ekológia)", font=("Segoe UI", 16), bg=self.bg, fg=self.fg).pack(pady=(0, 5))
        tk.Label(frame, text="20 otázok • A / B / C", font=self.font_small, bg=self.bg, fg="#888").pack(pady=(0, 30))

        btn = tk.Button(
            frame, text="▶  Začať nový test", font=self.font_btn, bg=self.highlight, fg="white",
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
            initialfile=f"vysledky_testu_{self.skore}.docx",
            title="Uložiť test ako Word dokument"
        )
        if not cesta:
            return

        doc = Document()
        nadpis = doc.add_heading("Biológia – Výsledky testu", level=1)
        for run in nadpis.runs:
            run.font.color.rgb = RGBColor(0x0f, 0x34, 0x60)

        pocet = len(self.aktualne_otazky)
        pct = int(self.skore / pocet * 100) if pocet > 0 else 0
        doc.add_paragraph(f"Celkové skóre: {self.skore} / {pocet}  ({pct} %)")
        doc.add_paragraph("")

        labels = ["A", "B", "C"]

        for i, (otazka_text, moja_odpoved, spravne, spravna_odpoved) in enumerate(self.odpovede_log):
            p = doc.add_paragraph()
            run = p.add_run(f"{i + 1}. {otazka_text}")
            run.bold = True
            run.font.size = Pt(11)

            if spravne:
                vysl = doc.add_paragraph()
                run = vysl.add_run(f"    ✓ Tvoja správna odpoveď: {moja_odpoved}")
                run.font.color.rgb = RGBColor(0x27, 0xAE, 0x60)
            else:
                vysl = doc.add_paragraph()
                run = vysl.add_run(f"    ✗ Tvoja nesprávna odpoveď: {moja_odpoved}")
                run.font.color.rgb = RGBColor(0xE7, 0x4C, 0x3C)

                vysl2 = doc.add_paragraph()
                run2 = vysl2.add_run(f"    → Správna odpoveď mala byť: {spravna_odpoved}")
                run2.font.color.rgb = RGBColor(0x27, 0xAE, 0x60)

            doc.add_paragraph("")

        doc.save(cesta)
        messagebox.showinfo("Uložené", f"Test bol úspešne uložený do:\n{cesta}")

    def _vycisti(self):
        for widget in self.root.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = BiologiaTestApp(root)
    root.mainloop()
