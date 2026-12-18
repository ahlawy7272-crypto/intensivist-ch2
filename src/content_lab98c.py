# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="drop",
    title="ليه بنستخدم الكمادات الباردة",
    tile_label="ليه الكمادات",
    key="lab98_why",
    dc_head="Intro",
    paras=[
        "لما نتكلم عن الـ " + EN("Cold Compresses") + "، هنقول إن أكتر استخدام ليها للمريض اللي بيكون " + EN("Feverish."),
        "والسؤال دلوقتي: إزاي بتتعامل مع حالة " + EN("Feverish") + "؟",
    ],
    rows=[
        (EN("Cold Compresses"), "أكتر استخدام ليها للمريض الـ Feverish."),
        ("السؤال", "إزاي بتتعامل مع الحالة دي؟"),
    ],
    rfl=["أكتر استخدام للكمادات الباردة هي الحمى.",
         "الهدف تبريد الدم.",
         "بعدها تبريد الأعضاء."],
    prec=["اتأكد من درجة الحرارة.",
          "اتأكد من سبب الحمى.",
          "اتأكد من عدم وجود قشعريرة شديدة."],
    nurse=[("وقت الحمى", ["درجة الحرارة.",
                     "حالة المريض.",
                     "القشعريرة."]),
           ("بلّغ", ["أي ارتفاع مستمر.",
                    "أي رجفة شديدة."])],
    tips=["أكتر استخدام للـ Cold Compresses هو المريض الـ Feverish، والسؤال إزاي نتعامل مع الحالة دي."],
))

CARDS.append(dict(
    tile="2", ico="clip",
    title="ستة أماكن على الرقبة",
    tile_label="الرقبة",
    key="lab98_neck",
    dc_head="Point 1 — Neck",
    paras=[
        "محتاجين " + EN("Cold Agent") + "، ولكل زجاجة محلول هنحتاج " + EN("6."),
        "اتنين منهم على الـ " + EN("Neck") + ": واحدة " + EN("Right") + " والتانية " + EN("Left."),
        "لأن فيه عندنا في المنطقة دي الـ " + EN("Carotid Artery") + " وماشي فوقه الـ " + EN("Jugular Veins."),
    ],
    rows=[
        ("العدد", "6 لكل زجاجة محلول."),
        (EN("Neck"), "واحدة " + EN("Right") + " وواحدة " + EN("Left.")),
        ("ليه", EN("Carotid Artery") + " وماشي فوقه " + EN("Jugular Veins.")),
    ],
    figs=[("/workspace/site/src/img/hc289_neck.jpg", "ص 289 — Carotid artery و jugular veins")],
    rfl=["6 أماكن لكل زجاجة محلول.",
         "اتنين على الرقبة (يمين وشمال).",
         "عشان الـ Carotid Artery والـ Jugular Veins."],
    prec=["اتأكد من المكان الصح.",
          "اتأكد من وجود عازل على الجلد.",
          "اتأكد من ثبات الكمادة."],
    nurse=[("وقت التبريد", ["مكان الكمادة.",
                       "العازل.",
                       "ثبات الكمادة."]),
           ("بلّغ", ["أي زرقة أو تنميل في الرقبة."])],
    tips=["على الرقبة بنحط اتنين: واحدة يمين وواحدة شمال، عشان الـ Carotid Artery والـ Jugular Veins."],
))

CARDS.append(dict(
    tile="3", ico="steps",
    title="ستة أماكن تحت الإبط",
    tile_label="تحت الإبط",
    key="lab98_axilla",
    dc_head="Point 1 — Axilla",
    paras=[
        "واتنين تحت الـ " + EN("Axilla") + ": واحدة " + EN("Right") + " والتانية " + EN("Left."),
        "لأن في المنطقة دي عندك " + EN("Axillary Artery") + " وماشي فوقه " + EN("Axillary Vein."),
    ],
    rows=[
        (EN("Axilla"), "واحدة " + EN("Right") + " وواحدة " + EN("Left.")),
        ("ليه", EN("Axillary Artery") + " وماشي فوقه " + EN("Axillary Vein.")),
    ],
    figs=[("/workspace/site/src/img/hc289_axilla.jpg", "ص 289 — Axillary artery و axillary vein")],
    rfl=["اتنين تحت الإبط.",
         "واحدة يمين وواحدة شمال.",
         "عشان الـ Axillary Artery والـ Axillary Vein."],
    prec=["اتأكد من رفع الإيد.",
          "اتأكد من وضع الكمادة صح.",
          "اتأكد من العازل."],
    nurse=[("وقت التبريد", ["مكان الكمادة.",
                       "وضع الإيد.",
                       "العازل."]),
           ("بلّغ", ["أي تنميل في الإيد."])],
    tips=["تحت الإبط بنحط اتنين: يمين وشمال، عشان الـ Axillary Artery والـ Axillary Vein."],
))

CARDS.append(dict(
    tile="4", ico="chart",
    title="ستة أماكن على المثلث الفخذي",
    tile_label="المثلث الفخذي",
    key="lab98_femoral",
    dc_head="Point 1 — Femoral Triangle",
    paras=[
        "واتنين على الـ " + EN("Femoral Triangle") + ": واحدة " + EN("Right") + " والتانية " + EN("Left."),
        "لأن في المنطقة دي عندك " + EN("Femoral Artery") + " وماشي فوقه " + EN("Femoral Vein."),
    ],
    rows=[
        (EN("Femoral Triangle"), "واحدة " + EN("Right") + " وواحدة " + EN("Left.")),
        ("ليه", EN("Femoral Artery") + " وماشي فوقه " + EN("Femoral Vein.")),
    ],
    figs=[("/workspace/site/src/img/hc289_femoral.jpg", "ص 289 — Femoral artery و femoral vein")],
    rfl=["اتنين على الـ Femoral Triangle.",
         "واحدة يمين وواحدة شمال.",
         "عشان الـ Femoral Artery والـ Femoral Vein."],
    prec=["اتأكد من المكان الصح.",
          "اتأكد من العازل.",
          "اتأكد من ثبات الكمادة."],
    nurse=[("وقت التبريد", ["مكان الكمادة.",
                       "العازل.",
                       "ثبات الكمادة."]),
           ("بلّغ", ["أي تنميل في الرجل."])],
    tips=["على الـ Femoral Triangle بنحط اتنين: يمين وشمال، عشان الـ Femoral Artery والـ Femoral Vein."],
))

CARDS.append(dict(
    tile="5", ico="check",
    title="النتيجة: تبريد الدم كله",
    tile_label="تبريد الدم",
    key="lab98_result",
    dc_head="Point 1 — Result",
    paras=[
        "وبكدا انت عملت " + EN("Cooling") + " للدم الموجود في الجسم كله.",
        "الأماكن الستة دي هي الأماكن الكبيرة اللي الأوعية الدموية فيها قريبة من السطح.",
    ],
    rows=[
        ("الأماكن", EN("Neck") + " + " + EN("Axilla") + " + " + EN("Femoral Triangle") + " (يمين وشمال)."),
        ("النتيجة", EN("Cooling") + " للدم في الجسم كله."),
    ],
    rfl=["6 أماكن: 2 رقبة + 2 إبط + 2 فخذ.",
         "النتيجة تبريد الدم في الجسم كله.",
         "بعدها نبدأ تبريد الأعضاء."],
    prec=["اتأكد من الأماكن الستة كلها.",
          "اتأكد من العازل في كل مكان.",
          "اتأكد من متابعة الحرارة."],
    nurse=[("وقت التبريد", ["الأماكن الستة.",
                       "العازل.",
                       "درجة الحرارة."]),
           ("بلّغ", ["أي قشعريرة أو رجفة."])],
    tips=["6 أماكن: اتنين رقبة + اتنين إبط + اتنين فخذ، وبكدا عملت Cooling للدم الموجود في الجسم كله."],
))
