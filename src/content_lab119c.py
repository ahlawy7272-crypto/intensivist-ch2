# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="bed",
    title="وضعية ترندلنبورج (5)",
    tile_label="Trendelenburg",
    key="lab119_def",
    dc_head="(5) Trendelenburg Position",
    paras=[
        EN("Trendelenburg Position") + ": " + EN("The patient lying supine with feet higher than head by 15 – 30 degree."),
        "يعني المريض بيكون نايم على ضهره " + EN("flat") + " عادي، بس مستوى القدم بيكون أعلى من مستوى الرأس بـ " + EN("15 – 30") + " درجة.",
    ],
    rows=[
        ("الوضع", EN("Supine") + " على الظهر."),
        ("الفرق", "القدم أعلى من الرأس بـ " + EN("15 – 30 degree.")),
    ],
    figs=[("/workspace/site/src/img/tr310.jpg", "ص 310 — Trendelenburg و Reverse Trendelenburg")],
    rfl=["نايم على ضهره.",
         "القدم أعلى من الرأس من 15 لـ 30 درجة.",
         "مش وضع عادي، لازم درجة محددة."],
    prec=["اتأكد من درجة الميل.",
          "اتأكد من تثبيت المريض.",
          "اتأكد من التنفس."],
    nurse=[("وقت الوضع", ["درجة الميل.",
                      "تثبيت المريض.",
                      "التنفس."]),
           ("بلّغ", ["أي ضيق نفس."])],
    tips=["Trendelenburg: المريض نايم على ضهره flat، والقدم أعلى من الرأس من 15 لـ 30 درجة."],
))

CARDS.append(dict(
    tile="2", ico="alert",
    title="Hypovolemic Shock",
    tile_label="Hypovolemic Shock",
    key="lab119_shock",
    dc_head="Hypovolemic Shock",
    paras=[
        "استخدامه الأول والأخير في حالة الـ " + EN("Hypovolemic Shock") + "، عشان تحاول بقدر الإمكان إنك " + EN("Maintain Blood Flow to Brain."),
    ],
    rows=[
        ("الاستخدام الأساسي", EN("Hypovolemic Shock.")),
        ("الهدف", EN("Maintain Blood Flow to Brain.")),
    ],
    rfl=["الصدمة النزفية.",
         "الهدف توصيل الدم للمخ.",
         "بس مش بديل عن السوائل."],
    prec=["اتأكد من الـ BP.",
          "اتأكد من مستوى الوعي.",
          "اتأكد من النبض."],
    nurse=[("في الصدمة", ["BP.",
                      "الوعي.",
                      "النبض."]),
           ("بلّغ", ["أي هبوط في الضغط."])],
    tips=["الكتاب بيقول إن الـ Trendelenburg استخدامه الأول والأخير في الـ Hypovolemic Shock عشان الـ Maintain Blood Flow to Brain."],
    flag=["الدليل الحالي مش بيعتمد على وضعية الـ " + EN("Trendelenburg") + " كعلاج للـ " + EN("Hypovolemic Shock") + ": الفايدة المثبتة بسيطة ومؤقتة (تحويل بسيط في الدم)، وممكن تضر لأنها بتقلل وظائف القلب والرئة وترفع الـ " + EN("ICP") + "، والأهم إنها مش بديل عن السوائل والدم. الـ " + EN("Trendelenburg") + " لسه معتمدة في تركيب الـ " + EN("Central Line") + " ومشهورة في الـ " + EN("Anaphylaxis.")],
    flag_src="Cleveland Clinic — Trendelenburg Position (تحديث 2025): استخدامها في الصدمة لم يبقَ موصى به روتينيًا؛ ومراجعة MUHC 2015: الفايدة صغيرة ومؤقتة وممكن تضر القلب والرئة والـ ICP.",
))

CARDS.append(dict(
    tile="3", ico="ecg",
    title="SVT والـ Cardioversion",
    tile_label="SVT",
    key="lab119_svt",
    dc_head="Valsalva & Cardioversion",
    paras=[
        "بتستخدمه كمان في حالة إنك هتعمل " + EN("Valsalva Maneuver") + "، عشان تعمل " + EN("Cardioversion") + " لحالة " + EN("SVT."),
    ],
    rows=[
        ("الاستخدام", EN("Valsalva Maneuver.")),
        ("الهدف", EN("Cardioversion") + " لحالة " + EN("SVT.")),
    ],
    rfl=["للـ SVT.",
         "مع الـ Valsalva Maneuver.",
         "الهدف Cardioversion."],
    prec=["اتأكد من الـ ECG.",
          "اتأكد من الـ BP.",
          "اتأكد من الوعي."],
    nurse=[("وقت الإجراء", ["ECG.",
                       "BP.",
                       "الوعي."]),
           ("بلّغ", ["أي تغير في النبض."])],
    tips=["Trendelenburg بيتستخدم مع الـ Valsalva Maneuver لعمل Cardioversion لحالة SVT."],
))

CARDS.append(dict(
    tile="4", ico="line",
    title="تركيب الـ Central Line",
    tile_label="Central Line",
    key="lab119_cvc",
    dc_head="Central Line",
    paras=[
        "بتستخدمه كمان لو هتركب " + EN("Central Line") + "، سواء " + EN("Internal Jugular") + " أو " + EN("Subclavian."),
        "لأنه بيعملي " + EN("Distension") + " للـ " + EN("Upper Central Veins") + "، فيسهل معاك عملية التركيب.",
    ],
    rows=[
        ("الاستخدام", "تركيب " + EN("Central Line.")),
        ("الأماكن", EN("Internal Jugular") + " أو " + EN("Subclavian.")),
        ("السبب", EN("Distension") + " للـ " + EN("Upper Central Veins.")),
        ("النتيجة", "تسهيل التركيب."),
    ],
    rfl=["لسه معتمدة في الـ Central Line.",
         "بتعمل distension للأوردة.",
         "فبتسهل التركيب."],
    prec=["اتأكد من درجة الميل.",
          "اتأكد من التنفس.",
          "اتأكد من الـ Sterility."],
    nurse=[("وقت التركيب", ["درجة الميل.",
                       "التنفس.",
                       "Sterility."]),
           ("بلّغ", ["أي ضيق نفس."])],
    tips=["Trendelenburg بيتستخدم في تركيب الـ Central Line (Internal Jugular أو Subclavian) لأنه بيعمل Distension للـ Upper Central Veins فيسهل التركيب."],
))

CARDS.append(dict(
    tile="5", ico="tube",
    title="تركيب الـ ETT",
    tile_label="ETT",
    key="lab119_ett",
    dc_head="ETT",
    paras=[
        "هو أفضل " + EN("position") + " لو هتركب " + EN("ETT."),
    ],
    rows=[
        ("الاستخدام", "تركيب " + EN("ETT.")),
        ("الميزة", "أفضل " + EN("position") + " للتركيب."),
    ],
    rfl=["أفضل وضع للـ ETT.",
         "بيفتح مجال الرؤية.",
         "بس لازم مراقبة."],
    prec=["اتأكد من الـ Preoxygenation.",
          "اتأكد من الـ Laryngoscope.",
          "اتأكد من الـ Suction."],
    nurse=[("وقت التركيب", ["Preoxygenation.",
                       "Laryngoscope.",
                       "Suction."]),
           ("بلّغ", ["أي صعوبة في التركيب."])],
    tips=["Trendelenburg هو أفضل position لتركيب الـ ETT حسب الكتاب."],
))

CARDS.append(dict(
    tile="6", ico="steps",
    title="النوعين: العادي والمعكوس",
    tile_label="النوعين",
    key="lab119_types",
    dc_head="نوعين",
    paras=[
        "فيه نوعين منه: " + EN("Trendelenburg Position") + " و " + EN("Reverse Trendelenburg Position."),
    ],
    rows=[
        (EN("Trendelenburg Position"), "القدم أعلى من الرأس."),
        (EN("Reverse Trendelenburg Position"), "الرأس أعلى من القدم."),
    ],
    rfl=["نوعين.",
         "العادي: القدم أعلى.",
         "المعكوس: الرأس أعلى."],
    prec=["اتأكد من النوع المطلوب.",
          "اتأكد من الدرجة.",
          "اتأكد من تثبيت المريض."],
    nurse=[("وقت الوضع", ["النوع المطلوب.",
                      "الدرجة.",
                      "التثبيت."]),
           ("بلّغ", ["أي عدم راحة."])],
    tips=["فيه نوعين: Trendelenburg (القدم أعلى من الرأس) و Reverse Trendelenburg (الرأس أعلى من القدم)."],
))
