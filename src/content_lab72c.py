# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="النقطة 1", ico="clip",
    title="الـ Backboard قبل ما تبدأ",
    key="lab72_board",
    dc_head="The backboard",
    paras=[
        "عاوزين نوضح كذا نقطة لو هتشتغل " + EN("CPR (Cardio Pulmonary Resuscitation)") + ".",
        "قبل ما تشتغل مهم جداً جداً إننا نحط الـ " + EN("Backboard") + " تحت المريض.",
        "النقطة دي لها تأثير فعال جداً في الـ " + EN("Chest Compression") + ".",
    ],
    rows=[
        ("قبل ما تبدأ", "حط الـ Backboard تحت المريض."),
        ("أهميته", "تأثير فعال جداً في الـ Chest Compression."),
    ],
    rfl=["الـ backboard تحت المريض قبل الضغطات.",
         "من غيره الضغطات بتبقى أضعف.",
         "خطوة أساسية مش تفصيلة."],
    prec=["اتأكد إن الـ backboard متثبت.",
          "المريض على سطح صلب.",
          "ابدأ الضغطات بعد كدا."],
    nurse=[("قبل الضغطات", ["الـ backboard.",
                          "ثباته تحت المريض.",
                          "السطح صلب."]),
           ("بلّغ", ["أي مشكلة في التثبيت.",
                    "أي تأخير في التركيب."])],
    tips=["أول حاجة في الـ CPR: حط الـ backboard تحت المريض، لأن له تأثير فعال جداً في الـ chest compression."],
))

CARDS.append(dict(
    tile="النقطة 2", ico="chart",
    title="الـ Posture وقت الـ Chest Compression",
    key="lab72_posture",
    dc_head="Your posture",
    paras=[
        "وأنت شغال " + EN("Chest Compression") + " مهم جداً الـ " + EN("Posture") + " بتاعك.",
        "بمعنى الـ " + EN("Elbow") + " بتاعك " + EN("Extended") + " مش " + EN("Flexed") + ".",
        "والـ " + EN("Waist") + " بتاعك هو اللي بيتحرك، مش الـ " + EN("Shoulders") + ".",
    ],
    rows=[
        ("وضع الكوع (Elbow)", "Extended مش Flexed."),
        ("اللي بيتحرك", "الـ Waist."),
        ("اللي ميتحركش", "الـ Shoulders."),
    ],
    rfl=["الكوع مفرود (extended) مش مثني.",
         "الحركة من الـ waist.",
         "الـ shoulders ثابتة."],
    prec=["قف على ارتفاع مناسب.",
          "متثنيش الكوع.",
          "خلي الضغط من وزن جسمك."],
    nurse=[("وقت الضغطات", ["وضع الكوع.",
                          "حركة الـ waist.",
                          "ثبات الـ shoulders."]),
           ("بلّغ", ["أي تعب أو إجهاد.",
                    "أي ضغطات ضعيفة."])],
    tips=["وقت الـ chest compression: الكوع extended مش flexed، والحركة من الـ waist مش من الـ shoulders."],
))

CARDS.append(dict(
    tile="النقطة 3", ico="monitor",
    title="الأدوية في الـ CPR",
    key="lab72_drugs",
    dc_head="The drugs",
    paras=[
        "لازم تكون فاهم إننا بنعطي " + EN("Adrenaline") + " بعد " + EN("2 Cycles") + "، ويبقى أمبول كل 3 – 5 دقائق.",
        "على أمل إن المريض بتاعك يقلب ب " + EN("VF or Vtach") + " اللي هما " + EN("Shockable Rhythm") + "، فنعطي الـ " + EN("Shock") + " بتاعتنا ويروح مرة تانية.",
        "ولازم تكون فاهم إننا بنعطي " + EN("Sodium Bicarbonate") + " لأن سبب الـ " + EN("Arrest") + " هو الـ " + EN("Acidosis") + " أو الـ " + EN("Acidemia") + "، وبالتالي أنا بعطي بيكارب عشان أعدل الحامضية دي.",
        "بالنسبة للـ " + EN("Atropine") + " خلاص أحدث الـ " + EN("Guidelines") + " مش بتستخدمه في حالات الـ " + EN("Arrest") + ".",
    ],
    rows=[
        ("Adrenaline", "بعد 2 Cycles، أمبول كل 3 – 5 دقائق."),
        ("الهدف", "المريض يقلب ب VF or Vtach (Shockable Rhythm) فنعطي Shock."),
        ("Sodium Bicarbonate", "لأن سبب الـ Arrest هو Acidosis أو Acidemia."),
        ("Atropine", "أحدث الـ Guidelines مش بتستخدمه في الـ Arrest."),
    ],
    flag=[
        "الكتاب بيقول إننا بنعطي الـ Sodium Bicarbonate لأن سبب الـ Arrest هو الـ Acidosis، لكن الـ AHA Guidelines 2020 مش بتوصي بالبيكاربونات الروتينية في الـ Cardiac Arrest، والاستخدام الروتيني تصنيفه class III. البيكاربونات محجوزة لحالات معينة: الـ hyperkalemia، والـ severe metabolic acidosis، والـ tricyclic antidepressant overdose، وممكن تُعتبر في الـ arrest المطوّل (أكتر من 10 دقائق) وبشرط وجود تهوية كويسة.",
    ],
    flag_src="المصدر: Merck Manual Professional — CPR in Adults، وAHA/ACLS 2020 (class III للاستخدام الروتيني)",
    rfl=["Adrenaline بعد 2 cycles وكل 3–5 دقائق.",
         "VF وVtach هما الـ shockable rhythms.",
         "الـ Atropine اتشال من الـ arrest في أحدث الـ guidelines."],
    prec=["اتأكد من الجرعة والتوقيت.",
          "راجع الـ rhythm قبل الـ shock.",
          "سجّل كل دوا ووقته."],
    nurse=[("وقت الـ CPR", ["توقيت الـ adrenaline.",
                          "نوع الـ rhythm.",
                          "الأدوية المعطاة."]),
           ("بلّغ", ["أي تأخير في الدوا.",
                    "أي تغير في الـ rhythm."])],
    tips=["Adrenaline بعد 2 cycles وأمبول كل 3–5 دقائق على أمل إنه يقلب VF or Vtach (shockable) فنعطي shock، والـ sodium bicarbonate لأن السبب acidosis أو acidemia، والـ atropine مش مستخدم في الـ arrest في أحدث الـ guidelines."],
))

CARDS.append(dict(
    tile="النقطة 4", ico="warn",
    title="حالات الـ No CPR والـ DNR",
    key="lab72_dnr",
    dc_head="No CPR / DNR",
    paras=[
        "حالات الـ " + EN("No CPR") + " زي مثلاً حالة الـ " + EN("GCS") + " بتاعها 3 لمدة 5 أيام.",
        "الحالات دي مش بنشتغل عليها، ولكن " + EN("we just leave him die in peace") + ".",
        "وهتلاقينا بنبتدي نقلل الـ " + EN("Antibiotics") + " العالية زي الميرونام والتينام، ونعطي أدوية أرخص شوية عشان نقلل الـ " + EN("Cost") + " على أهل المريض.",
        "وينكتب عليه (" + EN("DNR") + ").",
    ],
    rows=[
        ("مثال على No CPR", "GCS 3 لمدة 5 أيام."),
        ("التعامل", "we just leave him die in peace."),
        ("الأدوية", "نقلل الـ Antibiotics العالية زي الميرونام والتينام ونعطي أدوية أرخص."),
        ("السبب", "تقليل الـ Cost على أهل المريض."),
        ("التوثيق", "ينكتب عليه (DNR)."),
    ],
    rfl=["حالات الـ No CPR مش بنشتغل عليها.",
         "بنقلل الـ antibiotics الغالية.",
         "لازم ينكتب (DNR) على الملف."],
    prec=["اتأكد من قرار الـ No CPR.",
          "اتأكد من توثيق الـ DNR.",
          "اتكلم مع الأهل باحترام."],
    nurse=[("قبل القرار", ["حالة الـ GCS.",
                        "قرار الـ No CPR.",
                        "توثيق الـ DNR."]),
           ("بلّغ", ["أي قرار غير موثّق.",
                    "أي تغير في حالة المريض."])],
    tips=["حالات الـ No CPR زي GCS 3 لمدة 5 أيام مش بنشتغل عليها وwe just leave him die in peace، وبنقلل الـ antibiotics العالية زي الميرونام والتينام ونعطي أدوية أرخص لتقليل الـ cost على الأهل، وينكتب عليه DNR."],
))

CARDS.append(dict(
    tile="اقتباس", ico="clip",
    title="اقتباس في آخر الصفحة",
    key="lab72_quote",
    dc_head="Quote",
    paras=[
        "In the successful resuscitation of the arrested patient, you have achieved your greatest victory.",
    ],
    rows=[
        ("القائل", "M.H.Eid."),
        ("المعنى", "لما تنجح في إنعاش مريض قلبه وقف، تكون حققت أعظم انتصار."),
    ],
))
