# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="list",
    title="Simple Descriptive Pain Scale",
    tile_label="الوصفي البسيط",
    key="lab102_desc",
    dc_head="1 – Verbal Pain Scales (A)",
    paras=[
        "كلنا عارفين عن الـ " + EN("pain scales") + "، وأول نوع هو الـ " + EN("Verbal Pain Scales."),
        "وأول واحد فيه هو الـ " + EN("Simple Descriptive Pain Scale") + ": مقياس بسيط بيعتمد على وصف المريض للألم بكلمة، من غير أرقام.",
        "وفيه " + EN("6") + " مستويات: " + EN("No Pain") + "، و" + EN("Mild Pain") + "، و" + EN("Moderate Pain") + "، و" + EN("Severe Pain") + "، و" + EN("Very Severe Pain") + "، و" + EN("Worst Possible Pain."),
    ],
    rows=[
        (EN("No Pain"), "مفيش ألم."),
        (EN("Mild Pain"), "ألم بسيط."),
        (EN("Moderate Pain"), "ألم متوسط."),
        (EN("Severe Pain"), "ألم شديد."),
        (EN("Very Severe Pain"), "ألم شديد جداً."),
        (EN("Worst Possible Pain"), "أسوأ ألم ممكن."),
    ],
    figs=[("/workspace/site/src/img/ps293_desc.jpg", "ص 293 — Simple Descriptive Pain Scale")],
    rfl=["مقياس وصفي بكلمات من غير أرقام.",
         "6 مستويات من No Pain لـ Worst Possible Pain.",
         "بيستخدم مع المريض الواعي."],
    prec=["اتأكد إن المريض فاهم الكلمات.",
          "اتأكد من تسجيل الوصف.",
          "اتأكد من تكرار التقييم."],
    nurse=[("وقت التقييم", ["وصف المريض.",
                       "المستوى.",
                       "التسجيل."]),
           ("بلّغ", ["أي ألم شديد أو أسوأ من قبل."])],
    tips=["Simple Descriptive Pain Scale: 6 مستويات — No Pain، Mild، Moderate، Severe، Very Severe، Worst Possible Pain."],
))

CARDS.append(dict(
    tile="2", ico="chart",
    title="Numerical Pain Scale",
    tile_label="المقياس الرقمي",
    key="lab102_num",
    dc_head="Numerical Pain Scale (0–10)",
    paras=[
        "النوع التاني هو الـ " + EN("Numerical Pain Scale") + ": المريض بيحدد رقم من " + EN("0") + " لـ " + EN("10."),
        "الصفر معناه " + EN("No pain") + "، والـ " + EN("10") + " معناه " + EN("Worst possible pain") + "، والـ " + EN("5") + " تقريباً " + EN("Moderate pain."),
    ],
    rows=[
        (EN("0"), EN("No pain.")),
        (EN("5"), EN("Moderate pain.")),
        (EN("10"), EN("Worst possible pain.")),
    ],
    figs=[("/workspace/site/src/img/ps293_num.jpg", "ص 293 — 0-10 Numeric Pain Intensity Scale")],
    rfl=["من 0 لـ 10.",
         "0 مفيش ألم و10 أسوأ ألم.",
         "5 متوسط."],
    prec=["اتأكد إن المريض فهم السلم.",
          "اتأكد من الرقم اللي قاله.",
          "اتأكد من التسجيل."],
    nurse=[("وقت التقييم", ["الرقم.",
                       "فهم السلم.",
                       "التسجيل."]),
           ("بلّغ", ["أي رقم عالي أو زيادة عن السابق."])],
    tips=["Numerical Pain Scale: من 0 لـ 10 — 0 مفيش ألم، 5 متوسط، 10 أسوأ ألم ممكن."],
))

CARDS.append(dict(
    tile="3", ico="check",
    title="مين بنستخدم معاه المقاييس دي",
    tile_label="مين يستخدمها",
    key="lab102_who",
    dc_head="Who",
    paras=[
        "المقاييس الكلامية دي (الوصفي والرقمي) بنستخدمها مع المريض الواعي (" + EN("Conscious Patient") + ").",
        "لأنها كلها بتعتمد على كلام المريض ووصفه للألم.",
    ],
    rows=[
        ("الفئة", EN("Conscious Patient.")),
        ("ليه", "لأنها بتعتمد على كلام المريض."),
    ],
    rfl=["للمريض الواعي.",
         "لأنها كلامية.",
         "المريض غير الواعي له مقاييس تانية."],
    prec=["اتأكد إن المريض واعي.",
          "اتأكد إنه فاهم السؤال.",
          "اتأكد من تسجيل التقييم."],
    nurse=[("قبل التقييم", ["وعي المريض.",
                        "فهمه للسؤال.",
                        "التسجيل."]),
           ("بلّغ", ["لو المريض مش قادر يقيّم ألمه."])],
    tips=["المقاييس الكلامية (الوصفي والرقمي) بنستخدمها مع المريض الواعي (Conscious Patient)، لأنها بتعتمد على كلامه."],
))
