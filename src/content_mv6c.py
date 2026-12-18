# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="Volume cycled", ico="drop",
    title="الـ Volume Cycled",
    key="mv6_vol",
    dc_head="Volume Cycled",
    paras=[
        "الصفحة بتفصّل الـ " + EN("positive pressure ventilation") + " لـ " + EN("3") + " أنواع: " + EN("Volume cycled") + " و " + EN("Pressure cycled") + " و " + EN("Time cycled") + ".",
        "في الـ " + EN("volume cycled") + " الجهاز بينقل من الشهيق للزفير بعد ما يوصّل " + EN("volume") + " محدد مسبقاً.",
        "وميزته إن الـ " + EN("minute volume") + " مضمون، لأن كل نفس بياخد الحجم اللي اتحدد له.",
        "وعيبه إن أي تغير في خصائص الرئة الميكانيكية (" + EN("resistance") + " أو " + EN("compliance") + ") ممكن يؤدي لضغط عالي.",
        "وعملياً ده النوع اللي بيضمنلك كمية الهوا حتى لو الرئة اتغيرت.",
    ],
    rows=[
        ("الفكرة", "بينقل من الشهيق للزفير بعد توصيل " + EN("preset volume") + "."),
        ("الميزة", EN("predefined minute volume") + " مضمون."),
        ("العيب", "تغير في " + EN("resistance") + " أو " + EN("compliance") + " ممكن يؤدي لضغط عالي."),
    ],
    rfl=["الـ volume cycled بيضمن الـ minute volume.",
         "عيبه إن تغير خصائص الرئة ممكن يرفع الضغط.",
         "بيقطع الشهيق بعد حجم محدد، مش بعد ضغط."],
    prec=["راجع الـ tidal volume المضبوط.",
          "راقب ضغط الشهيق (peak pressure).",
          "بلّغ لو الضغط على."],
    nurse=[("قبل التسجيل", ["الـ tidal volume.",
                          "الـ peak pressure.",
                          "الـ SpO2."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي ارتفاع في الضغط."])],
    tips=["Volume cycled = حجم مضمون، وعيبه الضغط العالي لو خصائص الرئة اتغيرت."],
))

CARDS.append(dict(
    tile="Pressure cycled", ico="vial",
    title="الـ Pressure Cycled",
    key="mv6_pres",
    dc_head="Pressure Cycled",
    paras=[
        "في الـ " + EN("pressure cycled") + " الشهيق بيتوقف بعد ما الجهاز يوصل لضغط محدد مسبقاً.",
        "وميزته إن خطر الـ " + EN("barotrauma") + " بيقل، لأن الضغط محدود.",
        "وعيبه إنه لو الـ " + EN("compliance") + " قل أو الـ " + EN("resistance") + " زاد، الـ " + EN("tidal volume") + " والـ " + EN("minute ventilation") + " بيقلوا.",
        "وعملياً ده النوع اللي بيحمي من الضغط بس على حساب الحجم.",
    ],
    rows=[
        ("الفكرة", "الشهيق بيتوقف بعد وصول ضغط محدد مسبقاً."),
        ("الميزة", "خطر " + EN("barotrauma") + " أقل."),
        ("العيب", "لو " + EN("compliance") + " قل أو " + EN("resistance") + " زاد، الـ " + EN("tidal volume") + " والـ " + EN("minute ventilation") + " بيقلوا."),
    ],
    rfl=["بيقطع الشهيق بعد ضغط محدد.",
         "بيقلل خطر الـ barotrauma.",
         "عيبه إن الحجم والتهوية بيقلوا لو الرئة اتغيرت."],
    prec=["راقب الـ tidal volume كل شوية.",
          "راقب الـ minute ventilation.",
          "بلّغ لو الحجم قل."],
    nurse=[("قبل التسجيل", ["الـ tidal volume.",
                          "الـ minute ventilation.",
                          "الـ SpO2."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي نقص في الحجم أو التهوية."])],
    tips=["Pressure cycled = ضغط محدود و barotrauma أقل، بس الحجم ممكن يقل."],
))

CARDS.append(dict(
    tile="Time cycled", ico="steps",
    title="الـ Time Cycled",
    key="mv6_time",
    dc_head="Time Cycled",
    paras=[
        "في الـ " + EN("time cycled") + " الشهيق بيتوقف لما وقت الشهيق المحدد مسبقاً يعدّي.",
        "والكتاب بيقول إن النوع ده مش مستخدم في الـ " + EN("adult ICU") + " لكن مستخدم في الـ " + EN("pediatric ICU") + ".",
        "والجدول في الكتاب سايب خانة الميزة للنوع ده فاضية، فمفيش ميزة مكتوبة له.",
        "وعملياً مكانه في الـ pediatric ICU، مش في عناية الكبار.",
    ],
    rows=[
        ("الفكرة", "الشهيق بيتوقف بعد وقت شهيق محدد مسبقاً."),
        ("الميزة", "الكتاب سايب الخانة فاضية."),
        ("الاستخدام", "مش مستخدم في " + EN("adult ICU") + " لكن مستخدم في " + EN("pediatric ICU") + "."),
    ],
    rfl=["بيقطع الشهيق بعد وقت محدد.",
         "مش مستخدم في adult ICU.",
         "مستخدم في pediatric ICU."],
    prec=["اعرف نوع الـ cycling قبل ما تتعامل.",
          "في الأطفال راجع إعدادات الوقت.",
          "سجّل نوع الجهاز."],
    flag=[
        "الكتاب بيقول إن الـ time cycled مش مستخدم في الـ adult ICU، والواقع الحالي إن أجهزة الـ ICU الحديثة بتقفل الشهيق بعد وقت شهيق محدد، واللي بيتغير هو طريقة توصيل النفس: volume targeted أو pressure targeted.",
        "فالتقسيم التلاتي القديم (volume / pressure / time) بيوصف إزاي الجهاز بيقرر يقفل الشهيق، مش أنواع أجهزة منفصلة.",
    ],
    flag_src="المصدر: Invasive Mechanical Ventilation (PMC6284234) — trigger / target / cycle.",

    nurse=[("قبل التسجيل", ["نوع الـ cycling.",
                          "وقت الشهيق.",
                          "الـ SpO2."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي تغير في الإعدادات."])],
    tips=["Time cycled = وقته محدد، ومكانه pediatric ICU مش adult ICU."],
))
