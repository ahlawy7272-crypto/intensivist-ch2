# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
BR = "<br>"
def ANS(n, ans):
    return (f"حالة {n}", EN(ans))

CARDS = []

A1 = [
    (1, "Compensated respiratory acidosis without hypoxemia"),
    (2, "Compensated metabolic alkalosis without hypoxemia"),
    (3, "Compensated respiratory acidosis with mild hypoxemia"),
    (4, "Uncompensated respiratory alkalosis with moderate hypoxemia"),
    (5, "Uncompensated metabolic acidosis with mild hypoxemia"),
    (6, "Uncompensated respiratory alkalosis with severe hypoxemia"),
]
A2 = [
    (7, "Partially compensated respiratory alkalosis without hypoxemia"),
    (8, "Partially compensated respiratory acidosis with mild hypoxemia"),
    (9, "Partially compensated metabolic alkalosis with mild hypoxemia"),
    (10, "Partially compensated metabolic acidosis with moderate hypoxemia"),
    (11, "Mixed respiratory and metabolic acidosis with mild hypoxemia"),
    (12, "Mixed respiratory and metabolic alkalosis with moderate hypoxemia"),
]

CARDS.append(dict(
    tile="الإجابات 1–6", ico="vial",
    title="إجابات الكتاب 1–6",
    key="abg_ans1to6",
    dc_head="Answers",
    paras=[
        "دي إجابات الكتاب الرسمية للحالات الستة الأولى، وفيها حاجتين في كل إجابة: نوع الـ " + EN("acid-base") + "، وحالة الـ " + EN("oxygenation") + ".",
        "لاحظ إن الإجابة بتضيف " + EN("without hypoxemia") + " أو " + EN("with mild / moderate / severe hypoxemia") + "، وده اللي كان ناقص في ص153.",
        "والحالة 3 اللي كانت ملتبسة هناك، الكتاب بيجاوبها هنا " + EN("compensated respiratory acidosis") + ".",
        "وعملياً: الإجابة الكاملة لازم تقول النظام والتعويض والـ " + EN("oxygenation") + ".",
    ],
    rows=[ANS(*a) for a in A1],
    rfl=["الإجابة ناقصة لو مفيش فيها حالة الـ oxygenation.",
         "الحالة 6 فيها " + EN("severe hypoxemia") + "، ودي أخطر واحدة في الجدول.",
         "الحالة 3 اتأكدت من الكتاب: respiratory acidosis."],
    prec=["اكتب نوع الـ acid-base الأول.",
          "بعدها اكتب التعويض.",
          "بعدها حالة الـ oxygenation."],
    nurse=[("قبل التسجيل", ["سجّل نوع الحالة.",
                          "سجّل الـ oxygenation.",
                          "راجع الإجابة."]),
           ("بلّغ", ["severe hypoxemia.",
                    "أي تدهور."])],
    tips=["الإجابة الكاملة = النظام + التعويض + oxygenation."],
))

CARDS.append(dict(
    tile="الإجابات 7–12", ico="pen",
    title="إجابات الكتاب 7–12",
    key="abg_ans7to12",
    dc_head="Answers 7-12",
    paras=[
        "والحالات من 7 لـ 12 بنفس الشكل: نوع الحالة، وبعدها حالة الـ " + EN("oxygenation") + ".",
        "والحالة 7 هي الوحيدة في النص التاني اللي " + EN("without hypoxemia") + "، لأن الـ " + EN("PaO2") + " فيها 80.",
        "والحالة 11 و12 " + EN("mixed") + " زي ما حلّيناها، والفرق بينهم في الاتجاه.",
        "وعملياً: راجع كل إجابة لوحدها، وخصوصاً كلمة " + EN("mild") + " و " + EN("moderate") + ".",
    ],
    rows=[ANS(*a) for a in A2],
    rfl=["الحالة 10 فيها " + EN("moderate hypoxemia") + " والـ PaO2 60.",
         "الحالة 7 بدون hypoxemia لأن الـ PaO2 80.",
         "راجع كلمة mild و moderate قبل ما تكتب."],
    prec=["اكتب نوع الحالة.",
          "اكتب الـ oxygenation.",
          "راجع الاسم الكامل."],
    nurse=[("قبل التسجيل", ["سجّل نوع الحالة.",
                          "سجّل الـ oxygenation.",
                          "راجع الإجابة."]),
           ("بلّغ", ["moderate hypoxemia.",
                    "أي تدهور."])],
    tips=["نفس الصيغة: النظام + التعويض + oxygenation."],
))

CARDS.append(dict(
    tile="تقسيم الـ hypoxemia", ico="drop",
    title="تقسيم الـ hypoxemia في الكتاب",
    key="abg_hypox",
    dc_head="Hypoxemia",
    paras=[
        "من الإجابات دي نقدر نطلع تقسيم الكتاب للـ " + EN("hypoxemia") + ": " + EN("without") + " لما الـ " + EN("PaO2") + " 80 أو أكتر.",
        "و " + EN("mild") + " لما تكون في السبعينات، و " + EN("moderate") + " في الستينات، و " + EN("severe") + " أقل من 60.",
        "والحالة 6 عندها " + EN("PaO2 59") + "، والكتاب سمّاها " + EN("severe hypoxemia") + ".",
        "وعملياً: التقسيم ده هو اللي تمشي عليه في الكتاب، حتى لو لقيت مصادر تانية بتقسم بحدود مختلفة.",
    ],
    rows=[
        ("without hypoxemia", EN("PaO2 80 أو أكتر.")),
        ("mild", EN("PaO2 في السبعينات.")),
        ("moderate", EN("PaO2 في الستينات.")),
        ("severe", EN("PaO2 أقل من 60.")),
    ],
    flag=["الكتاب بيقسم الـ hypoxemia في الإجابات دي لـ mild و moderate و severe على القيم اللي في ص153.",
          "وفيه مصادر تانية بتقسمها بحدود مختلفة (60-79 و 40-59 وأقل من 40)، فاتبع تقسيم الكتاب هنا."],
    flag_src="Respiratory Therapy Zone - ABG oxygenation interpretation",
    rfl=["أقل من 60 = severe في تقسيم الكتاب.",
         "لو الـ PaO2 80 بالظبط، الكتاب بيعتبرها without hypoxemia.",
         "التقسيم ده للـ oxygenation بس، مش للـ acid-base."],
    prec=["حدد الـ PaO2.",
          "طبّق تقسيم الكتاب.",
          "اكتبها في الإجابة."],
    nurse=[("قبل التسجيل", ["سجّل الـ PaO2.",
                          "حدد الدرجة.",
                          "سجّلها في الإجابة."]),
           ("بلّغ", ["severe hypoxemia.",
                    "أي تدهور تنفسي."])],
    tips=["80 أو أكتر without، والسبعينات mild، والستينات moderate، وأقل من 60 severe."],
))
