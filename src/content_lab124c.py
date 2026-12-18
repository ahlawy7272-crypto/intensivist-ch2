# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="eye",
    title="خطوة الـ Inspection",
    tile_label="Inspection",
    key="lab124_insp",
    dc_head="Diagnosis of death — Inspection",
    paras=[
        "أول خطوة في تشخيص الوفاة هي الـ " + EN("Inspection") + ": " + EN("NO spontaneous body movement."),
        "و" + EN("NO respiratory movements for at least 1 min") + " — يعني عدم وجود أي حركة في الصدر تدل على التنفس، ولا حركة في أي جزء من أجزاء الجسم.",
    ],
    rows=[
        ("الحركة", EN("NO spontaneous body movement.")),
        ("التنفس", EN("NO respiratory movements") + " لمدة " + EN("at least 1 min.")),
    ],
    rfl=["مفيش حركة تلقائية.",
         "مفيش حركة تنفس.",
         "لمدة دقيقة على الأقل."],
    prec=["اتأكد من الحركة.",
          "اتأكد من التنفس.",
          "اتأكد من المدة."],
    nurse=[("وقت الفحص", ["الحركة.",
                      "التنفس.",
                      "المدة."]),
           ("بلّغ", ["أي شك."])],
    tips=["Inspection في تشخيص الوفاة: NO spontaneous body movement و NO respiratory movements for at least 1 min."],
    flag=["الكتاب بيقول دقيقة واحدة، لكن الكود الحالي لتشخيص الوفاة بيعتمد على " + EN("5 minutes") + " متصلة من غياب التنفس ودوران الدم قبل ما تتأكد الوفاة، وده اللي بيتطبق في الـ " + EN("CPR") + " والـ " + EN("Organ donation") + ". لو فيه أي شك، ابدأ الـ " + EN("CPR") + " فورًا."],
    flag_src="Academy of Medical Royal Colleges — A Code of Practice for the Diagnosis and Confirmation of Death (2008): 5 دقايق غياب متصل للتنفس ودوران الدم؛ والـ Resuscitation Council UK بتوصي بنفس المدة.",
))

CARDS.append(dict(
    tile="2", ico="pulse",
    title="خطوة الـ Palpation",
    tile_label="Palpation",
    key="lab124_palp",
    dc_head="Palpation",
    paras=[
        "وبعدين الـ " + EN("Palpation") + ": " + EN("NO carotid pulse for at least 1 min") + " — عدم وجود نبض في شريان الرقبة.",
    ],
    rows=[
        ("الفحص", EN("Palpation.")),
        ("المكان", "شريان الرقبة (" + EN("carotid") + ")."),
        ("النتيجة", EN("NO carotid pulse") + " لمدة " + EN("at least 1 min.")),
    ],
    rfl=["مفيش نبض في الرقبة.",
         "لمدة دقيقة على الأقل.",
         "بعد الـ Inspection."],
    prec=["اتأكد من مكان النبض.",
          "اتأكد من المدة.",
          "اتأكد من الـ BP."],
    nurse=[("وقت الفحص", ["مكان النبض.",
                      "المدة.",
                      "BP."]),
           ("بلّغ", ["أي شك."])],
    tips=["Palpation: NO carotid pulse for at least 1 min، يعني مفيش نبض في شريان الرقبة."],
))

CARDS.append(dict(
    tile="3", ico="stetho",
    title="خطوة الـ Auscultation",
    tile_label="Auscultation",
    key="lab124_ausc",
    dc_head="Auscultation",
    paras=[
        "وكمان الـ " + EN("Auscultation") + ": " + EN("NO heart beat over pericardium for at least 1 min."),
        "و" + EN("NO breath sounds over chest or trachea for at least 1 min") + " — عدم وجود صوت ضربات القلب ولا التنفس.",
    ],
    rows=[
        ("القلب", EN("NO heart beat over pericardium") + " لمدة " + EN("at least 1 min.")),
        ("التنفس", EN("NO breath sounds over chest or trachea") + " لمدة " + EN("at least 1 min.")),
    ],
    rfl=["مفيش صوت قلب.",
         "مفيش صوت تنفس.",
         "على الصدر والـ trachea."],
    prec=["اتأكد من الـ Stethoscope.",
          "اتأكد من مكان السماع.",
          "اتأكد من الهدوء."],
    nurse=[("وقت الفحص", ["Stethoscope.",
                      "مكان السماع.",
                      "الهدوء."]),
           ("بلّغ", ["أي شك."])],
    tips=["Auscultation: NO heart beat over pericardium for at least 1 min و NO breath sounds over chest or trachea for at least 1 min."],
))

CARDS.append(dict(
    tile="4", ico="eye",
    title="العين والقرنية",
    tile_label="العين",
    key="lab124_eye",
    dc_head="Eye",
    paras=[
        "وبعدين الـ " + EN("Eye") + ": " + EN("Dilated fixed pupils") + " — اتساع حدقة العين ولا تستجيب للضوء بالـ " + EN("Torch."),
        "و" + EN("NO corneal reflex") + " — عند تمرير قطعة قطن على الـ " + EN("cornea") + " لا يحدث " + EN("reflex closure of eyelid."),
        "و" + EN("NO corneal luster") + " — غياب لمعان القرنية، وقد يحدث عتامة بيضاء في بعض أجزائها.",
    ],
    rows=[
        ("الحدقة", EN("Dilated fixed pupils") + " — مش بتستجيب للضوء."),
        ("reflex", EN("NO corneal reflex") + " — مفيش قفل للجفن."),
        ("اللمعان", EN("NO corneal luster") + " — عتامة بيضاء."),
    ],
    rfl=["حدقة متسعة وثابتة.",
         "مفيش corneal reflex.",
         "مفيش لمعان للقرنية."],
    prec=["اتأكد بالـ Torch.",
          "اتأكد من القطن.",
          "اتأكد من العينين."],
    nurse=[("وقت الفحص", ["Torch.",
                      "قطعة القطن.",
                      "العينين."]),
           ("بلّغ", ["أي شك."])],
    tips=["Eye في تشخيص الوفاة: Dilated fixed pupils (مش بتستجيب للضوء)، و NO corneal reflex، و NO corneal luster."],
))

CARDS.append(dict(
    tile="5", ico="ear",
    title="فحص الـ Vestibulo-ocular reflex",
    tile_label="Vestibulo-ocular",
    key="lab124_vo",
    dc_head="NO vestibule-ocular reflex",
    paras=[
        "و" + EN("NO vestibule-ocular reflex") + " — عند تحريك رأس الشخص يمينًا ويسارًا لا تحدث ثبات في الـ " + EN("eyeball") + " في الطرف الطبيعي، وتتحرك العين للجانب.",
    ],
    rows=[
        ("الفحص", EN("NO vestibule-ocular reflex.")),
        ("الطريقة", "تحريك الرأس يمينًا ويسارًا."),
        ("النتيجة", "مفيش ثبات للـ " + EN("eyeball") + "، والعين بتتحرك للجانب."),
    ],
    rfl=["حرّك الرأس يمين وشمال.",
         "العين مش ثابتة.",
         "بتتحرك للجانب."],
    prec=["اتأكد من حركة الرأس.",
          "اتأكد من العين.",
          "اتأكد من الـ Cervical spine."],
    nurse=[("وقت الفحص", ["حركة الرأس.",
                      "العين.",
                      "Cervical spine."]),
           ("بلّغ", ["أي شك."])],
    tips=["NO vestibule-ocular reflex: عند تحريك الرأس يمينًا ويسارًا مفيش ثبات في الـ eyeball في الطرف الطبيعي، والعين بتتحرك للجانب."],
))

CARDS.append(dict(
    tile="6", ico="alert",
    title="لو مش متأكد: ابدأ CPR",
    tile_label="لو شكيت",
    key="lab124_cpr",
    dc_head="If unconfirmed",
    paras=[
        "و" + EN("If Diagnosis of death is unconfirmed: start CPR") + " — لو شكيت أثناء الفحص إن الشخص لسه حي، ابدأ الإنعاش الفوري.",
    ],
    rows=[
        ("لو مش متأكد", EN("start CPR.")),
        ("إمتى؟", "لو شكيت أثناء الفحص إنه لسه حي."),
    ],
    rfl=["أي شك = ابدأ CPR.",
         "فورًا.",
         "مش تستنى."],
    prec=["اتأكد من الوعي.",
          "اتأكد من التنفس.",
          "اتأكد من النبض."],
    nurse=[("وقت الفحص", ["الوعي.",
                      "التنفس.",
                      "النبض."]),
           ("بلّغ", ["أي شك فورًا."])],
    tips=["لو الـ Diagnosis of death مش مؤكد، ابدأ الـ CPR فورًا: أي شك أثناء الفحص إن الشخص لسه حي يعني إنعاش فوري."],
))
