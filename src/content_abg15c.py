# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
BR = "<br>"
def CASE(n, vals, ans):
    a = ans if any("\u0600" <= ch <= "\u06ff" for ch in ans) else EN(ans)
    return (f"حالة {n}", EN(vals) + " " + BR + "التفسير:" + BR + a)

CARDS = []

CARDS.append(dict(
    tile="إزاي تحل الجدول", ico="steps",
    title="إزاي تحل الـ 12 حالة",
    key="abg_exhow",
    dc_head="Examples",
    paras=[
        "الصفحة دي جدول فيه " + EN("12 cases") + "، والأعمدة: " + EN("pH") + " و " + EN("PCO2") + " و " + EN("HCO3") + " و " + EN("PaO2") + " و " + EN("Interpretation") + ".",
        "عمود الـ " + EN("Interpretation") + " في الكتاب فاضي، يعني الجدول ده تمرين تحلّه بنفسك.",
        "فالحل بنفس خطوات ص149: اقرا الـ " + EN("pH") + " الأول، وبعدها شوف الـ " + EN("PCO2") + " والـ " + EN("HCO3") + "، وبعدها شوف النظام التاني " + EN("normal") + " ولا بيتعوض.",
        "والمدى الطبيعي من ص145: " + EN("pH 7.35-7.45") + "، و " + EN("PCO2 35-45") + "، و " + EN("HCO3 22-26") + "، و " + EN("PaO2 80-100") + ".",
    ],
    rows=[
        ("pH", EN("7.35-7.45")),
        ("PCO2", EN("35-45")),
        ("HCO3", EN("22-26")),
        ("PaO2", EN("80-100")),
    ],
    rfl=["الـ Interpretation فاضي في الكتاب، فالإجابات اللي جاية محسوبة بقواعد الكتاب.",
         "لو الـ pH 7.40 بالظبط، اتجاهه مش واضح، ولازم سريرياً تفسّرها.",
         "أي PaO2 أقل من 60 = بلّغ فوراً."],
    prec=["اكتب المدى الطبيعي جنبك.",
          "حل حالة حالة.",
          "راجع الاسم الكامل."],
    nurse=[("قبل التسجيل", ["سجّل الأرقام.",
                          "اكتب التفسير.",
                          "راجع الاسم."]),
           ("بلّغ", ["PaO2 أقل من 60.",
                    "أي تدهور."])],
    tips=["نفس الخطوات على كل حالة: pH ثم النظامين ثم التعويض."],
))

CASES1 = [
    (1, "pH 7.36, PCO2 47.8, HCO3 28, PaO2 82", "Compensated respiratory acidosis."),
    (2, "pH 7.44, PCO2 46.3, HCO3 31.8, PaO2 88", "Compensated metabolic alkalosis."),
    (3, "pH 7.40, PCO2 47.1, HCO3 27.7, PaO2 72", "Compensated، والاتجاه مش واضح."),
    (4, "pH 7.50, PCO2 32.2, HCO3 25.3, PaO2 68", "Uncompensated respiratory alkalosis."),
    (5, "pH 7.32, PCO2 44.1, HCO3 20.3, PaO2 74", "Uncompensated metabolic acidosis."),
    (6, "pH 7.47, PCO2 32, HCO3 24, PaO2 59", "Uncompensated respiratory alkalosis."),
]
CARDS.append(dict(
    tile="حالات 1–6", ico="vial",
    title="إجابات الحالات 1–6",
    key="abg_ex1to6",
    dc_head="Cases 1-6",
    paras=[
        "الحالات الستة الأولى: التفسير جاي من نفس القواعد، والـ " + EN("PaO2") + " هنشوفه لوحده في الكارت الأخير.",
        "في الحالة 1 و2 الـ " + EN("pH") + " " + EN("normal") + " والـ " + EN("PCO2") + " والـ " + EN("HCO3") + " الاتنين " + EN("abnormal") + "، يبقى " + EN("compensated") + ".",
        "وفي الحالة 4 و5 و6 نظام واحد بس " + EN("abnormal") + "، يبقى " + EN("uncompensated") + ".",
        "والحالة 3 الـ " + EN("pH") + " فيها 7.40 بالظبط، فاتجاهه مش واضح، وده اللي بيخليها ملتبسة.",
    ],
    rows=[CASE(*c) for c in CASES1],
    rfl=["الحالة 3 هي الوحيدة الملتبسة، متكتبهاش من غير ما تراجع.",
         "الحالة 6 الـ PaO2 فيها 59، يعني أقل من 60.",
         "الحالات 4 و5 و6 نظام واحد abnormal بس."],
    prec=["ابدأ بالـ pH.",
          "شوف النظامين.",
          "اكتب الاسم الكامل."],
    nurse=[("قبل التسجيل", ["سجّل الأرقام.",
                          "اكتب التفسير.",
                          "علّم على الملتبس."]),
           ("بلّغ", ["PaO2 أقل من 60.",
                    "أي تدهور."])],
    tips=["pH normal + نظامين abnormal = compensated."],
))

CASES2 = [
    (7, "pH 7.51, PCO2 32, HCO3 20, PaO2 80", "Partially compensated respiratory alkalosis."),
    (8, "pH 7.32, PCO2 48, HCO3 28, PaO2 78", "Partially compensated respiratory acidosis."),
    (9, "pH 7.48, PCO2 47, HCO3 27, PaO2 70", "Partially compensated metabolic alkalosis."),
    (10, "pH 7.33, PCO2 33, HCO3 21, PaO2 60", "Partially compensated metabolic acidosis."),
    (11, "pH 7.34, PCO2 49, HCO3 20, PaO2 78", "Mixed respiratory and metabolic acidosis."),
    (12, "pH 7.47, PCO2 32, HCO3 28, PaO2 68", "Mixed respiratory and metabolic alkalosis."),
]
CARDS.append(dict(
    tile="حالات 7–12", ico="pen",
    title="إجابات الحالات 7–12",
    key="abg_ex7to12",
    dc_head="Cases 7-12",
    paras=[
        "الحالات من 7 لـ 10: الـ " + EN("pH") + " " + EN("abnormal") + " والـ " + EN("PCO2") + " والـ " + EN("HCO3") + " الاتنين " + EN("abnormal") + " في اتجاهين مختلفين، يبقى " + EN("partially compensated") + ".",
        "واللي يحدد النوع هو النظام اللي ماشي مع اتجاه الـ " + EN("pH") + ".",
        "والحالة 11 و12: التلات متغيرات كلهم في نفس الاتجاه، يبقى " + EN("mixed") + " زي ص152.",
        "وعملياً: لو الاتجاه واحد للثلاثة يبقى " + EN("mixed") + "، ولو النظام التاني ماشي عكس يبقى " + EN("partial") + ".",
    ],
    rows=[CASE(*c) for c in CASES2],
    rfl=["الحالة 10 الـ PaO2 فيها 60، على حد البلاغ.",
         "الحالة 11 و12 التلاتة في نفس الاتجاه.",
         "الحالات 7 لـ 10 النظام التاني بيتعوض."],
    prec=["حدد اتجاه الـ pH.",
          "شوف مين ماشي معاه.",
          "اكتب الاسم الكامل."],
    nurse=[("قبل التسجيل", ["سجّل الأرقام.",
                          "اكتب التفسير.",
                          "راجع الاسم."]),
           ("بلّغ", ["PaO2 على 60 أو أقل.",
                    "أي تدهور."])],
    tips=["التلاتة في نفس الاتجاه = mixed، واتجاهين مختلفين = partial."],
))

CARDS.append(dict(
    tile="الـ PaO2 والملتبس", ico="drop",
    title="الـ PaO2 والحالة الملتبسة",
    key="abg_expao2",
    dc_head="PaO2",
    paras=[
        "عمود الـ " + EN("PaO2") + " في الجدول بيقول حاجة تانية غير الـ " + EN("acid-base") + ": oxygenation.",
        "المدى الطبيعي " + EN("80-100") + "، وأقل من " + EN("80") + " يبقى " + EN("hypoxemia") + "، وأقل من " + EN("60") + " يبقى بلاغ فوري.",
        "وفي الجدول: الحالة 6 فيها " + EN("59") + "، والحالة 10 فيها " + EN("60") + "، والحالة 7 فيها " + EN("80") + " على الحد.",
        "والحالة 3 هي الوحيدة اللي الـ " + EN("pH") + " فيها 7.40 بالظبط، فمش واضح مايل ناحية إيه، فلازم السريرية تحدد.",
    ],
    rows=[
        ("PaO2 80-100", EN("normal.")),
        ("PaO2 أقل من 80", EN("hypoxemia.")),
        ("PaO2 أقل من 60", EN("بلاغ فوري.")),
        ("الحالة 3", EN("pH 7.40 = اتجاه غير واضح.")),
    ],
    rfl=["أقل من 60 = بلّغ فوراً.",
         "الـ hypoxemia مش بتتفسّر بقواعد الـ acid-base.",
         "الحالة 3 محتاجة سريرية قبل التسمية."],
    prec=["افصل الـ acid-base عن الـ oxygenation.",
          "علّم على أي PaO2 أقل من 80.",
          "بلّغ عن أقل من 60."],
    nurse=[("قبل التسجيل", ["سجّل الـ PaO2.",
                          "علّم على الأقل من 80.",
                          "بلّغ عن الأقل من 60."]),
           ("بلّغ", ["PaO2 أقل من 60.",
                    "تدهور التنفس."])],
    tips=["الـ PaO2 لوحده: أقل من 80 hypoxemia، وأقل من 60 بلاغ فوري."],
))
