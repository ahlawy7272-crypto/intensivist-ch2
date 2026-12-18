# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="list",
    title="الاسم والمصطلح",
    tile_label="المصطلح",
    key="lab109_name",
    dc_head="Pressure Injury",
    paras=[
        "مبدئيًا كنا بنسميها " + EN("Decubitus Ulcer") + "، وأحيانًا " + EN("Bed Sore") + " أو " + EN("pressure Ulcer."),
        "بس الـ " + EN("National Pressure Ulcer Advisory Panel (NPUAP)") + " خلّت المصطلح اللي بقى مستخدم دلوقتي هو " + EN("Pressure Injury."),
    ],
    rows=[
        ("أسماء قديمة", EN("Decubitus Ulcer") + "، " + EN("Bed Sore") + "، " + EN("pressure Ulcer.")),
        ("المصطلح الحالي", EN("Pressure Injury") + " حسب " + EN("NPUAP.")),
    ],
    rfl=["الأسماء القديمة: Decubitus Ulcer و Bed Sore.",
         "NPUAP غيّرت المصطلح.",
         "المصطلح الحالي: Pressure Injury."],
    prec=["اتأكد من استخدام المصطلح الحالي.",
          "اتأكد من توثيق الدرجة.",
          "اتأكد من متابعة المكان."],
    nurse=[("كل وردية", ["فحص الجلد.",
                     "المصطلح في التوثيق.",
                     "المتابعة."]),
           ("بلّغ", ["أي قرحة جديدة."])],
    tips=["المصطلح القديم Decubitus Ulcer / Bed Sore / pressure Ulcer، والمصطلح الحالي Pressure Injury حسب الـ NPUAP."],
))

CARDS.append(dict(
    tile="2", ico="chart",
    title="تعريفها وميكانيزمها",
    tile_label="التعريف",
    key="lab109_def",
    dc_head="Breakdown in Skin Integrity",
    paras=[
        "هي عبارة عن " + EN("Breakdown") + " في الـ " + EN("Skin Integrity") + " نتيجة الـ " + EN("Unrelieved Pressure."),
        "والـ " + EN("pressure") + " دا بيبقى له صور كتير منها الـ " + EN("Bony Part of the Body") + " اللي بيضغط على الـ " + EN("Skin") + " أو أجهزة طبية معينة زي الـ " + EN("Splints") + " وغيرها برضه بتضغط على الجلد.",
        "والـ " + EN("Pressure") + " دا بيقلل الـ " + EN("Blood Supply") + " اللي رايح للـ " + EN("Epidermis and Dermis") + " وبالتالي بيحصل " + EN("Skin Injury."),
    ],
    rows=[
        ("التعريف", EN("Breakdown") + " في الـ " + EN("Skin Integrity") + " بسبب " + EN("Unrelieved Pressure.")),
        ("مصادر الضغط", EN("Bony Part of the Body") + "، أو أجهزة طبية زي " + EN("Splints.")),
        ("النتيجة", "قلة الـ " + EN("Blood Supply") + " للـ " + EN("Epidermis and Dermis") + " → " + EN("Skin Injury.")),
    ],
    rfl=["Breakdown في الـ Skin Integrity.",
         "بسبب ضغط غير مُزاح.",
         "بيقلل الدم للجلد فبيحصل إصابة."],
    prec=["اتأكد من مناطق الضغط.",
          "اتأكد من الأجهزة الضاغطة.",
          "اتأكد من حالة الجلد."],
    nurse=[("كل وردية", ["مناطق الضغط.",
                     "الأجهزة.",
                     "حالة الجلد."]),
           ("بلّغ", ["أي احمرار مستمر."])],
    tips=["Pressure Injury هي Breakdown في الـ Skin Integrity بسبب Unrelieved Pressure، من عظم بارز أو جهاز زي Splint، وده بيقلل الدم للـ Epidermis والـ Dermis فيحصل إصابة."],
))

CARDS.append(dict(
    tile="3", ico="vial",
    title="سوء التغذية والجفاف",
    tile_label="التغذية",
    key="lab109_nutrition",
    dc_head="Poor nutrition and Hydration",
    paras=[
        "من عوامل الخطر: سوء التغذية والجفاف (" + EN("Poor nutrition and Hydration") + ").",
        "لأن دا بيقلل الـ " + EN("Skin Integrity."),
    ],
    rows=[
        ("عامل الخطر", EN("Poor nutrition and Hydration.")),
        ("ليه", "بيقلل الـ " + EN("Skin Integrity.")),
    ],
    rfl=["سوء التغذية والجفاف.",
         "بيقللوا قوة الجلد.",
         "لازم دعم تغذية وسوائل."],
    prec=["اتأكد من التغذية.",
          "اتأكد من السوائل.",
          "اتأكد من وزن المريض."],
    nurse=[("كل وردية", ["الأكل والسوائل.",
                     "حالة الجلد.",
                     "التوثيق."]),
           ("بلّغ", ["أي سوء تغذية."])],
    tips=["سوء التغذية والجفاف (Poor nutrition and Hydration) بيقللوا الـ Skin Integrity، فبيزودوا خطر الـ Pressure Injury."],
))

CARDS.append(dict(
    tile="4", ico="bed",
    title="عدم الحركة (Immobility)",
    tile_label="Immobility",
    key="lab109_immobility",
    dc_head="Immobility",
    paras=[
        "عدم الحركة (" + EN("Immobility") + ") عامل خطر لأنه بيزود الـ " + EN("Pressure") + " على الـ " + EN("Dominant Areas."),
    ],
    rows=[
        ("عامل الخطر", EN("Immobility.")),
        ("ليه", "بيزود الـ " + EN("Pressure") + " على الـ " + EN("Dominant Areas.")),
    ],
    rfl=["عدم الحركة.",
         "بيزود الضغط على المناطق البارزة.",
         "لازم تغيير الوضع."],
    prec=["اتأكد من تغيير الوضع.",
          "اتأكد من مناطق الضغط.",
          "اتأكد من التوثيق."],
    nurse=[("كل وردية", ["تغيير الوضع.",
                     "مناطق الضغط.",
                     "التوثيق."]),
           ("بلّغ", ["أي احمرار."])],
    tips=["Immobility بيزود الـ Pressure على الـ Dominant Areas، فبيزود خطر الإصابة."],
))

CARDS.append(dict(
    tile="5", ico="eye",
    title="نقص الإحساس والتحكم في الإخراج",
    tile_label="الإحساس والإخراج",
    key="lab109_sensory",
    dc_head="Sensory & Incontinence",
    paras=[
        "نقص الإحساس (" + EN("Lack of sensory perception") + "): المريض مش هيحس بالألم وبالتالي مش هيتحرك، زي مرضى الأعصاب والسكر.",
        "وسلس البول أو البراز (" + EN("Incontinence of urine or stool") + "): لأن دا بيخلي الجلد مبلول (" + EN("Moist") + ") وبيقلل الـ " + EN("Skin Integrity."),
    ],
    rows=[
        (EN("Lack of sensory perception"), "مش هيحس بالألم فمش هيتحرك، زي مرضى الأعصاب والسكر."),
        (EN("Incontinence of urine or stool"), "بيخلي الجلد مبلول (Moist) وبيقلل الـ Skin Integrity."),
    ],
    rfl=["نقص الإحساس: مش هيحس بالألم.",
         "سلس البول/البراز: الجلد مبلول.",
         "الاثنين بيقللوا سلامة الجلد."],
    prec=["اتأكد من الإحساس.",
          "اتأكد من نظافة الجلد وجفافه.",
          "اتأكد من تغيير الحفاض."],
    nurse=[("كل وردية", ["الإحساس.",
                     "جفاف الجلد.",
                     "تغيير الحفاض."]),
           ("بلّغ", ["أي تسلخ أو احمرار."])],
    tips=["Lack of sensory perception: المريض مش بيحس بالألم فمش بيتحرك (زي مرضى الأعصاب والسكر)، والـ Incontinence بيخلي الجلد مبلول وبيقلل الـ Skin Integrity."],
))

CARDS.append(dict(
    tile="6", ico="drop",
    title="أمراض تضعف تدفق الدم",
    tile_label="تدفق الدم",
    key="lab109_flow",
    dc_head="Medical conditions affecting blood flow",
    paras=[
        "الأمراض اللي بتأثر على تدفق الدم (" + EN("Medical conditions affecting blood flow") + ") زي السكر وأمراض الأوعية الدموية، لأنها بتزود الـ " + EN("Risk of Skin Damage."),
    ],
    rows=[
        ("عامل الخطر", EN("Medical conditions affecting blood flow.")),
        ("أمثلة", "السكر وأمراض الأوعية الدموية."),
        ("ليه", "بيزود الـ " + EN("Risk of Skin Damage.")),
    ],
    rfl=["السكر وأمراض الأوعية.",
         "بتقلل تدفق الدم.",
         "فبتزود خطر تلف الجلد."],
    prec=["اتأكد من تاريخ السكر.",
          "اتأكد من حالة الأوعية.",
          "اتأكد من فحص الجلد."],
    nurse=[("كل وردية", ["تدفق الدم.",
                     "حالة الجلد.",
                     "التوثيق."]),
           ("بلّغ", ["أي تغير في الجلد."])],
    tips=["الأمراض اللي بتأثر على تدفق الدم زي السكر وأمراض الأوعية بتزود الـ Risk of Skin Damage."],
))
