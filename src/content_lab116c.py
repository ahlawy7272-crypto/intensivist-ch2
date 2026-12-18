# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="bed",
    title="وضعية البطن (2) Prone",
    tile_label="Prone",
    key="lab116_prone",
    dc_head="(2) Prone Position",
    paras=[
        EN("Prone") + ": " + EN("Abdomen lying position with head turned to one side") + " — المريض نايم على بطنه ورأسه على جنب في ناحية معينة.",
        "والوضع دا سبب شهرة استخدامه إن فيه دراسات كتير أثبتت إنه بيحسن من عملية الـ " + EN("Oxygenation") + " في حالات الـ " + EN("ARDS") + " وحالات الـ " + EN("Diffuse Lung Injury") + " وكمان الـ " + EN("Bilateral lung disease."),
    ],
    rows=[
        ("الوضع", "نايم على البطن والرأس على جنب."),
        ("الفايدة", "بيحسن الـ " + EN("Oxygenation") + " في الـ " + EN("ARDS.")),
        ("كمان", EN("Diffuse Lung Injury") + " و " + EN("Bilateral lung disease.")),
    ],
    figs=[("/workspace/site/src/img/pr307.jpg", "ص 307 — وضعية الـ Prone")],
    rfl=["على البطن والرأس على جنب.",
         "بيحسن الأكسجين في ARDS.",
         "وفيه دراسات كتير بتأكد ده."],
    prec=["اتأكد من وضع الرأس.",
          "اتأكد من الـ Oxygenation.",
          "اتأكد من الـ ETT."],
    nurse=[("كل وردية", ["وضع الرأس.",
                     "الأكسجين.",
                     "ETT."]),
           ("بلّغ", ["أي نقص أكسجين."])],
    tips=["Prone: المريض على بطنه ورأسه على جنب، وبيحسن الـ Oxygenation في الـ ARDS والـ Diffuse Lung Injury والـ Bilateral lung disease."],
))

CARDS.append(dict(
    tile="2", ico="chart",
    title="فوايده الفسيولوجية",
    tile_label="الفسيولوجيا",
    key="lab116_physio",
    dc_head="Respiratory mechanics",
    paras=[
        EN("Prone") + " بيزود الـ " + EN("Functional Residual Capacity") + "، وبيحسن الـ " + EN("Alveolar Ventilation."),
        "وبيحسن الـ " + EN("Ventilation – Perfusion Matching") + "، وبيقلل كمان الـ " + EN("Posterior Lung Atelectasis."),
        "باختصار هو بيحسن كل الـ " + EN("Respiratory Mechanics."),
    ],
    rows=[
        ("بيزود", EN("Functional Residual Capacity.")),
        ("بيحسن", EN("Alveolar Ventilation") + " و " + EN("Ventilation – Perfusion Matching.")),
        ("بيقلل", EN("Posterior Lung Atelectasis.")),
        ("باختصار", "بيحسن كل الـ " + EN("Respiratory Mechanics.")),
    ],
    rfl=["بيزود FRC.",
         "بيحسن الـ V/Q matching.",
         "بيقلل الـ atelectasis الخلفي."],
    prec=["اتأكد من الأكسجين.",
          "اتأكد من الإفرازات.",
          "اتأكد من المتابعة."],
    nurse=[("كل وردية", ["الأكسجين.",
                     "الإفرازات.",
                     "المتابعة."]),
           ("بلّغ", ["أي تدهور تنفسي."])],
    tips=["Prone بيزود الـ Functional Residual Capacity، وبيحسن الـ Alveolar Ventilation والـ V/Q Matching، وبيقلل الـ Posterior Lung Atelectasis، يعني بيحسن كل الـ Respiratory Mechanics."],
))

CARDS.append(dict(
    tile="3", ico="vial",
    title="عيوب الـ Prone",
    tile_label="عيوبه",
    key="lab116_cons",
    dc_head="Disadvantages",
    paras=[
        "طبعًا عيوبه إنه هتحتاج تعمل " + EN("Close Observation") + " للـ " + EN("ETT."),
        "وكمان إنك تكمل على الـ " + EN("Enteral Feeding") + " هيبقى صعب شوية، لأن عندك " + EN("Risk") + " عالي " + EN("for Aspiration") + "، ولازم " + EN("TPN."),
    ],
    rows=[
        (EN("ETT"), "محتاج " + EN("Close Observation.")),
        (EN("Enteral Feeding"), "صعب شوية."),
        ("السبب", "خطر شفط عالي (" + EN("Risk for Aspiration") + ")."),
        ("البديل", EN("TPN.")),
    ],
    rfl=["مراقبة الـ ETT.",
         "التغذية صعبة.",
         "خطر شفط عالي فلازم TPN."],
    prec=["اتأكد من الـ ETT.",
          "اتأكد من وضع التغذية.",
          "اتأكد من علامات الشفط."],
    nurse=[("كل وردية", ["ETT.",
                     "التغذية.",
                     "علامات الشفط."]),
           ("بلّغ", ["أي علامة شفط."])],
    tips=["عيوب الـ Prone: محتاج Close Observation للـ ETT، والـ Enteral Feeding صعب لأن فيه Risk عالي للـ Aspiration فلازم TPN."],
))
