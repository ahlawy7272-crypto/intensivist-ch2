# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="steps",
    title="قياس المسافة: من الأنف للـ ear lobe",
    tile_label="قياس المسافة",
    key="lab85_measure1",
    dc_head="Step 1",
    paras=[
        "الخطوة الأولى في تركيب الأنبوب هي قياس المسافة من " + EN("bridge of the nose") + " للـ " + EN("ear lobe") + ".",
        "القياس بيبدأ من أعلى الأنف (الـ " + EN("bridge") + ") وينتهي عند شحمة الودن (الـ " + EN("ear lobe") + ").",
    ],
    rows=[
        ("من", "bridge of the nose."),
        ("لحد", "ear lobe."),
    ],
    rfl=["القياس بيبدأ من " + EN("bridge of the nose") + ".",
         "وبينتهي عند الـ " + EN("ear lobe") + ".",
         "القياس ده أول جزء من طول الأنبوب."],
    prec=["اتأكد إن الأنبوب مشدود على الخط.",
          "اتأكد من نقطة البداية على الأنف.",
          "اتأكد من نقطة النهاية عند شحمة الودن."],
    nurse=[("قبل الإدخال", ["نقطة البداية على الأنف.",
                        "نقطة النهاية عند الـ ear lobe."]),
           ("بلّغ", ["أي صعوبة في القياس."])],
    figs=[("/workspace/site/src/img/ngt_step1.jpg", "Step 1: bridge of the nose → ear lobe")],
    tips=["الخطوة 1: قيس من الـ bridge of the nose للـ ear lobe، وده أول جزء من طول الأنبوب."],
))

CARDS.append(dict(
    tile="2", ico="steps",
    title="تكملة القياس لتحت الـ xiphisternum",
    tile_label="تكملة القياس",
    key="lab85_measure2",
    dc_head="Step 2",
    paras=[
        "بعد الـ " + EN("ear lobe") + " بنكمّل القياس لحد " + EN("5 cm") + " تحت الـ " + EN("xiphisternum") + ".",
        "القياس كله بيبقى: من " + EN("bridge of the nose") + " للـ " + EN("ear lobe") + " وبعدها " + EN("5 cm") + " تحت الـ " + EN("xiphisternum") + ".",
    ],
    rows=[
        ("من", "bridge of the nose."),
        ("للـ", "ear lobe."),
        ("وبعدها", "5 cm تحت الـ xiphisternum."),
    ],
    rfl=["القياس بيكمل لحد " + EN("5 cm") + " تحت الـ " + EN("xiphisternum") + ".",
         "الطول الكلي = أنف + شحمة الودن + " + EN("5 cm") + " تحت الـ " + EN("xiphisternum") + ".",
         "القياس ده هو الطول اللي هتدخله."],
    prec=["اتأكد من علامة الـ " + EN("5 cm") + ".",
          "اتأكد إن القياس على خط مستقيم.",
          "سجّل الطول النهائي."],
    nurse=[("قبل الإدخال", ["نقطة الـ " + EN("5 cm") + " تحت الـ xiphisternum.",
                        "الطول الكلي."]),
           ("بلّغ", ["أي اختلاف في القياس."])],
    figs=[("/workspace/site/src/img/ngt_step2.jpg", "Step 2: ear lobe → 5 cm below the xiphisternum")],
    tips=["الخطوة 2: كمّل القياس من الـ ear lobe لحد 5 cm تحت الـ xiphisternum، والطول الكلي هو اللي هتدخله."],
))

CARDS.append(dict(
    tile="3", ico="clip",
    title="تسجيل طول الإدخال",
    key="lab85_note",
    dc_head="Step 3",
    paras=[
        "بعد ما تخلص القياس، سجّل طول الإدخال (" + EN("note the insertion length") + ") عند العلامة اللي على الأنبوب.",
        "العلامة دي هي اللي هتقف عندها لما تدخل الأنبوب.",
    ],
    rows=[
        ("المطلوب", "note the insertion length."),
        ("يعني إيه", "تسجّل الطول اللي هتدخله عند العلامة."),
    ],
    rfl=["الطول المسجّل هو اللي هتقف عنده.",
         "العلامة على الأنبوب بتوريك الطول.",
         "من غير تسجيل الطول مفيش طريقة تتأكد إنك دخلت المسافة الصح."],
    prec=["اتأكد من العلامة قبل الإدخال.",
          "متغيّرش العلامة بعد القياس.",
          "سجّل الطول في الملف."],
    nurse=[("قبل الإدخال", ["الطول المسجّل.",
                        "العلامة على الأنبوب."]),
           ("بلّغ", ["أي شك في العلامة."])],
    figs=[("/workspace/site/src/img/ngt_step3.jpg", "Step 3: note the insertion length")],
    tips=["الخطوة 3: سجّل طول الإدخال عند العلامة على الأنبوب، والعلامة دي هي اللي هتقف عندها."],
))

CARDS.append(dict(
    tile="4", ico="syr",
    title="إدخال الأنبوب للطول المطلوب",
    tile_label="إدخال الأنبوب",
    key="lab85_advance",
    dc_head="Step 4",
    paras=[
        "كمّل إدخال الأنبوب لحد ما توصل للطول المطلوب (" + EN("advance the NG tube until you reach the desired length of insertion") + ").",
        "واتجاه الإدخال بيكون ناحية الـ " + EN("occiput") + " (مؤخرة الراس).",
    ],
    rows=[
        ("المطلوب", "advance the NG tube until you reach the desired length of insertion."),
        ("الاتجاه", "aiming towards occiput."),
    ],
    rfl=["الإدخال لحد الطول المطلوب.",
         "الاتجاه ناحية الـ " + EN("occiput") + ".",
         "متعديش الطول اللي قسته."],
    prec=["اتأكد من الاتجاه ناحية الـ " + EN("occiput") + ".",
          "اتأكد إن الأنبوب بيدخل من غير مقاومة.",
          "قف عند العلامة."],
    nurse=[("وقت الإدخال", ["الاتجاه ناحية الـ occiput.",
                        "الطول المطلوب.",
                        "أي مقاومة."]),
           ("بلّغ", ["أي مقاومة.",
                    "أي كحة أو ضيق في النفس."])],
    figs=[("/workspace/site/src/img/ngt_step4.jpg", "Step 4: advance the NG tube (aiming towards occiput)")],
    tips=["الخطوة 4: كمّل الإدخال لحد الطول المطلوب، والاتجاه ناحية الـ occiput، ولو حصل مقاومة تقف."],
))

CARDS.append(dict(
    tile="5", ico="check",
    title="تثبيت الأنبوب",
    key="lab85_secure",
    dc_head="Step 5",
    paras=[
        "الخطوة الأخيرة هي تثبيت الأنبوب (" + EN("secure the NG tube") + ") عند الأنف.",
        "التثبيت بيمنع الأنبوب إنه يتحرك من مكانه بعد الإدخال.",
    ],
    rows=[
        ("المطلوب", "secure the NG tube."),
        ("المكان", "عند الأنف."),
    ],
    rfl=["التثبيت آخر خطوة.",
         "التثبيت عند الأنف.",
         "من غير تثبيت الأنبوب ممكن يتحرك."],
    prec=["اتأكد إن الأنبوب في المكان الصح قبل التثبيت.",
          "اتأكد إن التثبيت مشدود من غير ما يضغط على الأنف.",
          "سجّل التثبيت في الملف."],
    nurse=[("بعد الإدخال", ["مكان الأنبوب.",
                        "التثبيت عند الأنف."]),
           ("بلّغ", ["أي تحرك للأنبوب.",
                    "أي ضغط على الأنف."])],
    figs=[("/workspace/site/src/img/ngt_step5.jpg", "Step 5: secure the NG tube")],
    tips=["الخطوة 5: ثبّت الأنبوب عند الأنف بعد ما تتأكد إنه في المكان الصح."],
))
