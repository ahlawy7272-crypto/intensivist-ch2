# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="drop",
    title="الجزء السفلي (The Lower Part)",
    tile_label="الجزء السفلي",
    key="lab108_lower",
    dc_head="3- The Lower Part",
    paras=[
        "الجزء السفلي بيحتوي على رف زجاج على الأقل من كل نوع من أنواع المحاليل اللي بنستخدمها في الـ " + EN("ICU") + " زي الـ " + EN("N.saline, Dextrose......") + " وغيرها.",
        "وبالإضافة إنه بيحتوي على " + EN("Different Sizes of Sphygmomanometer Cuffs."),
    ],
    rows=[
        ("المحاليل", EN("N.saline, Dextrose......") + " وغيرها."),
        ("إضافات", EN("Different Sizes of Sphygmomanometer Cuffs.")),
    ],
    rfl=["رف زجاج للمحاليل.",
         "N.saline و Dextrose وغيرها.",
         "أكياس ضغط بمقاسات مختلفة."],
    prec=["اتأكد من وجود المحاليل.",
          "اتأكد من صلاحيتها.",
          "اتأكد من مقاسات أكياس الضغط."],
    nurse=[("كل شيفت", ["المحاليل.",
                    "الصلاحية.",
                    "مقاسات الأكياس."]),
           ("بلّغ", ["أي نقص في المحاليل."])],
    tips=["الجزء السفلي فيه رف زجاج للمحاليل (N.saline، Dextrose وغيرها) و Sphygmomanometer Cuffs بمقاسات مختلفة."],
))

CARDS.append(dict(
    tile="2", ico="chart",
    title="الجانبين (Two Sides)",
    tile_label="الجانبين",
    key="lab108_sides",
    dc_head="Two Sides",
    paras=[
        "الجانب الشمال (" + EN("Left side") + ") بيحتوي على الـ " + EN("Cardiopulmonary Resuscitation Board."),
        "وفيه نوع من الـ " + EN("Crash Cart") + " الـ " + EN("Board") + " بيبقى موجود في الـ " + EN("Back") + " مش في الـ " + EN("Side."),
        "والجانب اليمين (" + EN("Right side") + ") بيحتوي على الـ " + EN("Portable Oxygen Cylinder") + " وكمان مكان لجمع فارغ الأدوية.",
    ],
    rows=[
        (EN("Left side"), EN("Cardiopulmonary Resuscitation Board.")),
        ("ملاحظة", "في نوع الـ Board بيبقى في الـ Back مش في الـ Side."),
        (EN("Right side"), EN("Portable Oxygen Cylinder") + " + مكان جمع فارغ الأدوية."),
    ],
    figs=[("/workspace/site/src/img/cc299.jpg", "ص 299 — شكل الـ Crash Cart بالجانبين")],
    rfl=["الشمال: CPR Board.",
         "اليمين: أسطوانة أكسجين محمولة.",
         "ومكان لفارغ الأدوية."],
    prec=["اتأكد من وجود الـ Board.",
          "اتأكد من أسطوانة الأكسجين.",
          "اتأكد من مكان فارغ الأدوية."],
    nurse=[("كل شيفت", ["Board.",
                    "أسطوانة الأكسجين.",
                    "فارغ الأدوية."]),
           ("بلّغ", ["أي نقص."])],
    tips=["الشمال فيه CPR Board (وفي نوع بيبقى في الـ Back)، واليمين فيه Portable Oxygen Cylinder ومكان لجمع فارغ الأدوية."],
))

CARDS.append(dict(
    tile="3", ico="check",
    title="فحص العربة كل شيفت",
    tile_label="فحص الشيفت",
    key="lab108_check",
    dc_head="Shift check",
    paras=[
        "المفروض إن الـ " + EN("Crash cart") + " تتشيّك كل " + EN("Shift."),
        "ولازم تتأكد إن كل الـ " + EN("Equipment and Drugs") + " بتاعها كاملة.",
    ],
    rows=[
        ("التوقيت", "كل " + EN("Shift.")),
        ("المطلوب", "التأكد إن كل الـ " + EN("Equipment and Drugs") + " كاملة."),
    ],
    rfl=["تشييك كل شيفت.",
         "المعدات كاملة.",
         "الأدوية كاملة."],
    prec=["اتأكد من المعدات.",
          "اتأكد من الأدوية.",
          "اتأكد من التسجيل."],
    nurse=[("كل شيفت", ["المعدات.",
                    "الأدوية.",
                    "التوقيع على التشييك."]),
           ("بلّغ", ["أي نقص فورًا."])],
    tips=["Crash cart لازم تتشيّك كل Shift، والتأكد إن كل الـ Equipment والـ Drugs كاملة."],
))
