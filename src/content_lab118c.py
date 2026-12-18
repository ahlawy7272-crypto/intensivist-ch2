# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="bed",
    title="وضعية سيمز (4) Sims'",
    tile_label="Sims'",
    key="lab118_def",
    dc_head="(4) Sims' Position",
    paras=[
        EN("Sims' Position") + " هي الـ " + EN("Semi Prone Position") + ": " + EN("upper arm flexed at shoulder and elbow and lower arm behind patient with front leg is flexed and the other is extended."),
        "يعني المريض نايم على جنبه وأحد الذراعين أمامه والآخر خلفه، مع ثني الركبتين أمامه.",
    ],
    rows=[
        ("الاسم التاني", EN("Semi Prone Position.")),
        ("الذراع", "واحد مثني عند الكتف والكوع، والتاني خلف المريض."),
        ("الرجل", "رجل مثنية والتانية ممددة."),
    ],
    figs=[("/workspace/site/src/img/sm309.jpg", "ص 309 — وضعية الـ Sims'")],
    rfl=["نص-بطن (Semi Prone).",
         "ذراع قدام وذراع خلف.",
         "رجل مثنية ورجل ممددة."],
    prec=["اتأكد من وضع الذراعين.",
          "اتأكد من وضع الرجلين.",
          "اتأكد من الراحة."],
    nurse=[("كل وردية", ["الذراعين.",
                     "الرجلين.",
                     "الراحة."]),
           ("بلّغ", ["أي عدم راحة."])],
    tips=["Sims' هي Semi Prone Position: المريض على جنبه، ذراع مثني عند الكتف والكوع والتاني خلفه، ورجل مثنية والتانية ممددة."],
))

CARDS.append(dict(
    tile="2", ico="drop",
    title="الحقنة الشرجية (Enema)",
    tile_label="Enema",
    key="lab118_enema",
    dc_head="Standard Position for Enema",
    paras=[
        EN("Sims'") + " هي الـ " + EN("Standard Position for Enema."),
        "بيتخلى المريض بتاعك على الـ " + EN("Left Side") + " والـ " + EN("Right Kness") + " تكون " + EN("Bended") + "، بحيث إنك تكون محافظ على الـ " + EN("Anatomy") + " بتاع الـ " + EN("Rectum."),
    ],
    rows=[
        ("الاستخدام", EN("Standard Position for Enema.")),
        ("الوضع", "على الـ " + EN("Left Side.")),
        ("الركبة", EN("Right Kness") + " تكون " + EN("Bended.")),
        ("الهدف", "المحافظة على الـ " + EN("Anatomy") + " بتاع الـ " + EN("Rectum.")),
    ],
    rfl=["الوضع القياسي للحقنة الشرجية.",
         "على الجانب الشمال.",
         "الركبة اليمين مثنية."],
    prec=["اتأكد من الوضع على الشمال.",
          "اتأكد من ثني الركبة.",
          "اتأكد من الخصوصية."],
    nurse=[("وقت الحقنة", ["الوضع على الشمال.",
                       "ثني الركبة.",
                       "الخصوصية."]),
           ("بلّغ", ["أي ألم أو دم."])],
    tips=["Sims' هي الوضع القياسي للـ Enema: المريض على الـ Left Side والـ Right Kness تكون Bended، حفاظًا على الـ Anatomy بتاع الـ Rectum."],
))

CARDS.append(dict(
    tile="3", ico="clip",
    title="فحص المستقيم",
    tile_label="فحص المستقيم",
    key="lab118_rectal",
    dc_head="Rectal Examination",
    paras=[
        "وهي كمان الـ " + EN("Standard Position for Rectal Examination."),
    ],
    rows=[
        ("الاستخدام", EN("Standard Position for Rectal Examination.")),
    ],
    rfl=["الوضع القياسي لفحص المستقيم.",
         "نفس وضع الـ Enema.",
         "على الجانب الشمال."],
    prec=["اتأكد من الوضع.",
          "اتأكد من الخصوصية.",
          "اتأكد من الشرح للمريض."],
    nurse=[("وقت الفحص", ["الوضع.",
                      "الخصوصية.",
                      "الشرح."]),
           ("بلّغ", ["أي ألم أو دم."])],
    tips=["Sims' هي الوضع القياسي لفحص المستقيم (Rectal Examination) كمان."],
))

CARDS.append(dict(
    tile="4", ico="chart",
    title="مميزاتها",
    tile_label="المميزات",
    key="lab118_pros",
    dc_head="Advantages",
    paras=[
        "من مميزاتها إنها بتقلل الـ " + EN("pressure") + " على الـ " + EN("Sacrum and Grater Trochanter of Hip") + " (يعني " + EN("Greater") + ").",
        "وكمان " + EN("Promote Drainage from Mouth."),
    ],
    rows=[
        ("بتقلل الضغط على", EN("Sacrum and Grater Trochanter of Hip.")),
        ("كمان", EN("Promote Drainage from Mouth.")),
    ],
    rfl=["بتقلل الضغط على العجز.",
         "وعلى الـ greater trochanter.",
         "وبتحسن تصريف الفم."],
    prec=["اتأكد من مناطق الضغط.",
          "اتأكد من تصريف الفم.",
          "اتأكد من تغيير الوضع."],
    nurse=[("كل وردية", ["مناطق الضغط.",
                     "تصريف الفم.",
                     "تغيير الوضع."]),
           ("بلّغ", ["أي احمرار."])],
    tips=["مميزات Sims': بتقلل الضغط على الـ Sacrum والـ Grater (Greater) Trochanter of Hip، وبتعمل Promote Drainage from Mouth."],
))
