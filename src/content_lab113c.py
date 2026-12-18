# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="drop",
    title="نظافة الجلد والملاية",
    tile_label="النظافة",
    key="lab113_clean",
    dc_head="Keep skin dry and clean",
    paras=[
        "أول خطوات الوقاية: " + EN("Keep skin dry and clean") + " — المحافظة على الجلد نظيف وجاف.",
        "وكمان " + EN("Make sure the patient has clean linens") + " — التأكد من نظافة ملاية السرير.",
        "و" + EN("Make sure the patient wearing a clean gown") + " — التأكد من إن المريض لابس جاون نظيف.",
    ],
    rows=[
        (EN("Keep skin dry and clean"), "الجلد نظيف وجاف."),
        (EN("Clean linens"), "ملاية السرير نضيفة."),
        (EN("Clean gown"), "جاون نظيف للمريض."),
    ],
    rfl=["الجلد جاف ونظيف.",
         "الملاية نضيفة.",
         "الجاون نظيف."],
    prec=["اتأكد من جفاف الجلد.",
          "اتأكد من تغيير الملاية.",
          "اتأكد من الجاون."],
    nurse=[("كل وردية", ["جفاف الجلد.",
                     "الملاية.",
                     "الجاون."]),
           ("بلّغ", ["أي رطوبة مستمرة."])],
    tips=["من الوقاية: Keep skin dry and clean، clean linens، وclean gown — الجلد جاف ونظيف وملاية وجاون نضيفين."],
))

CARDS.append(dict(
    tile="2", ico="vial",
    title="التغذية والسوائل",
    tile_label="التغذية",
    key="lab113_nutrition",
    dc_head="Nutrition & fluids",
    paras=[
        "و" + EN("Maintaining good nutrition and fluid intake") + " — التأكد من التغذية الصحية للمريض وتناول كمية وفيرة من السوائل.",
    ],
    rows=[
        (EN("Nutrition"), "تغذية صحية."),
        (EN("Fluid intake"), "كمية وفيرة من السوائل."),
    ],
    rfl=["تغذية صحية.",
         "سوائل وفيرة.",
         "لازم دعم تغذية."],
    prec=["اتأكد من الأكل.",
          "اتأكد من السوائل.",
          "اتأكد من التوثيق."],
    nurse=[("كل وردية", ["الأكل.",
                     "السوائل.",
                     "التوثيق."]),
           ("بلّغ", ["أي سوء تغذية."])],
    tips=["الوقاية بتشمل الحفاظ على تغذية صحية وسوائل وفيرة (good nutrition and fluid intake)."],
))

CARDS.append(dict(
    tile="3", ico="bed",
    title="تقليب المريض",
    tile_label="التقليب",
    key="lab113_turn",
    dc_head="Turning every 2 hours",
    paras=[
        "و" + EN("Turning the patient every 2 hours") + "، لكن المريض اللي عنده سمنة (" + EN("obese patient") + ") يبقى كل ساعة، وهو الحد الأدنى لتقليب المريض.",
    ],
    rows=[
        ("المريض العادي", "كل " + EN("2 hours.")),
        (EN("Obese patient"), "كل " + EN("1 hour.")),
        ("الملاحظة", "ده الحد الأدنى لتقليب المريض."),
    ],
    rfl=["المريض العادي كل ساعتين.",
         "المريض السمين كل ساعة.",
         "ده الحد الأدنى."],
    prec=["اتأكد من جدول التقليب.",
          "اتأكد من وزن المريض.",
          "اتأكد من التوثيق."],
    nurse=[("كل وردية", ["جدول التقليب.",
                     "وزن المريض.",
                     "التوثيق."]),
           ("بلّغ", ["أي تأخير في التقليب."])],
    tips=["تقليب المريض كل ساعتين، والمريض اللي عنده سمنة كل ساعة، وده الحد الأدنى."],
))

CARDS.append(dict(
    tile="4", ico="eye",
    title="الجلد الملامس للأجهزة",
    tile_label="الأجهزة",
    key="lab113_devices",
    dc_head="Skin under medical devices",
    paras=[
        "و" + EN("Routinely assess the skin integrity that comes into contact with medical devices") + " — التقييم الروتيني للجلد الملامس للأجهزة الطبية زي الـ " + EN("splint") + " وغيرها.",
    ],
    rows=[
        ("المطلوب", "تقييم روتيني للجلد."),
        ("أمثلة", EN("splint") + " وغيرها من الأجهزة الطبية."),
    ],
    rfl=["افحص الجلد تحت الأجهزة.",
         "زي الـ splint.",
         "بشكل روتيني."],
    prec=["اتأكد من الجلد تحت الجهاز.",
          "اتأكد من وجود وسادة.",
          "اتأكد من التوثيق."],
    nurse=[("كل وردية", ["الجلد تحت الجهاز.",
                     "الوسادة.",
                     "التوثيق."]),
           ("بلّغ", ["أي احمرار تحت الجهاز."])],
    tips=["لازم تقييم روتيني للجلد الملامس للأجهزة الطبية زي الـ splint وغيرها."],
))

CARDS.append(dict(
    tile="5", ico="monitor",
    title="المرتبة الهوائية",
    tile_label="المرتبة الهوائية",
    key="lab113_mattress",
    dc_head="Air mattress",
    paras=[
        "و" + EN("Use the air mattress for all patients in ICU") + " — استعمال المرتبة الهوائية لجميع مرضى العناية المركزة.",
    ],
    rows=[
        ("المطلوب", "استعمال المرتبة الهوائية."),
        ("الفئة", "جميع مرضى الـ " + EN("ICU.")),
    ],
    rfl=["مرتبة هوائية لكل مرضى الـ ICU.",
         "لتقليل الضغط.",
         "مع التقليب المنتظم."],
    prec=["اتأكد من تشغيل المرتبة.",
          "اتأكد من ضغط الهواء.",
          "اتأكد من التقليب."],
    nurse=[("كل وردية", ["تشغيل المرتبة.",
                     "ضغط الهواء.",
                     "التقليب."]),
           ("بلّغ", ["أي عطل في المرتبة."])],
    tips=["استعمال المرتبة الهوائية (air mattress) لجميع مرضى الـ ICU."],
))
