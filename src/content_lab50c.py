# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="تعريف", ico="clip",
    title="القسطرة الشريانية والـ IBP",
    key="lab50_def",
    dc_head="Definition",
    paras=[
        "الصفحة دي مقدمة إجراء تركيب قسطرة شريانية (" + EN("Arterial Catheter Insertion Procedure") + ").",
        "القسطرة الشريانية بنعرف منها الـ " + EN("Invasive Blood Pressure (IBP)") + "، يعني ضغط الدم المقاس بشكل مباشر من جوه الشريان.",
    ],
    hw=["طبعاً الـ " + EN("Arterial Catheter") + " غنية عن التعريف.",
        "وبنعرف منها الـ " + EN("Invasive Blood Pressure (IBP)") + "."],
    rows=[
        ("Arterial Catheter", "قسطرة بتتحط جوه الشريان."),
        ("IBP", "Invasive Blood Pressure، ضغط الدم المباشر."),
    ],
    rfl=["الـ IBP مش زي قياس الضغط العادي بالـ cuff.",
         "القراية بتيجي من جوه الشريان مباشرة.",
         "لازم تعرف الفرق قبل ما تشتغل على الـ line."],
    prec=["اتأكد من نوع القسطرة.",
          "اتعامل مع الـ line بحرص.",
          "سجّل القرايات."],
    nurse=[("قبل التسجيل", ["نوع القسطرة.",
                          "القراية.",
                          "وقت التركيب."]),
           ("بلّغ", ["أي تغير في القراية.",
                    "أي مشكلة في الـ line."])],
    tips=["القسطرة الشريانية بتدينا الـ Invasive Blood Pressure، يعني ضغط مقاس مباشرة من جوه الشريان."],
))

CARDS.append(dict(
    tile="Indications", ico="chart",
    title="دواعي الاستخدام (Indications)",
    key="lab50_ind",
    dc_head="Indications",
    flag=[
        "الكتاب مكتوب فيه " + EN("in ability to use direct BP monitoring") + " والمقصود " + EN("inability") + "، يعني عدم القدرة على القياس غير المباشر في حالات زي السمنة المفرطة أو الحروق الشديدة في الأطراف.",
    ],
    flag_src="الكتاب ص 241 — البند التاني في Indications",
    paras=[
        "الصفحة بتعدد 3 دواعي:",
        "الأول: متابعة ضغط الدم المباشر المستمر (" + EN("Continuous direct BP monitoring") + ")، وهي أدق من قراية الـ " + EN("sphygmomanometer") + ".",
        "التاني: عدم القدرة على استخدام القياس غير المباشر، زي السمنة المفرطة (" + EN("Morbid obesity") + ") أو الحروق الشديدة في الأطراف (" + EN("sever extremity burn") + ").",
        "التالت: سحب دم شرياني بشكل متكرر (" + EN("Frequent arterial blood sampling") + ").",
    ],
    rows=[
        ("1", "Continuous direct BP monitoring، أدق من sphygmomanometer."),
        ("2", "عدم القدرة على القياس غير المباشر: Morbid obesity أو حروق شديدة في الأطراف."),
        ("3", "Frequent arterial blood sampling."),
    ],
    rfl=["المريض اللي محتاج متابعة ضغط مستمر.",
         "السمنة المفرطة أو الحروق الشديدة في الأطراف.",
         "سحب دم شرياني متكرر."],
    prec=["حدد الداعي قبل التركيب.",
          "راجع حالة الجلد في مكان التركيب.",
          "اتأكد من الحاجة للسحب المتكرر."],
    nurse=[("قبل التسجيل", ["الداعي.",
                          "حالة المريض.",
                          "مكان التركيب."]),
           ("بلّغ", ["أي تغير في الضغط.",
                    "أي مشكلة في مكان التركيب."])],
    tips=["الدواعي: متابعة ضغط مباشر مستمر (أدق من الـ sphygmomanometer)، أو عدم القدرة على القياس غير المباشر زي السمنة المفرطة والحروق الشديدة، أو سحب دم شرياني متكرر."],
))

CARDS.append(dict(
    tile="مكونات الدورة", ico="cog",
    title="مكونات الـ arterial line من الرسم",
    key="lab50_setup",
    dc_head="The setup",
    paras=[
        "والرسم بيوضح الدورة كاملة:",
        "بيبدأ بـ " + EN("Pressure bag") + " اللي بيدفع المحلول، وبعده " + EN("Pressure transducer & automatic flushing system") + ".",
        "ومن الـ transducer بيمشي الـ " + EN("Saline filled non-compressible tubing") + " لحد الـ " + EN("Arterial line") + " في الرسغ.",
        "والقراية بتظهر على الشاشة (" + EN("monitor") + ") على شكل موجة.",
    ],
    hw=["اللى يهمنا أكتر هو هنتصرف إزاي لو حصل انك لقيت القراءة بتاعتها أصبحت " + EN("Dampened") + "."],
    rows=[
        ("Pressure bag", "كيس الضغط اللي بيدفع المحلول."),
        ("Pressure transducer & automatic flushing system", "بيحوّل الضغط لإشارة وبيغسل الـ line أوتوماتيك."),
        ("Saline filled non-compressible tubing", "أنبوبة مليانة سالين ومش قابلة للانضغاط."),
        ("Arterial line", "القسطرة اللي جوه الشريان في الرسغ."),
    ],
    rfl=["كيس الضغط لازم يكون مظبوط.",
         "الأنبوبة لازم تكون non-compressible.",
         "الموجة على الشاشة هي اللي بتوريك القراية."],
    prec=["اتأكد إن الأنبوبة مليانة سالين.",
          "راجع كيس الضغط.",
          "راقب الموجة على الشاشة."],
    nurse=[("قبل التسجيل", ["كيس الضغط.",
                          "الأنبوبة.",
                          "الموجة."]),
           ("بلّغ", ["أي تسريب.",
                    "أي تغير في شكل الموجة."])],
    tips=["الدورة من الرسم: pressure bag ثم pressure transducer & automatic flushing system، وبعدها saline filled non-compressible tubing لحد الـ arterial line، والقراية على الشاشة."],
))
