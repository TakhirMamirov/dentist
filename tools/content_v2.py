# Profile facts and further expertise, used by both versions (v1 and v2),
# plus a few v2-only headings. Everything else comes from content.py.
# Facts below are from her profile on the Natus Dental Group site (stomat.lv).

V2 = {}

V2["en"] = {
    "facts": [
        ("Education", "Rīga Stradiņš University, Faculty of Dentistry, 2013"),
        ("Training", "Clinical internship in Germany"),
        ("Experience", "10+ years of clinical practice"),
        ("Practice", "Rīga, Latvia"),
    ],
    "profile_label": "Profile",
    "profile_title": "Certified dentist in Rīga",
    "expertise_title": "Further expertise",
    "expertise": [
        "Endodontics (root canal treatment)",
        "CEREC restorations",
        "Crowns",
        "Bite elevation",
        "Teeth whitening",
        "Implant treatment",
    ],
}

V2["lv"] = {
    "facts": [
        ("Izglītība", "Rīgas Stradiņa universitāte, Zobārstniecības fakultāte, 2013"),
        ("Stažēšanās", "Klīniskā stažēšanās Vācijā"),
        ("Pieredze", "Vairāk nekā 10 gadu klīniskā prakse"),
        ("Prakse", "Rīga, Latvija"),
    ],
    "profile_label": "Profils",
    "profile_title": "Sertificēta zobārste Rīgā",
    "expertise_title": "Papildu kompetences",
    "expertise": [
        "Endodontija (sakņu kanālu ārstēšana)",
        "CEREC restaurācijas",
        "Kroņi",
        "Sakodiena pacelšana",
        "Zobu balināšana",
        "Implantācija",
    ],
}

V2["ru"] = {
    "facts": [
        ("Образование", "Рижский университет имени Страдыня, факультет стоматологии, 2013"),
        ("Стажировка", "Клиническая практика в Германии"),
        ("Опыт", "Более 10 лет клинической практики"),
        ("Практика", "Рига, Латвия"),
    ],
    "profile_label": "Профиль",
    "profile_title": "Сертифицированный врач-стоматолог в Риге",
    "expertise_title": "Дополнительно",
    "expertise": [
        "Эндодонтия (лечение каналов)",
        "Реставрации по технологии CEREC",
        "Коронки",
        "Поднятие прикуса",
        "Отбеливание зубов",
        "Имплантация",
    ],
}

V2["de"] = {
    "facts": [
        ("Studium", "Rīga Stradiņš Universität, Fakultät für Zahnmedizin, 2013"),
        ("Weiterbildung", "Klinisches Praktikum in Deutschland"),
        ("Erfahrung", "Über 10 Jahre klinische Praxis"),
        ("Praxis", "Riga, Lettland"),
    ],
    "profile_label": "Profil",
    "profile_title": "Zertifizierte Zahnärztin in Riga",
    "expertise_title": "Weitere Kompetenzen",
    "expertise": [
        "Endodontie (Wurzelkanalbehandlung)",
        "CEREC-Restaurationen",
        "Kronen",
        "Bisshebung",
        "Zahnaufhellung",
        "Implantologie",
    ],
}

# Equipment section (both versions). Source: "Tehnoloģijas / Technologies"
# section of stomat.lv, the clinic where she works. Order: name, short type,
# explanation.
EQUIPMENT = {}

EQUIPMENT["en"] = {
    "nav": "Equipment",
    "label": "Equipment",
    "title": "Equipment I work with",
    "lead": "Modern digital equipment makes diagnosis more precise, treatment gentler and results more predictable.",
    "items": [
        ("CEREC", "Same-visit ceramic restorations",
         "The prepared tooth is scanned, the restoration is designed on screen and milled from a ceramic block on site, so a crown, inlay or veneer can often be completed in a single visit."),
        ("3Shape TRIOS", "Intraoral 3D scanner",
         "Digital impressions instead of impression paste: a precise 3D model of your teeth that is comfortable to take and used to plan and design restorations accurately."),
        ("Alltion microscope", "Treatment under magnification",
         "Optics with German-made apochromatic lenses give a magnified, well-lit view of the tooth, essential for root canal treatment and precise, minimally invasive work."),
        ("i-CAT 3D CT", "Cone-beam computed tomography",
         "Three-dimensional X-ray images of the jaws and teeth at a low radiation dose, for accurate diagnosis and for planning implants and complex treatment."),
        ("VITA furnace", "Firing dental ceramics",
         "Fully automatic, program-controlled firing of ceramic restorations. Precise control of temperature and vacuum determines the strength, fit and natural look of crowns and veneers."),
        ("VECTOR", "Gentle ultrasonic cleaning",
         "Ultrasonic treatment of tooth and root surfaces and gum pockets with a polishing fluid gently removes plaque, tartar and biofilm, cleaning and polishing at the same time."),
    ],
}

EQUIPMENT["lv"] = {
    "nav": "Aprīkojums",
    "label": "Aprīkojums",
    "title": "Aprīkojums, ar ko strādāju",
    "lead": "Mūsdienīga digitālā tehnika padara diagnostiku precīzāku, ārstēšanu saudzīgāku un rezultātu prognozējamāku.",
    "items": [
        ("CEREC", "Keramikas restaurācijas vienā vizītē",
         "Sagatavotais zobs tiek skenēts, restaurācija tiek modelēta datorā un uz vietas izfrēzēta no keramikas bloka, tāpēc kroni, inleju vai venīru bieži var izgatavot vienā vizītē."),
        ("3Shape TRIOS", "Intraorālais 3D skeneris",
         "Digitāli nospiedumi nospiedumu masas vietā: precīzs zobu 3D modelis, kura iegūšana ir komfortabla un kas ļauj precīzi plānot un veidot restaurācijas."),
        ("Alltion mikroskops", "Ārstēšana palielinājumā",
         "Optika ar Vācijā ražotām apohromatiskām lēcām sniedz palielinātu un labi apgaismotu skatu uz zobu, kas ir būtiski sakņu kanālu ārstēšanā un precīzā, saudzīgā darbā."),
        ("i-CAT 3D CT", "Konusa stara datortomogrāfija",
         "Trīsdimensiju rentgenattēli ar zemu starojuma devu, kas aptver žokļus un zobus, precīzai diagnostikai un implantu un sarežģītas ārstēšanas plānošanai."),
        ("VITA krāsns", "Keramikas apdedzināšana",
         "Pilnībā automātiska, programmvadīta keramikas restaurāciju apdedzināšana. Precīza temperatūras un vakuuma kontrole nosaka kroņu un venīru izturību, precizitāti un dabisko izskatu."),
        ("VECTOR", "Saudzīga ultraskaņas tīrīšana",
         "Zobu un sakņu virsmu un smaganu kabatu ultraskaņas apstrāde ar pulēšanas šķidrumu saudzīgi noņem aplikumu, zobakmeni un bioplēvi, vienlaikus tīrot un pulējot."),
    ],
}

EQUIPMENT["ru"] = {
    "nav": "Оборудование",
    "label": "Оборудование",
    "title": "Оборудование, с которым я работаю",
    "lead": "Современное цифровое оборудование делает диагностику точнее, лечение бережнее, а результат предсказуемее.",
    "items": [
        ("CEREC", "Керамические реставрации за один визит",
         "Подготовленный зуб сканируется, реставрация моделируется на компьютере и фрезеруется из керамического блока прямо в клинике, поэтому коронку, вкладку или винир часто можно изготовить за один визит."),
        ("3Shape TRIOS", "Внутриротовой 3D-сканер",
         "Цифровые слепки вместо слепочной массы: точная 3D-модель зубов, которую комфортно получить и по которой точно планируются и создаются реставрации."),
        ("Микроскоп Alltion", "Лечение под увеличением",
         "Оптика с апохроматическими линзами немецкого производства даёт увеличенное и хорошо освещённое изображение зуба, что важно при лечении каналов и точной, бережной работе."),
        ("КТ i-CAT", "Конусно-лучевая томография",
         "Трёхмерные рентгеновские снимки челюстей и зубов при низкой дозе облучения для точной диагностики и планирования имплантации и сложного лечения."),
        ("Печь VITA", "Обжиг керамики",
         "Полностью автоматический программируемый обжиг керамических реставраций. Точный контроль температуры и вакуума определяет прочность, точность прилегания и естественный вид коронок и виниров."),
        ("VECTOR", "Бережная ультразвуковая чистка",
         "Ультразвуковая обработка поверхностей зубов и корней и пародонтальных карманов с полирующей жидкостью бережно удаляет налёт, зубной камень и биоплёнку, одновременно очищая и полируя."),
    ],
}

EQUIPMENT["de"] = {
    "nav": "Ausstattung",
    "label": "Ausstattung",
    "title": "Ausstattung, mit der ich arbeite",
    "lead": "Moderne digitale Technik macht die Diagnose genauer, die Behandlung schonender und das Ergebnis besser vorhersehbar.",
    "items": [
        ("CEREC", "Keramikrestaurationen in einer Sitzung",
         "Der präparierte Zahn wird gescannt, die Restauration am Bildschirm konstruiert und vor Ort aus einem Keramikblock gefräst. So lassen sich Krone, Inlay oder Veneer oft in einer einzigen Sitzung fertigstellen."),
        ("3Shape TRIOS", "Intraoraler 3D-Scanner",
         "Digitale Abformung statt Abdruckmasse: ein präzises 3D-Modell der Zähne, angenehm in der Aufnahme und Grundlage für eine genaue Planung und Gestaltung von Restaurationen."),
        ("Alltion-Mikroskop", "Behandlung unter Vergrößerung",
         "Eine Optik mit apochromatischen Linsen aus deutscher Fertigung bietet eine vergrößerte, gut ausgeleuchtete Sicht auf den Zahn, wichtig für Wurzelkanalbehandlungen und präzises, schonendes Arbeiten."),
        ("i-CAT 3D-DVT", "Digitale Volumentomographie",
         "Dreidimensionale Röntgenaufnahmen von Kiefer und Zähnen bei geringer Strahlendosis für eine genaue Diagnose und die Planung von Implantaten und komplexen Behandlungen."),
        ("VITA Brennofen", "Brennen von Dentalkeramik",
         "Vollautomatisches, programmgesteuertes Brennen keramischer Restaurationen. Die genaue Steuerung von Temperatur und Vakuum bestimmt Festigkeit, Passgenauigkeit und natürliche Optik von Kronen und Veneers."),
        ("VECTOR", "Schonende Ultraschallreinigung",
         "Die Ultraschallbehandlung von Zahn- und Wurzeloberflächen sowie Zahnfleischtaschen mit einer Polierflüssigkeit entfernt Beläge, Zahnstein und Biofilm schonend und reinigt und poliert zugleich."),
    ],
}
