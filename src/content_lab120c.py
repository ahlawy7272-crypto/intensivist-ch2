# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="lungs",
    title="Chest Physiotherapy (CPT)",
    tile_label="CPT",
    key="lab120_def",
    dc_head="Chest Physiotherapy (CPT)",
    paras=[
        EN("Chest Physiotherapy") + " هو عبارة عن مجموعة من الـ " + EN("therapies") + " أنا بستخدمها عشان أعمل " + EN("mobilization") + " للـ " + EN("large amount of secretions."),
        "وخصوصًا للمرضى اللي عندهم " + EN("pulmonary secretions") + " أو " + EN("ineffective cough."),
    ],
    rows=[
        ("هو إيه؟", "مجموعة من الـ " + EN("therapies.")),
        ("الهدف", EN("mobilization") + " للـ " + EN("large amount of secretions.")),
        ("لمين؟", "مرضى الـ " + EN("pulmonary secretions") + " أو الـ " + EN("ineffective cough.")),
    ],
    figs=[("/workspace/site/src/img/cpt311.jpg", "ص 311 — الـ Percussion والـ Postural Drainage")],
    rfl=["مجموعة therapies.",
         "الهدف تحريك الإفرازات.",
         "للكحة الضعيفة."],
    prec=["اتأكد من التشخيص.",
          "اتأكد من الإفرازات.",
          "اتأكد من الكحة."],
    nurse=[("قبل الجلسة", ["التشخيص.",
                      "الإفرازات.",
                      "الكحة."]),
           ("بلّغ", ["أي تدهور تنفسي."])],
    tips=["CPT هو مجموعة من الـ therapies بستخدمها لعمل mobilization للـ large amount of secretions، خصوصًا للمرضى اللي عندهم pulmonary secretions أو ineffective cough."],
))

CARDS.append(dict(
    tile="2", ico="steps",
    title="عناصره الثلاثة",
    tile_label="العناصر",
    key="lab120_three",
    dc_head="3 عناصر رئيسية",
    paras=[
        EN("CPT") + " بيتكون من " + EN("3") + " عناصر رئيسية، وهي الـ " + EN("Chest Percussion, Vibration and Postural Drainage."),
    ],
    rows=[
        (EN("1"), EN("Chest Percussion.")),
        (EN("2"), EN("Vibration.")),
        (EN("3"), EN("Postural Drainage.")),
    ],
    rfl=["Percussion.",
         "Vibration.",
         "Postural Drainage."],
    prec=["اتأكد من التلاتة.",
          "اتأكد من الترتيب.",
          "اتأكد من التوثيق."],
    nurse=[("في الجلسة", ["Percussion.",
                     "Vibration.",
                     "Postural Drainage."]),
           ("بلّغ", ["أي عدم تحمل."])],
    tips=["CPT بيتكون من 3 عناصر: Chest Percussion وVibration وPostural Drainage."],
))

CARDS.append(dict(
    tile="3", ico="drop",
    title="بعد الـ Therapies",
    tile_label="بعد الجلسة",
    key="lab120_after",
    dc_head="بعد الجلسة",
    paras=[
        "وبعد ما بتعمل الـ " + EN("Therapies") + " دي، المريض بيعمل " + EN("Productive Cough") + "، أو احنا هنعمل " + EN("Suction."),
        EN("Suction") + " بنعمله لو المريض " + EN("Comatosed") + " ومفيش عنده " + EN("Ability to Cough") + "، عشان نتخلص من الـ " + EN("Secretions") + " الموجودة في صدره.",
    ],
    rows=[
        ("لو المريض واعي", EN("Productive Cough.")),
        ("لو " + EN("Comatosed"), EN("Suction.")),
        ("السبب", "مفيش " + EN("Ability to Cough.")),
        ("الهدف", "التخلص من الـ " + EN("Secretions.")),
    ],
    rfl=["الواعي بيكح.",
         "الفاقد للوعي بنشفطه.",
         "عشان نتخلص من الإفرازات."],
    prec=["اتأكد من الوعي.",
          "اتأكد من الكحة.",
          "اتأكد من الـ Suction."],
    nurse=[("بعد الجلسة", ["الوعي.",
                     "الكحة.",
                     "Suction."]),
           ("بلّغ", ["أي احتباس إفرازات."])],
    tips=["بعد الـ therapies المريض بيعمل Productive Cough، أو بنعمل Suction لو المريض Comatosed ومفيش عنده Ability to Cough عشان نتخلص من الـ Secretions."],
))

CARDS.append(dict(
    tile="4", ico="alert",
    title="ممنوعات الـ CPT",
    tile_label="الممنوعات",
    key="lab120_contra",
    dc_head="Contraindications",
    paras=[
        EN("Contraindications") + " بتاعة الـ " + EN("CPT") + " ثمانية حالات:",
    ],
    rows=[
        (EN("Increased ICP"), EN("Recent spinal injury")),
        (EN("Unstable head or neck injury"), EN("Rib fracture")),
        (EN("Active hemorrhage"), EN("Flail chest")),
        (EN("Hemoptysis"), EN("Thoracic surgeries")),
    ],
    rfl=["ارتفاع ضغط المخ.",
         "إصابة العمود الفقري حديثة.",
         "كسور الضلوع والـ Flail chest.",
         "نزيف و Hemoptysis وجراحات الصدر."],
    prec=["اتأكد من الـ ICP.",
          "اتأكد من الضلوع.",
          "اتأكد من النزيف."],
    nurse=[("قبل الجلسة", ["ICP.",
                      "الضلوع.",
                      "النزيف."]),
           ("بلّغ", ["أي ممنوع من القائمة."])],
    tips=["ممنوعات CPT: Increased ICP، Recent spinal injury، Unstable head or neck injury، Rib fracture، Active hemorrhage، Flail chest، Hemoptysis، Thoracic surgeries."],
))
