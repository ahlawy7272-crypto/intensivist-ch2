# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="الوضع الصح", ico="chart",
    title="Proper Tube Position",
    key="lab31_pos",
    dc_head="Proper Position",
    paras=[
        "الصفحة دي اسمها " + EN("Proper Tube Position") + "، يعني الوضع الصح لأنبوبة الـ ETT.",
        "ولما الـ " + EN("patient's head") + " تكون في " + EN("neutral position") + "، هتلاقي إن " + EN("Tip of ETT") + " لازم تكون 3 إلى 5 سم فوق الـ " + EN("carina") + ".",
        "أو في نص المسافة بين الـ " + EN("carina") + " والـ " + EN("vocal cord") + ".",
    ],
    rows=[
        ("المسافة", "3 إلى 5 سم فوق الـ carina."),
        ("بديل", "في نص المسافة بين الـ carina والـ vocal cord."),
        ("شرط", "راس المريض في neutral position."),
    ],
    rfl=["الطرف 3–5 سم فوق الـ carina.",
         "أو في نص المسافة بين الـ carina والـ vocal cord.",
         "القياس وراس المريض في neutral position."],
    prec=["اتأكد من وضع الراس.",
          "راجع الأشعة.",
          "سجّل مسافة الطرف."],
    nurse=[("قبل التسجيل", ["وضع الراس.",
                          "مسافة الطرف.",
                          "صورة الأشعة."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي طرف قريب أو تحت الـ carina."])],
    tips=["الطرف الصح: 3–5 سم فوق الـ carina أو نص المسافة بينها وبين الـ vocal cord، وراس المريض neutral."],
))

CARDS.append(dict(
    tile="معنى neutral position", ico="cog",
    title="Neutral position",
    key="lab31_neutral",
    dc_head="Neutral Position",
    paras=[
        "وكلمة " + EN("neutral position") + " معناها إن الـ " + EN("inferior border of mandible") + " موجودة بالظبط فوق الـ " + EN("lower cervical spine (C5-C6)") + ".",
    ],
    rows=[
        ("المعنى", "الحد السفلي للفك (inferior border of mandible) فوق الـ lower cervical spine."),
        ("الفقرات", "C5-C6."),
    ],
    rfl=["الوضعية neutral معناها الحد السفلي للفك فوق C5-C6.",
         "دي الوضعية اللي بنقيس عليها.",
         "أي تغيير فيها بيغير مكان الطرف."],
    prec=["اتأكد من الوضعية قبل القياس.",
          "ثبّت الراس.",
          "سجّل الوضعية."],
    nurse=[("قبل التسجيل", ["وضعية الراس.",
                          "مكان الفك.",
                          "ثبات الوضع."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي تغير في وضع الراس."])],
    tips=["neutral position: الحد السفلي للفك فوق الفقرات C5-C6."],
))

CARDS.append(dict(
    tile="الحركة والانزياح", ico="chart",
    title="2 cm displacement",
    key="lab31_move",
    dc_head="Displacement",
    paras=[
        "ولو المريض اتحرك، بمعنى إنه حصل " + EN("flexion or extension") + " بالنسبة للـ " + EN("head and neck") + "، دا هيعملك " + EN("2 cm displacement") + " في طرف الأنبوبة.",
    ],
    rows=[
        ("الحركة", "flexion أو extension للراس والرقبة."),
        ("النتيجة", "2 سم انزياح في طرف الأنبوبة."),
    ],
    rfl=["حركة flexion أو extension بتزحزح الطرف 2 سم.",
         "الانزياح ممكن يطلع الأنبوبة أو يدخلها أكتر.",
         "لازم تراجع الوضع بعد أي حركة."],
    prec=["ثبّت الأنبوبة كويس.",
          "راجع الوضع بعد حركة الراس.",
          "خد بالك وقت تغيير وضع المريض."],
    nurse=[("قبل التسجيل", ["حركة الراس.",
                          "ثبات الأنبوبة.",
                          "مراجعة الوضع."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي انزياح في الأنبوبة."])],
    tips=["flexion أو extension للراس والرقبة بيعملوا 2 سم انزياح في طرف الأنبوبة."],
))

CARDS.append(dict(
    tile="الـ Carina على الأشعة", ico="drop",
    title="Carina on Chest X-ray",
    key="lab31_cxr",
    dc_head="Carina on CXR",
    paras=[
        "ولو الـ " + EN("Carina") + " مش باينة معاك في الـ " + EN("Chest X-ray") + "، فمكانها معروف عند الفقرات الصدرية " + EN("T4 – T5") + ".",
        "والصورة في الصفحة بتوضح الـ " + EN("proper position") + "، وفيها علامة على " + EN("Tip of ETT") + " وعلامة على الـ " + EN("Carina") + ".",
    ],
    rows=[
        ("لو مش باينة", "مكانها عند الفقرات الصدرية T4 – T5."),
        ("الصورة", "بتوضح الوضع الصح مع علامة على Tip of ETT وعلامة على Carina."),
    ],
    rfl=["لو الـ carina مش باينة فمكانها عند T4–T5.",
         "الصورة بتوضح الطرف والـ carina.",
         "المقارنة بينهم بتأكد الوضع."],
    prec=["استخدم الفقرات لو الـ carina مش واضحة.",
          "قارن الطرف بالـ carina.",
          "راجع الأشعة مع الفريق."],
    nurse=[("قبل التسجيل", ["وضوح الأشعة.",
                          "مكان الطرف.",
                          "مكان الـ carina."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي شك في الوضع."])],
    tips=["لو الـ carina مش باينة في الأشعة، مكانها عند T4–T5، والصورة بتوضح الطرف والـ carina."],
))
