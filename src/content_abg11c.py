# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="مثال 3", ico="vial",
    title="مثال 3: pH 7.32",
    key="abg_racex3",
    dc_head="Example 3",
    paras=[
        "المثال التالت: " + EN("pH: 7.32") + "، و " + EN("PCO2: 48") + "، و " + EN("HCO3: 24") + ".",
        "أول حاجة عينك على الـ " + EN("pH") + "، لقيته " + EN("abnormal") + "، والـ " + EN("two systems") + " واحد " + EN("abnormal") + " والتاني " + EN("normal") + "، يبقى دي حالة " + EN("uncompensated") + ".",
        "والـ " + EN("pH") + " " + EN("abnormal") + " ناحية " + EN("acidosis") + "، والـ " + EN("PCO2") + " " + EN("abnormal") + " وبيقول " + EN("respiratory acidosis") + "، والـ " + EN("HCO3") + " " + EN("normal") + ".",
        "فالنظام اللي abnormal ماشي مع الـ " + EN("pH") + "، وهو ده سبب المشكلة، يبقى " + EN("uncompensated respiratory acidosis") + ".",
    ],
    rows=[
        ("pH", EN("7.32 (abnormal, acidosis).")),
        ("PCO2", EN("48 (abnormal, respiratory acidosis).")),
        ("HCO3", EN("24 (normal).")),
        ("الخلاصة", EN("Uncompensated respiratory acidosis.")),
    ],
    rfl=["pH 7.32 مع PCO2 عالي = بلّغ.",
         "الحالة مش متعوضة، والتعويض الكلوي لسه مابدأش.",
         "أي تدهور في الوعي أو التنفس = طارئ."],
    prec=["اقرا الـ pH الأول.",
          "شوف الـ PCO2 والـ HCO3.",
          "سجّل الخلاصة."],
    nurse=[("قبل التسجيل", ["سجّل التلاتة.",
                          "راقب التنفس.",
                          "سجّل الخلاصة."]),
           ("بلّغ", ["pH 7.32.",
                    "تعب تنفسي."])],
    tips=["pH 7.32 + PCO2 48 + HCO3 24 = uncompensated respiratory acidosis."],
))

CARDS.append(dict(
    tile="خطوات الحل", ico="steps",
    title="خطوات الحل على أي مثال",
    key="abg_racsteps",
    dc_head="Steps",
    paras=[
        "بعد التلات أمثلة، الخطوات بقت ثابتة: اقرا الـ " + EN("pH") + " الأول وحدد " + EN("acidosis") + " ولا " + EN("alkalosis") + ".",
        "بعدها شوف الـ " + EN("PCO2") + " والـ " + EN("HCO3") + ": مين فيهم " + EN("abnormal") + "؟ ده النظام اللي فيه المشكلة.",
        "وبعدها شوف النظام التاني: لو " + EN("normal") + " يبقى " + EN("uncompensated") + "، ولو ماشي في اتجاه التعويض يبقى " + EN("partial") + " أو " + EN("compensated") + ".",
        "وعملياً: الاسم النهائي بيتكوّن من تلات حتت: " + EN("compensated") + " أو " + EN("uncompensated") + "، وبعدها " + EN("respiratory") + " أو " + EN("metabolic") + "، وبعدها " + EN("acidosis") + " أو " + EN("alkalosis") + ".",
    ],
    rows=[
        ("الخطوة 1", "pH: acidosis ولا alkalosis؟"),
        ("الخطوة 2", EN("PCO2 و HCO3: مين abnormal؟")),
        ("الخطوة 3", EN("النظام التاني: normal ولا بيتعوض؟")),
        ("الخطوة 4", "اكتب الاسم الكامل بترتيبه."),
    ],
    rfl=["لو الاسم ناقص حتة، راجع الخطوات.",
         "لو الـ pH normal والنظامين abnormal، الحالة compensated.",
         "لو مش متأكد، اسأل قبل ما تبلّغ."],
    prec=["اكتب الأرقام التلاتة الأول.",
          "حدد النظام abnormal.",
          "اكتب الاسم الكامل."],
    nurse=[("قبل التسجيل", ["سجّل الأرقام.",
                          "اكتب الاسم الكامل.",
                          "سجّل الوقت."]),
           ("بلّغ", ["الاسم الكامل للحالة.",
                    "أي تدهور."])],
    tips=["الاسم = compensation + system + direction."],
))
