# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="chart",
    title="فكرته وتقسيمه",
    tile_label="الفكرة",
    key="lab107_idea",
    dc_head="Crash Cart",
    paras=[
        EN("Crash Cart") + " بيتقسم لـ " + EN("Three parts") + " ومعاه " + EN("Two sides."),
        "والتقسيم ده هو الترتيب الـ " + EN("Ideal") + " اللي المفروض تبقى عليه العربة، مش مجرد الشكل اللي بنشوفه في المستشفيات.",
    ],
    rows=[
        ("التقسيم", EN("Three parts") + " + " + EN("Two sides.")),
        ("الجزء الأول", EN("The Upper Part (Top).")),
        ("الجزء التاني", EN("The Middle Part (Drawers).")),
        ("الجزء التالت", EN("The Lower Part.")),
    ],
    rfl=["3 أجزاء: علوي، أدراج، سفلي.",
         "وليها جانبين (يمين وشمال).",
         "الترتيب الـ Ideal اللي المفروض تبقى عليه."],
    prec=["اتأكد إن الأجزاء التلاتة موجودة.",
          "اتأكد إن كل حاجة في مكانها.",
          "اتأكد إن العربة متقفلة."],
    nurse=[("كل شيفت", ["الأجزاء التلاتة.",
                    "مكان كل حاجة.",
                    "قفل العربة."]),
           ("بلّغ", ["أي نقص في المحتوى."])],
    tips=["Crash Cart بتتقسم لـ Three parts (علوي، أدراج، سفلي) ومعاها Two sides، والترتيب ده هو الـ Ideal."],
))

CARDS.append(dict(
    tile="2", ico="monitor",
    title="الجزء العلوي (The Upper Part)",
    tile_label="الجزء العلوي",
    key="lab107_top",
    dc_head="1- The Upper Part (Top)",
    paras=[
        "الجزء العلوي بيحتوي على الـ " + EN("Large Equipment") + " زي الـ " + EN("Defibrillator") + " والـ " + EN("ECG Machine."),
        "وبيحتوي كمان على الـ " + EN("AMBU bag") + " ومعه الـ " + EN("Face Mask") + " والـ " + EN("Oxygen Tubing System") + " بتوعه.",
    ],
    rows=[
        (EN("Large Equipment"), EN("Defibrillator") + "، " + EN("ECG Machine.")),
        ("التهوية", EN("AMBU bag") + " + " + EN("Face Mask.")),
        ("الأكسجين", EN("Oxygen Tubing System.")),
    ],
    rfl=["Defibrillator و ECG Machine.",
         "AMBU bag مع Face Mask.",
         "Oxygen Tubing System."],
    prec=["اتأكد إن الـ Defibrillator مشحون.",
          "اتأكد من وجود الـ AMBU bag.",
          "اتأكد من وصلات الأكسجين."],
    nurse=[("كل شيفت", ["Defibrillator.",
                    "AMBU bag.",
                    "وصلات الأكسجين."]),
           ("بلّغ", ["أي جهاز مش شغال."])],
    tips=["الجزء العلوي فيه الـ Large Equipment (Defibrillator و ECG Machine) والـ AMBU bag مع الـ Face Mask والـ Oxygen Tubing System."],
))

CARDS.append(dict(
    tile="3", ico="vial",
    title="الدرج الأول (First Drawer)",
    tile_label="الدرج الأول",
    key="lab107_d1",
    dc_head="A. First Drawer",
    paras=[
        "الدرج الأول بيحتوي على كل الأدوية اللي بنستخدمها في الـ " + EN("Emergency Situations") + " زي الـ " + EN("Adrenaline, Atropine......."),
    ],
    rows=[
        ("المحتوى", "كل أدوية الطوارئ."),
        ("أمثلة", EN("Adrenaline, Atropine.")),
    ],
    rfl=["أدوية الطوارئ.",
         "Adrenaline و Atropine.",
         "اتأكد من تواريخ الصلاحية."],
    prec=["اتأكد من الأدوية الأساسية.",
          "اتأكد من تاريخ الصلاحية.",
          "اتأكد من الكميات."],
    nurse=[("كل شيفت", ["الأدوية.",
                    "الصلاحية.",
                    "الكميات."]),
           ("بلّغ", ["أي دواء ناقص أو منتهي."])],
    tips=["الدرج الأول فيه كل أدوية الطوارئ زي Adrenaline و Atropine."],
))

CARDS.append(dict(
    tile="4", ico="syr",
    title="الدرج التاني (Second Drawer)",
    tile_label="الدرج التاني",
    key="lab107_d2",
    dc_head="B. Second Drawer",
    paras=[
        "الدرج التاني فيه كل مستلزمات الـ " + EN("IV") + ": الـ " + EN("Syringes") + " والـ " + EN("Cannulas") + " بأنواعها المختلفة والـ " + EN("IV sets."),
        "وبيحتوي كمان على الـ " + EN("Tongue Depressors") + " والـ " + EN("Adhesive Tape."),
    ],
    rows=[
        ("مستلزمات الـ IV", EN("Syringes") + "، " + EN("Cannulas") + "، " + EN("IV sets.")),
        ("إضافات", EN("Tongue Depressors") + "، " + EN("Adhesive Tape.")),
    ],
    rfl=["Syringes و Cannulas و IV sets.",
         "Tongue Depressors.",
         "Adhesive Tape."],
    prec=["اتأكد من مقاسات الـ Cannulas.",
          "اتأكد من الـ IV sets.",
          "اتأكد من اللاصق."],
    nurse=[("كل شيفت", ["المقاسات.",
                    "IV sets.",
                    "اللاصق."]),
           ("بلّغ", ["أي نقص في المستلزمات."])],
    tips=["الدرج التاني: كل مستلزمات الـ IV (Syringes، Cannulas، IV sets) والـ Tongue Depressors والـ Adhesive Tape."],
))

CARDS.append(dict(
    tile="5", ico="bed",
    title="الدرج التالت (Third Drawer)",
    tile_label="الدرج التالت",
    key="lab107_d3",
    dc_head="C. Third Drawer",
    paras=[
        "الدرج التالت فيه كل الأدوات اللي بتستخدم في الـ " + EN("Airway Management."),
        "زي الـ " + EN("Oro/Naso Pharyngeal Airway") + " والـ " + EN("Endotracheal Tube") + " بمقاساتها والـ " + EN("Laryngeal Mask") + " والـ " + EN("Laryngoscope") + " والـ " + EN("Magill Forceps."),
    ],
    rows=[
        ("المجال", EN("Airway Management.")),
        ("الأدوات", EN("Oro/Naso Pharyngeal Airway") + "، " + EN("Endotracheal Tube") + " بمقاساتها، " + EN("Laryngeal Mask") + "، " + EN("Laryngoscope") + "، " + EN("Magill Forceps.")),
    ],
    rfl=["أدوات الـ Airway Management.",
         "Airways و ETT بمقاساتها.",
         "Laryngeal Mask و Laryngoscope و Magill Forceps."],
    prec=["اتأكد من مقاسات الـ ETT.",
          "اتأكد إن الـ Laryngoscope شغال.",
          "اتأكد من الـ Magill Forceps."],
    nurse=[("كل شيفت", ["المقاسات.",
                    "البطارية.",
                    "الأدوات."]),
           ("بلّغ", ["أي أداة ناقصة."])],
    tips=["الدرج التالت: أدوات الـ Airway Management — Oro/Naso Pharyngeal Airway، Endotracheal Tube بمقاساتها، Laryngeal Mask، Laryngoscope، Magill Forceps."],
))

CARDS.append(dict(
    tile="6", ico="clip",
    title="الدرج الرابع والخامس",
    tile_label="الدرج 4 و5",
    key="lab107_d45",
    dc_head="D. Fourth & E. Fifth Drawer",
    paras=[
        "الدرج الرابع (" + EN("Fourth Drawer") + ") فيه الـ " + EN("Instruments Trays") + " اللي بتستخدم في الـ " + EN("Emergency Situations") + " زي أدوات الـ " + EN("Venous Cut-Down") + " أو الـ " + EN("Central Line Insertion") + " أو الـ " + EN("Arterial Line") + " أو الـ " + EN("Tracheostomy."),
        "الدرج الخامس (" + EN("Fifth Drawer") + ") فيه كل أنواع الـ " + EN("Catheters") + " والـ " + EN("Tubes") + " اللي بتستخدم في الـ " + EN("ICU") + " زي الـ " + EN("Suction Cath") + " والـ " + EN("Urinary Cath (Foley – silicon)") + " والـ " + EN("NGT") + " والـ " + EN("Chest Tubes") + " بالمقاسات المختلفة بتاعتهم.",
    ],
    rows=[
        (EN("Fourth Drawer"), EN("Instruments Trays") + ": Venous Cut-Down، Central Line Insertion، Arterial Line، Tracheostomy."),
        (EN("Fifth Drawer"), EN("Catheters") + " و " + EN("Tubes") + ": Suction Cath، Urinary Cath (Foley – silicon)، NGT، Chest Tubes."),
    ],
    rfl=["الرابع: صواني الأدوات الجراحية.",
         "الخامس: القساطر والأنابيب.",
         "الاثنين بمقاسات مختلفة."],
    prec=["اتأكد من تعقيم الصواني.",
          "اتأكد من مقاسات القساطر.",
          "اتأكد من الـ Chest Tubes."],
    nurse=[("كل شيفت", ["الصواني.",
                    "القساطر.",
                    "المقاسات."]),
           ("بلّغ", ["أي نقص أو تلوث."])],
    tips=["الدرج الرابع فيه Instruments Trays للطوارئ (Venous Cut-Down، Central Line، Arterial Line، Tracheostomy)، والخامس فيه Catheters و Tubes الـ ICU (Suction، Foley/silicon، NGT، Chest Tubes)."],
))
