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

# Personal message (both versions). Source: her Instagram post of
# 16 September 2026 (Russian original); other languages translated.
# First paragraph is the opening question, shown larger.
QUOTE = {}

QUOTE["ru"] = {
    "label": "Несколько слов от меня",
    "paras": [
        "Что для вас значит по-настоящему найти своё дело?",
        "Для меня это путь, на котором постепенно понимаешь: это — моё. Стоматология вошла в мою жизнь уже больше 15 лет назад и со временем стала намного больше, чем просто профессией. Мне нравится точность и творчество, медицина и эстетика, знания и постоянное развитие. Но, если честно, самое ценное в моей работе — это люди. Вы.",
        "Каждый из вас приходит ко мне со своей историей. И мне очень дорого ваше доверие.",
        "Потому что доверить врачу свою улыбку — это гораздо больше, чем просто прийти на приём. Это позволить другому человеку увидеть то, что иногда хочется скрыть. Поэтому для меня так важны наши разговоры, ваши вопросы, ваши сомнения и даже ваши маленькие страхи. Мне хочется, чтобы рядом со мной вам было спокойно. Чтобы вы чувствовали: вас слышат, понимают и никуда не торопят.",
        "И я особенно люблю тот момент, когда после долгого пути вы впервые улыбаетесь мне совершенно иначе. Не потому, что «так положено после лечения». А потому, что вам действительно нравится ваша улыбка. В этот момент я чувствую огромную благодарность за то, что именно мне вы доверили стать частью этой перемены.",
        "Спасибо, что доверяете мне свои улыбки. Для меня это всегда очень лично.",
    ],
}

QUOTE["en"] = {
    "label": "A few words from me",
    "paras": [
        "What does it mean to you to truly find your calling?",
        "For me, it is a path on which you gradually realise: this is mine. Dentistry came into my life more than 15 years ago and over time became much more than just a profession. I love its precision and creativity, medicine and aesthetics, knowledge and constant growth. But honestly, the most valuable part of my work is people. You.",
        "Each of you comes to me with your own story, and your trust means a great deal to me.",
        "Because trusting a doctor with your smile is much more than simply coming to an appointment. It means letting another person see what you sometimes want to hide. That is why our conversations matter so much to me: your questions, your doubts and even your small fears. I want you to feel at ease with me. To feel that you are heard, understood and never rushed.",
        "And I especially love the moment when, after a long journey, you smile at me in a completely different way for the first time. Not because “that’s what you do after treatment”, but because you truly like your smile. In that moment I feel deeply grateful that you chose me to be part of this change.",
        "Thank you for trusting me with your smiles. For me, it is always very personal.",
    ],
}

QUOTE["lv"] = {
    "label": "Daži vārdi no manis",
    "paras": [
        "Ko jums nozīmē patiesi atrast savu aicinājumu?",
        "Man tas ir ceļš, kurā pamazām saproti: tas ir mans. Zobārstniecība ienāca manā dzīvē pirms vairāk nekā 15 gadiem un laika gaitā kļuva par daudz ko vairāk nekā tikai profesiju. Man patīk precizitāte un radošums, medicīna un estētika, zināšanas un nepārtraukta attīstība. Bet, godīgi sakot, visvērtīgākais manā darbā ir cilvēki. Jūs.",
        "Katrs no jums atnāk pie manis ar savu stāstu, un jūsu uzticēšanās man ir ļoti dārga.",
        "Jo uzticēt ārstam savu smaidu ir daudz vairāk nekā vienkārši atnākt uz pieņemšanu. Tas nozīmē ļaut citam cilvēkam ieraudzīt to, ko dažreiz gribas noslēpt. Tāpēc man tik svarīgas ir mūsu sarunas, jūsu jautājumi, šaubas un pat mazās bailes. Es vēlos, lai blakus man jūs justos mierīgi. Lai jūs justu, ka jūs uzklausa, saprot un nekur nesteidzina.",
        "Un īpaši man patīk brīdis, kad pēc ilga ceļa jūs pirmo reizi man uzsmaidāt pavisam citādi. Ne tāpēc, ka „tā pienākas pēc ārstēšanas”, bet tāpēc, ka jums patiešām patīk jūsu smaids. Tajā brīdī es jūtu milzīgu pateicību, ka tieši man uzticējāt kļūt par daļu no šīs pārmaiņas.",
        "Paldies, ka uzticat man savus smaidus. Man tas vienmēr ir ļoti personiski.",
    ],
}

QUOTE["de"] = {
    "label": "Ein paar Worte von mir",
    "paras": [
        "Was bedeutet es für Sie, wirklich seine Berufung zu finden?",
        "Für mich ist es ein Weg, auf dem man nach und nach erkennt: Das ist meins. Die Zahnmedizin kam vor mehr als 15 Jahren in mein Leben und ist mit der Zeit viel mehr geworden als nur ein Beruf. Ich liebe die Präzision und die Kreativität, Medizin und Ästhetik, Wissen und ständige Weiterentwicklung. Doch ehrlich gesagt ist das Wertvollste an meiner Arbeit der Mensch. Sie.",
        "Jeder von Ihnen kommt mit seiner eigenen Geschichte zu mir, und Ihr Vertrauen bedeutet mir sehr viel.",
        "Denn einer Ärztin sein Lächeln anzuvertrauen ist viel mehr als nur ein Termin. Es heißt, einem anderen Menschen zu zeigen, was man manchmal lieber verbergen möchte. Deshalb sind mir unsere Gespräche so wichtig: Ihre Fragen, Ihre Zweifel und sogar Ihre kleinen Ängste. Ich möchte, dass Sie sich bei mir ruhig und sicher fühlen. Dass Sie spüren: Sie werden gehört, verstanden und nie gedrängt.",
        "Besonders liebe ich den Moment, in dem Sie mich nach einem langen Weg zum ersten Mal ganz anders anlächeln. Nicht, weil man das „nach einer Behandlung eben so macht“, sondern weil Sie Ihr Lächeln wirklich mögen. In diesem Moment bin ich zutiefst dankbar, dass Sie gerade mir anvertraut haben, Teil dieser Veränderung zu sein.",
        "Danke, dass Sie mir Ihr Lächeln anvertrauen. Für mich ist das immer etwas sehr Persönliches.",
    ],
}
