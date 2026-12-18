# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="الشكل الأول", ico="drop",
    title="الضوء والامتصاص والـ Photo Detector",
    key="lab61_fig1",
    dc_head="Light & absorption",
    paras=[
        "الشكل الأول بيوضح الـ 2 " + EN("Lights Emitting Diode") + " وهي مصدر الضوء، والضوء بيطلع منها.",
        "والضوء بيعدي في الأنسجة، وبيحصله " + EN("absorption") + " عن طريق الـ " + EN("Hemoglobin") + ".",
        "والـ " + EN("Photo Detector") + " هو اللي بيحسب كمية الضوء اللي امتصها الدم.",
    ],
    rows=[
        ("2 Lights Emitting Diode", "مصدر الضوء."),
        ("absorption", "بيحصل عن طريق الهيموجلوبين."),
        ("Photo Detector", "بيحسب كمية الضوء اللي امتصها الدم."),
    ],
    rfl=["الضوء لازم يعدي في الأنسجة.",
         "الامتصاص بيحصل في الهيموجلوبين.",
         "الـ photo detector هو اللي بيقرأ."],
    prec=["اتأكد إن الـ LEDs شغالة.",
          "ثبّت الإصبع صح.",
          "راجع القراية."],
    nurse=[("قبل التسجيل", ["وضع الإصبع.",
                          "القراية.",
                          "شكل الموجة."]),
           ("بلّغ", ["أي قراية مش منطقية.",
                    "أي مشكلة في الـ probe."])],
    tips=["الشكل: الضوء بيطلع من الـ 2 LEDs، وبيتمتص في الهيموجلوبين، والـ photo detector بيحسب كمية الضوء الممتصة."],
))

CARDS.append(dict(
    tile="الشكل التاني", ico="cog",
    title="الـ Probe على الصباع",
    key="lab61_fig2",
    dc_head="The probe on the finger",
    paras=[
        "والشكل التاني بيوضح الـ " + EN("Probe") + " على الصباع (" + EN("Finger") + ").",
        "بيتحط الـ " + EN("Light Emitting Diode") + " في ناحية، والـ " + EN("Photodetector") + " في الناحية التانية، والصباع بينهم.",
        "والاتنين جوه الـ " + EN("Probe Body") + ".",
    ],
    rows=[
        ("Finger", "الصباع بيتحط بين الـ LED والـ detector."),
        ("Light Emitting Diode", "في ناحية من الـ probe."),
        ("Photodetector", "في الناحية التانية."),
        ("Probe Body", "الشكل اللي شايل الاتنين."),
    ],
    rfl=["الصباع لازم يكون بين الـ LED والـ detector.",
         "لو الـ probe مش متثبت القراية بتتأثر.",
         "الـ probe body شايل الاتنين."],
    prec=["حط الصباع جوه الـ probe.",
          "ثبّت الـ probe.",
          "اتأكد من القراية."],
    nurse=[("قبل التسجيل", ["مكان الصباع.",
                          "ثبات الـ probe.",
                          "القراية."]),
           ("بلّغ", ["أي قراية متغيرة.",
                    "أي مشكلة في التثبيت."])],
    tips=["الشكل التاني: الصباع بين الـ LED والـ photodetector، والاتنين جوه الـ probe body."],
))
