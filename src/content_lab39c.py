# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="النقطة الأولى", ico="drop",
    title="Oxygen Therapy Checklist",
    key="lab39_humid",
    dc_head="Point 1: Humidifier",
    paras=[
        "الصفحة دي اسمها " + EN("Oxygen Therapy Checklist Procedure") + "، وفيها نقط مهمة لو هنوصل المريض على " + EN("Oxygen Source") + ".",
        "النقطة الأولى مهمة جداً: الـ " + EN("humidifier") + " يتملا بين الـ " + EN("minimum") + " والـ " + EN("maximum") + "، ويكون بماء مقطر.",
    ],
    rows=[
        ("التعبئة", "بين الـ minimum والـ maximum."),
        ("الماء", "ماء مقطر."),
    ],
    rfl=["تعبئة الـ humidifier بين minimum وmaximum.",
         "الماء لازم يكون مقطر.",
         "مينفعش ماء عادي."],
    prec=["اتأكد من مستوى الماء.",
          "استخدم ماء مقطر.",
          "غيّر الماء حسب السياسة."],
    nurse=[("قبل التسجيل", ["مستوى الماء.",
                          "نوع الماء.",
                          "حالة الـ humidifier."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي نقص في الماء."])],
    tips=["تعبئة الـ humidifier بين minimum وmaximum بماء مقطر."],
))

CARDS.append(dict(
    tile="كانيولا وأنبوبة", ico="chart",
    title="Nasal cannula & Simple mask",
    key="lab39_flow",
    dc_head="Devices",
    paras=[
        "والنقطة التانية: نوضح الـ " + EN("flow rate") + " بتاع كل " + EN("device") + " بنستخدمه.",
        "و" + EN("Nasal cannula") + " أحسن " + EN("FiO2") + " ليها من 24 لـ 50%، والـ flow من 1 لـ 6 لتر في الدقيقة.",
        "والـ " + EN("Simple face mask") + " أحسن FiO2 من 40 لـ 60%، والـ flow من 5 لـ 8 لتر في الدقيقة.",
    ],
    rows=[
        (EN("Nasal cannula"), "FiO2 24–50%، flow 1–6 L/m."),
        (EN("Simple face mask"), "FiO2 40–60%، flow 5–8 L/m."),
    ],
    rfl=["كانيولا الأنف 24–50% و1–6 لتر.",
         "الماسك البسيط simple face mask 40–60% و5–8 لتر.",
         "كل device ليه flow مختلف."],
    prec=["اضبط الـ flow على الـ device.",
          "اتأكد من الـ FiO2.",
          "سجّل الـ device والـ flow."],
    nurse=[("قبل التسجيل", ["نوع الـ device.",
                          "الـ flow.",
                          "الـ FiO2."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي جهاز مش مناسب."])],
    tips=["Nasal cannula: 24–50% و1–6 L/m، وSimple face mask: 40–60% و5–8 L/m."],
))

CARDS.append(dict(
    tile="Venturi mask", ico="chart",
    title="Venturi mask",
    key="lab39_venturi",
    dc_head="Venturi Mask",
    paras=[
        "والـ " + EN("Venturi mask") + " ليها ألوان، وكل لون ليه FiO2 وflow.",
        "الأزرق 24% بـ 2 لتر، والأبيض 28% بـ 4 لتر، والبرتقالي 31% بـ 6 لتر.",
        "والأصفر 35% بـ 8 لتر، والأحمر 40% بـ 10 لتر، والأخضر 60% بـ 15 لتر.",
    ],
    rows=[
        (EN("Blue"), "24% — 2 L/m."),
        (EN("White"), "28% — 4 L/m."),
        (EN("Orange"), "31% — 6 L/m."),
        (EN("Yellow"), "35% — 8 L/m."),
        (EN("Red"), "40% — 10 L/m."),
        (EN("Green"), "60% — 15 L/m."),
    ],
    rfl=["كل لون في الـ venturi ليه نسبة وأرقام.",
         "الأزرق أقل نسبة 24%.",
         "الأخضر أعلى نسبة 60%."],
    prec=["اتأكد من اللون.",
          "اضبط الـ flow على اللون.",
          "سجّل النسبة واللون."],
    nurse=[("قبل التسجيل", ["اللون.",
                          "الـ flow.",
                          "النسبة."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي اختلاف بين اللون والأرقام."])],
    tips=["Venturi: أزرق 24%/2، أبيض 28%/4، برتقالي 31%/6، أصفر 35%/8، أحمر 40%/10، أخضر 60%/15."],
))

CARDS.append(dict(
    tile="النقطة التالتة", ico="bad",
    title="100% oxygen & toxicity",
    key="lab39_tox",
    dc_head="Point 3: Toxicity",
    paras=[
        "والـ " + EN("Non-Rebreathing mask") + " أحسن FiO2 ليها من 90 لـ 100%، والـ flow من 10 لـ 15 لتر في الدقيقة.",
        "والنقطة التالتة: لو هوصل المريض على 100% أكسجين، يبقى المفروض إنه ما يتعداش 6 ساعات، لأن كدا ممكن يحصله " + EN("oxygen toxicity") + ".",
    ],
    rows=[
        (EN("Non-Rebreathing mask"), "FiO2 90–100%، flow 10–15 L/m."),
        ("100% أكسجين", "ما يتعداش 6 ساعات."),
        ("السبب", "oxygen toxicity."),
    ],
    rfl=["ماسك non-rebreathing 90–100% و10–15 لتر.",
         "100% أكسجين ما يتعداش 6 ساعات.",
         "الزيادة تعمل oxygen toxicity."],
    prec=["سجّل وقت بداية الأكسجين.",
          "راجع الحاجة لـ 100% باستمرار.",
          "اتبع الأوردر."],
    nurse=[("قبل التسجيل", ["نسبة الأكسجين.",
                          "وقت البداية.",
                          "علامات التسمم."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي تجاوز لـ 6 ساعات."])],
    tips=["Non-rebreathing mask: 90–100% و10–15 L/m، و100% أكسجين ما يتعداش 6 ساعات عشان oxygen toxicity."],
))
