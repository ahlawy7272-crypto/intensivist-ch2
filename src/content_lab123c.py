# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="bed",
    title="فكرة الـ Postural Drainage",
    tile_label="Postural Drainage",
    key="lab123_def",
    dc_head="Postural Drainage (3)",
    paras=[
        "هو عبارة عن إني بستخدم " + EN("different positions") + " بخلي المريض فيها.",
        "والغرض الأساسي منها هو إني أعمل " + EN("facilitate the drainage of secretions from the bronchial airways") + " عن طريق الـ " + EN("Gravity."),
    ],
    rows=[
        ("هو إيه؟", "استخدام " + EN("different positions") + " للمريض."),
        ("الغرض", EN("facilitate the drainage of secretions from the bronchial airways.")),
        ("الطريقة", EN("Gravity.")),
    ],
    figs=[("/workspace/site/src/img/pd314.jpg", "ص 314 — أوضاع الـ Postural Drainage للفصوص")],
    rfl=["أوضاع مختلفة للمريض.",
         "الهدف تصريف الإفرازات.",
         "عن طريق الجاذبية."],
    prec=["اتأكد من الوضع.",
          "اتأكد من تحمل المريض.",
          "اتأكد من الـ Auscultation."],
    nurse=[("في الجلسة", ["الوضع.",
                     "تحمل المريض.",
                     "Auscultation."]),
           ("بلّغ", ["أي عدم تحمل."])],
    tips=["Postural Drainage هو استخدام different positions بخلي المريض فيها، والغرض facilitate the drainage of secretions from the bronchial airways عن طريق الـ Gravity."],
))

CARDS.append(dict(
    tile="2", ico="users",
    title="مين محتاجها؟",
    tile_label="مين محتاجها",
    key="lab123_who",
    dc_head="مين محتاجها",
    paras=[
        "مش كل المرضى بيحتاجوا " + EN("postural drainage."),
        "ولازم قبل ما تعمله تعطي " + EN("bronchodilator") + " أو جلسات " + EN("nebulizer."),
    ],
    rows=[
        ("كل المرضى؟", "لأ — مش كلهم محتاجينها."),
        ("قبل الجلسة", EN("bronchodilator") + " أو جلسات " + EN("nebulizer.")),
    ],
    rfl=["مش لكل المرضى.",
         "قبلها bronchodilator.",
         "أو جلسات nebulizer."],
    prec=["اتأكد من الدوا.",
          "اتأكد من الجلسة.",
          "اتأكد من الـ Auscultation."],
    nurse=[("قبل الجلسة", ["الدوا.",
                      "nebulizer.",
                      "Auscultation."]),
           ("بلّغ", ["أي تدهور تنفسي."])],
    tips=["مش كل المرضى بيحتاجوا postural drainage، ولازم قبلها bronchodilator أو جلسات nebulizer."],
))

CARDS.append(dict(
    tile="3", ico="bed",
    title="الوضع الأشهر: Trendelenburg",
    tile_label="الوضع",
    key="lab123_pos",
    dc_head="أكتر وضع",
    paras=[
        "أكتر وضع بستخدمه هو الـ " + EN("Trendelenburg position") + "، بحيث يكون مستوى القدم أعلى من مستوى الرأس.",
        "وبالتالي يسهل الـ " + EN("mobilization of secretions") + " عن طريق الـ " + EN("gravity."),
    ],
    rows=[
        ("أكتر وضع", EN("Trendelenburg position.")),
        ("ليه؟", "القدم أعلى من الرأس."),
        ("النتيجة", "تسهيل الـ " + EN("mobilization of secretions") + " بالـ " + EN("gravity.")),
    ],
    rfl=["أكتر وضع Trendelenburg.",
         "القدم أعلى من الرأس.",
         "عشان الجاذبية."],
    prec=["اتأكد من درجة الميل.",
          "اتأكد من تحمل المريض.",
          "اتأكد من الـ Suction."],
    nurse=[("في الجلسة", ["درجة الميل.",
                     "تحمل المريض.",
                     "Suction."]),
           ("بلّغ", ["أي ضيق نفس."])],
    tips=["أكتر وضع مستخدم في الـ postural drainage هو الـ Trendelenburg position (القدم أعلى من الرأس) عشان يسهل mobilization of secretions بالـ gravity."],
))

CARDS.append(dict(
    tile="4", ico="clock",
    title="المدة والـ Auscultation",
    tile_label="المدة",
    key="lab123_time",
    dc_head="المدة والـ Auscultation",
    paras=[
        "المريض لازم يفضل في الوضع المطلوب لمدة " + EN("10 to 15 minutes."),
        "وقبل وبعد الجلسة بتعمل " + EN("auscultate") + " للـ " + EN("client's lungs") + "، وتقارن النتايج بالـ " + EN("baseline data."),
    ],
    rows=[
        ("المدة", EN("10 to 15 minutes") + " في الوضع المطلوب."),
        ("قبل وبعد", EN("auscultate") + " الـ " + EN("client's lungs.")),
        ("المقارنة", "مع الـ " + EN("baseline data.")),
    ],
    rfl=["من 10 لـ 15 دقيقة.",
         "Auscultation قبل وبعد.",
         "قارن بالـ baseline."],
    prec=["اتأكد من الوقت.",
          "اتأكد من الـ Auscultation.",
          "اتأكد من التحمل."],
    nurse=[("في الجلسة", ["الوقت.",
                     "Auscultation.",
                     "التحمل."]),
           ("بلّغ", ["أي تدهور."])],
    tips=["سيب المريض في الوضع المطلوب من 10 لـ 15 دقيقة، واعمل auscultate للـ client's lungs وقارن بالـ baseline data."],
))
