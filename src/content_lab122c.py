# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="hand",
    title="فكرة الـ Vibration",
    tile_label="Vibration",
    key="lab122_def",
    dc_head="Vibration (2)",
    paras=[
        EN("Vibration") + " عبارة عن " + EN("gentle, shaking pressure") + " بتعملها بإيدك " + EN("directed inward against the chest."),
        "بغرض إني أعمل " + EN("mobilization of secretions") + " من المكان اللي متواجدة فيه إلى الـ " + EN("larger airways") + "، بحيث يسهل عليه الـ " + EN("expectoration") + " زي الـ " + EN("percussion") + "، وإيدك بتكون " + EN("flat."),
    ],
    rows=[
        ("هي إيه؟", EN("gentle, shaking pressure") + " بإيدك."),
        ("الاتجاه", EN("directed inward against the chest.")),
        ("الهدف", EN("mobilization of secretions") + " للـ " + EN("larger airways.")),
        ("النتيجة", "تسهيل الـ " + EN("expectoration.")),
        ("شكل الإيد", EN("flat.")),
    ],
    figs=[("/workspace/site/src/img/vb313.jpg", "ص 313 — شكل الإيد في الـ Vibration")],
    rfl=["ضغط رجّاج خفيف.",
         "باتجاه الصدر.",
         "والإيد flat."],
    prec=["اتأكد من شكل الإيد.",
          "اتأكد من المكان.",
          "اتأكد من الألم."],
    nurse=[("في الجلسة", ["شكل الإيد.",
                     "المكان.",
                     "الألم."]),
           ("بلّغ", ["أي ألم."])],
    tips=["Vibration عبارة عن gentle, shaking pressure بإيدك directed inward against the chest، لعمل mobilization of secretions للـ larger airways وتسهيل الـ expectoration، وإيدك بتكون flat زي الـ percussion."],
))

CARDS.append(dict(
    tile="2", ico="clock",
    title="وقت الـ Vibration",
    tile_label="التوقيت",
    key="lab122_time",
    dc_head="إمتى؟",
    paras=[
        "والـ " + EN("perform") + " بتاعها بيكون في نهاية الـ " + EN("expiration."),
    ],
    rows=[
        ("إمتى؟", "في نهاية الـ " + EN("expiration.")),
        ("ليه؟", "عشان الإفرازات تتحرك مع خروج الهوا."),
    ],
    rfl=["في آخر الزفير.",
         "مع خروج الهوا.",
         "مش في الشهيق."],
    prec=["اتأكد من مرحلة التنفس.",
          "اتأكد من التوقيت.",
          "اتأكد من الراحة."],
    nurse=[("في الجلسة", ["مرحلة التنفس.",
                     "التوقيت.",
                     "الراحة."]),
           ("بلّغ", ["أي ضيق نفس."])],
    tips=["perform بتاع الـ Vibration بيكون في نهاية الـ expiration."],
))
