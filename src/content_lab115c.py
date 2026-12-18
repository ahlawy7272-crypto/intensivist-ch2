# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="1", ico="chart",
    title="الفكرة: 24-Hour Schedule",
    tile_label="الفكرة",
    key="lab115_idea",
    dc_head="Patients Position in the Bed",
    paras=[
        "المواضيع دي من أهم المواضيع الموجودة عندنا في الـ " + EN("ICU") + "، وللأسف الشديد الـ " + EN("staff") + " بتاعنا بيهمُل الموضوع دا.",
        "عشان نتجنب حدوث الـ " + EN("Bed Sores") + " يجب وضع " + EN("24 – Hour schedule for positioning."),
    ],
    rows=[
        ("المشكلة", EN("staff") + " بيهمُل الموضوع."),
        ("الحل", EN("24 – Hour schedule for positioning.")),
        ("الهدف", "تجنّب حدوث الـ " + EN("Bed Sores.")),
    ],
    rfl=["الموضوع مهم في الـ ICU.",
         "لازم جدول 24 ساعة للوضعيات.",
         "عشان نتجنب قرح الضغط."],
    prec=["اتأكد من وجود جدول.",
          "اتأكد من التطبيق.",
          "اتأكد من التوثيق."],
    nurse=[("كل شيفت", ["الجدول.",
                    "التطبيق.",
                    "التوثيق."]),
           ("بلّغ", ["أي إهمال في الجدول."])],
    tips=["لازم 24-Hour schedule for positioning عشان نتجنب الـ Bed Sores، والموضوع ده من أهم حاجات الـ ICU والـ staff بتهمله."],
))

CARDS.append(dict(
    tile="2", ico="bed",
    title="وضعية الاستلقاء (1) Supine",
    tile_label="Supine",
    key="lab115_supine",
    dc_head="(1) Supine position",
    paras=[
        EN("Supine") + ": " + EN("Back lying position with head and shoulder slightly elevated") + " — المريض نايم على ضهره ورأسه وذراعه مرتفعين قليلًا عن مستوى الظهر.",
        "و" + EN("Promote comfort especially for head and shoulder."),
        "وأي مريض عامل " + EN("Abdominal Surgery") + " دا أفضل وضع له، لأنه بيعملي " + EN("Relaxation of Abdominal Muscles."),
    ],
    rows=[
        ("الوضع", "نايم على الضهر، والرأس والكتف مرتفعين قليلًا."),
        ("الميزة", "راحة للرأس والكتف."),
        ("أفضل وضع لـ", EN("Abdominal Surgery") + " — " + EN("Relaxation of Abdominal Muscles.")),
    ],
    figs=[("/workspace/site/src/img/pos306_supine.jpg", "ص 306 — وضعية الـ Supine")],
    rfl=["على الضهر والرأس مرتفع قليلًا.",
         "أفضل وضع لجراحة البطن.",
         "بيعمل ارتخاء لعضلات البطن."],
    prec=["اتأكد من رفع الرأس.",
          "اتأكد من الراحة.",
          "اتأكد من وضع الوسادات."],
    nurse=[("كل وردية", ["رفع الرأس.",
                     "الوسادات.",
                     "الراحة."]),
           ("بلّغ", ["أي عدم راحة."])],
    tips=["Supine: نايم على ضهره ورأسه وكتفه مرتفعين قليلًا، وده أفضل وضع لمريض جراحة البطن لأنه بيعمل Relaxation of Abdominal Muscles."],
))

CARDS.append(dict(
    tile="3", ico="monitor",
    title="Supine في OSA",
    tile_label="OSA",
    key="lab115_osa",
    dc_head="OSA — ممنوع Supine",
    paras=[
        "مرضى الـ " + EN("Obstructive Sleep Apnea (OSA)") + " ممنوع إنهم يناموا في الوضع دا، لأنه بيزود فرصة حدوث الـ " + EN("Apnea."),
        "والسبب: الـ " + EN("Airway Position") + " بيقلل الـ " + EN("Lung Volume") + "، ونتيجة ضعف الـ " + EN("Respiratory Muscles") + " عندهم الرئة مش بتقدر إنها تعمل " + EN("Dilate Enough") + " عشان تعمل " + EN("Compensation") + " للـ " + EN("Airway Collapse."),
        "ومن عيوبه كمان إنه " + EN("Does Not Allow The Lung to Inflate Completely") + "، وبالتالي فهو بيساعد على إن الـ " + EN("Secretions") + " تتراكم داخل الـ " + EN("Lung."),
    ],
    rows=[
        (EN("OSA"), "ممنوع النوم Supine."),
        ("السبب", EN("Airway Position") + " بيقلل الـ " + EN("Lung Volume") + "، وضعف الـ " + EN("Respiratory Muscles") + " بيمنع الـ " + EN("Compensation") + " للـ " + EN("Airway Collapse.")),
        ("عيب تاني", "الرئة مش بتتمدد كامل، فالـ " + EN("Secretions") + " بتتراكم."),
    ],
    rfl=["مرضى OSA ممنوع Supine.",
         "بيقلل الـ Lung Volume.",
         "الرئة مش بتتمدد كامل فالـ secretions بتتراكم."],
    prec=["اتأكد من تشخيص الـ OSA.",
          "اتأكد من الوضعية.",
          "اتأكد من الإفرازات."],
    nurse=[("كل وردية", ["تشخيص OSA.",
                     "الوضعية.",
                     "الإفرازات."]),
           ("بلّغ", ["أي انقطاع نفس."])],
    tips=["في مرضى الـ OSA الوضعية Supine ممنوعة: بتقلل الـ Lung Volume، وضعف الـ Respiratory Muscles بيمنع الـ Compensation للـ Airway Collapse، وكمان الرئة مش بتتمدد كامل فالـ Secretions بتتراكم."],
))

CARDS.append(dict(
    tile="4", ico="vial",
    title="ممنوعات Supine التانية",
    tile_label="ممنوعات Supine",
    key="lab115_contra",
    dc_head="Supine — ممنوع في",
    paras=[
        "طبعًا أي مريض عنده " + EN("Elevated Intracranial Pressure") + " أو عنده " + EN("Pulmonary Edema") + " أو خارج من " + EN("Cardiac Surgery") + " ممنوع ينام " + EN("Supine."),
    ],
    rows=[
        (EN("Elevated Intracranial Pressure"), "ممنوع Supine."),
        (EN("Pulmonary Edema"), "ممنوع Supine."),
        (EN("Post Cardiac Surgery"), "ممنوع Supine."),
    ],
    rfl=["ضغط المخ المرتفع.",
         "Pulmonary Edema.",
         "بعد جراحة القلب."],
    prec=["اتأكد من التشخيص.",
          "اتأكد من الوضعية.",
          "اتأكد من الأعراض."],
    nurse=[("كل وردية", ["التشخيص.",
                     "الوضعية.",
                     "الأعراض."]),
           ("بلّغ", ["أي تدهور في التنفس."])],
    tips=["Supine ممنوع في: Elevated Intracranial Pressure، Pulmonary Edema، وبعد Cardiac Surgery."],
))
