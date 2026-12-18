# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="مكان الـ Migration", ico="chart",
    title="Endotracheal Migration",
    key="lab32_where",
    dc_head="Migration Side",
    paras=[
        "أكتر مشكلة بتواجهنا مع الأنبوبة هي إن بيحصلها " + EN("migration") + "، وفي الغالب بيكون ناحية الـ " + EN("Right Mainstem bronchus") + ".",
        "ودا لأنها " + EN("Wider, Shorter and More Vertical") + "، فسهل إن يحصل فيها الـ migration.",
        "وعلى عكس الـ " + EN("Left Bronchus") + "، بتكوينها وزاوية بتاعتها " + EN("more sharp") + "، فصعب فيها عملية الـ " + EN("Endotracheal Migration") + ".",
    ],
    rows=[
        ("أكتر مشكلة", "الـ migration بتاعة الأنبوبة."),
        ("المكان الغالب", "الـ Right Mainstem bronchus."),
        ("السبب", "اليمين Wider, Shorter and More Vertical."),
        ("اليسار", "زاويته more sharp فصعب يحصل فيه migration."),
    ],
    rfl=["بتحصل أكتر ناحية الـ right mainstem bronchus.",
         "اليمين أوسع وأقصر وأكتر عمودية.",
         "اليسار زاويته أحدّ فمقاوم للـ migration."],
    prec=["ثبّت الأنبوبة كويس.",
          "راقب دخول الهوا في الناحيتين.",
          "خد بالك من اليمين أكتر."],
    nurse=[("قبل التسجيل", ["ثبات الأنبوبة.",
                          "دخول الهوا في الناحيتين.",
                          "أي تغير في الصدر."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي شك في migration."])],
    tips=["بتحصل أكتر ناحية اليمين لأن الـ right mainstem أوسع وأقصر وأكتر عمودية، واليسار زاويته أحدّ."],
))

CARDS.append(dict(
    tile="خطورة الـ Migration", ico="bad",
    title="Why migration is dangerous",
    key="lab32_risk",
    dc_head="Risk",
    paras=[
        "وليه رايحة خطر الـ " + EN("Migration") + "؟",
        "و" + EN("Paul Marino") + " قالك: " + EN("Selective ventilation of one lung results in progressive atelectasis in the non-ventilated lung") + ".",
        "والصورة في الصفحة بتوضح النقطة دي: الـ " + EN("Endotracheal Tube") + " في ناحية، والـ " + EN("Atelectasis of Left Lung") + " في الناحية التانية.",
    ],
    rows=[
        ("الخطر", "تهوية ناحية واحدة بس من الرئة."),
        ("النتيجة", "atelectasis متزايد في الرئة اللي مش بتهوي."),
        ("المصدر", EN("Paul Marino") + "."),
        ("الصورة", "Endotracheal Tube و Atelectasis of Left Lung."),
    ],
    rfl=["التهوية الناحية الواحدة بتعمل atelectasis في الرئة التانية.",
         "والـ atelectasis بيزيد مع الوقت.",
         "لازم نمنع الـ migration من الأساس."],
    prec=["راقب التهوية في الناحيتين.",
          "تابع الأشعة.",
          "بلّغ فوراً لو الهوا ناحية واحدة."],
    nurse=[("قبل التسجيل", ["تهوية الناحيتين.",
                          "علامات نقص الأكسجين.",
                          "الأشعة."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي atelectasis جديدة."])],
    tips=["خطورة الـ migration: تهوية رئة واحدة بتعمل atelectasis متزايد في الرئة اللي مش بتهوي (Paul Marino)."],
))

CARDS.append(dict(
    tile="منع الـ Migration", ico="cog",
    title="Prevention: depth from teeth",
    key="lab32_prevent",
    dc_head="Prevention",
    paras=[
        "وعشان نتجنب حدوث الـ " + EN("Migration") + "، هنعمل إيه؟",
        "ممنوع تخلي طرف الأنبوبة (" + EN("tip of ETT") + ") يدخل أكتر من 21 سم من الأسنان (" + EN("from the teeth") + ") بالنسبة للإناث.",
        "وأكتر من 23 سم من الأسنان بالنسبة للذكور (" + EN("Males") + ").",
    ],
    rows=[
        ("الإناث", "ممنوع أكتر من 21 سم من الأسنان."),
        ("الذكور", "ممنوع أكتر من 23 سم من الأسنان."),
    ],
    rfl=["الإناث: أقل من 21 سم من الأسنان.",
         "الذكور: أقل من 23 سم من الأسنان.",
         "الدخول الزيادة بيعمل migration."],
    prec=["اقيس من الأسنان.",
          "سجّل العمق.",
          "ثبّت عند العمق الصح."],
    nurse=[("قبل التسجيل", ["عمق الأنبوبة.",
                          "نوع المريض (ذكر/أنثى).",
                          "علامة الأسنان."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي عمق زيادة."])],
    tips=["منع الـ migration: الإناث أقل من 21 سم من الأسنان، والذكور أقل من 23 سم."],
))

CARDS.append(dict(
    tile="الأشعة والمتابعة", ico="drop",
    title="Chest X-ray & follow-up",
    key="lab32_cxr",
    dc_head="CXR Follow-up",
    paras=[
        "وبعد ما تركبها مباشرة، لازم تعمل " + EN("Chest X-ray") + " وتخلي الـ " + EN("tip") + " بتاعها " + EN("at least 3 cm above carina") + ".",
        "وتابعها بالـ " + EN("Periodic Chest X-ray") + ".",
    ],
    rows=[
        ("بعد التركيب", "Chest X-ray مباشرة."),
        ("الطرف", "at least 3 cm above carina."),
        ("المتابعة", "Periodic Chest X-ray."),
    ],
    rfl=["أشعة بعد التركيب مباشرة.",
         "الطرف 3 سم على الأقل فوق الـ carina.",
         "متابعة بأشعة دورية."],
    prec=["متأخرش الأشعة.",
          "راجع مسافة الطرف.",
          "تابع بأشعة دورية."],
    nurse=[("قبل التسجيل", ["وقت الأشعة.",
                          "مسافة الطرف.",
                          "مواعيد المتابعة."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي طرف أقل من 3 سم فوق الـ carina."])],
    tips=["بعد التركيب: أشعة صدر مباشرة والطرف 3 سم على الأقل فوق الـ carina، ومتابعة بأشعة دورية."],
))
