# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="scale",
    title="الأوزان والأحجام",
    tile_label="أوزان وأحجام",
    key="lab125_wt",
    dc_head="Units and conversions",
    paras=[
        "تحويلات الأوزان والأحجام اللي بنحتاجها في الـ " + EN("ICU") + ":",
    ],
    rows=[
        ("1 grain", EN("60 mg")),
        ("1 ounce", EN("30 mg")),
        ("1 pint", EN("500 ml")),
        ("1 quart", EN("947 ml")),
        ("1 teaspoonful", EN("5 ml")),
        ("1 tablespoonful", EN("15 ml")),
        ("1 teacupful", EN("120 ml")),
    ],
    rfl=["1 grain = 60 mg.",
         "1 pint = 500 ml.",
         "1 teaspoon = 5 ml.",
         "1 tablespoon = 15 ml."],
    prec=["اتأكد من الوحدة.",
          "اتأكد من الجرعة.",
          "اتأكد من التحويل."],
    nurse=[("وقت الحساب", ["الوحدة.",
                      "الجرعة.",
                      "التحويل."]),
           ("بلّغ", ["أي جرعة غير منطقية."])],
    tips=["تحويلات: 1 grain = 60 mg، 1 pint = 500 ml، 1 quart = 947 ml، 1 teaspoonful = 5 ml، 1 tablespoonful = 15 ml، 1 teacupful = 120 ml."],
    flag=["في الكتاب مكتوب " + EN("1 ounce = 30 mg") + "، وده غلط في الوحدة: الأونصة وحدة حجم/وزن وبتساوي " + EN("30 ml") + " (أو حوالي " + EN("28.35 g") + " لو بالوزن)، مش " + EN("30 mg") + ". خد بالك وإنت بتحوّل."],
    flag_src="تحويلات الوحدات القياسية: 1 fluid ounce = 29.57 ml (بيتقرب لـ 30 ml)، و1 ounce (weight) = 28.35 g.",
))

CARDS.append(dict(
    tile="2", ico="chart",
    title="الوحدات المترية والحرارة",
    tile_label="وحدات وحرارة",
    key="lab125_metric",
    dc_head="Metric & temperature",
    paras=[
        "والوحدات المترية وتحويلات الحرارة:",
    ],
    rows=[
        ("1 gram", EN("1000 mg")),
        ("1 mg", EN("1000 mcg (μg)")),
        ("1 mcg (μg)", EN("1000 ng")),
        ("Celsius", EN("°C = 5/9 (°F – 32)")),
        ("Fahrenheit", EN("°F = (9/5 °C) + 32")),
        ("37 °C", EN("98.6 °F")),
    ],
    rfl=["1 جرام = 1000 مجم.",
         "1 مجم = 1000 ميكروجرام.",
         "1 ميكروجرام = 1000 نانوجرام.",
         "37 مئوي = 98.6 فهرنهايت."],
    prec=["اتأكد من الوحدة.",
          "اتأكد من المعادلة.",
          "اتأكد من القراءة."],
    nurse=[("وقت الحساب", ["الوحدة.",
                      "المعادلة.",
                      "القراءة."]),
           ("بلّغ", ["أي قراءة غير منطقية."])],
    tips=["1 gram = 1000 mg، و1 mg = 1000 mcg، و1 mcg = 1000 ng. وتحويل الحرارة: °C = 5/9 (°F – 32) و °F = (9/5 °C) + 32، و37 °C = 98.6 °F."],
))
