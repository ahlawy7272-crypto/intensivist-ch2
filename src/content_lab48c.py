# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="Allen's Test", ico="drop",
    title="Allen's Test",
    key="lab48_allen",
    dc_head="Allen's Test",
    paras=[
        "الصفحة دي فيها رسمين: الـ " + EN("Allen's Test") + " وتقنية السحب الشرياني.",
        "في الرسم (A) اليد مقفولة والكف شاحب (" + EN("clinched blanched palm") + ")، والشرايين مقفولة: " + EN("ulnar artery occluded") + " و " + EN("radial artery occluded") + ".",
        "وفي الرسم (B) الـ " + EN("ulnar artery") + " اتحرر وبقى " + EN("patent") + "، والـ " + EN("radial artery") + " لسه " + EN("occluded") + ".",
        "يعني الاختبار بيتأكد إن الدورة الجانبية من الشريان الزندي كافية لو الشرياني اتقفل.",
    ],
    rows=[
        ("(A)", "clinched blanched palm مع قفل الـ ulnar والـ radial."),
        ("(B)", "الـ ulnar artery اتحرر وبقى patent، والـ radial لسه occluded."),
    ],
    rfl=["في (A) الشريانين مقفولين مع بعض، والكف شاحب.",
         "في (B) الـ ulnar بس هو اللي بيتحرر.",
         "بيفضل الـ radial مقفول لحد آخر الرسم."],
    prec=["اتأكد من فهم المريض للخطوات.",
          "اتبع الرسم بالترتيب.",
          "سجّل نتيجة الاختبار."],
    nurse=[("قبل التسجيل", ["الخطوات.",
                          "لون الكف.",
                          "الشرايين المقفولة."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي تغير في لون الكف."])],
    tips=["Allen's Test: في (A) اليد مقفولة والكف شاحب والشرايين مقفولين، وفي (B) الـ ulnar اتحرر وبقى patent والـ radial لسه مقفول."],
))

CARDS.append(dict(
    tile="تقنية السحب", ico="cog",
    title="Arterial Puncture Technique",
    key="lab48_tech",
    dc_head="Puncture Technique",
    paras=[
        "والرسم التاني اسمه " + EN("Arterial Puncture Technique") + ".",
        "في (A) اليد متسندة على منشفة ملفوفة والرسغ ممدود، والإبرة داخلة.",
        "وفي (B) زاوية الإبرة " + EN("30°–45°") + ".",
        "وفي (C) مقطع بيوضح الـ " + EN("Radial artery") + " والـ " + EN("Radius") + " والـ " + EN("Flexor retinaculum") + ".",
    ],
    rows=[
        ("(A)", "اليد على منشفة ملفوفة والرسغ ممدود والإبرة داخلة."),
        ("(B)", "زاوية الإبرة 30°–45°."),
        ("(C)", "مقطع: Radial artery وRadius وFlexor retinaculum."),
    ],
    rfl=["الرسغ لازم يكون ممدود على منشفة ملفوفة زي (A).",
         "زاوية الإبرة 30–45 درجة، مش أكبر.",
         "المقطع (C) بيبين الشريان جنب العظم والـ flexor retinaculum."],
    prec=["مد الرسغ كويس.",
          "اضبط الزاوية 30–45.",
          "اتأكد من مكان الشريان."],
    nurse=[("قبل التسجيل", ["وضعية الرسغ.",
                          "زاوية الإبرة.",
                          "مكان الشريان."]),
           ("بلّغ", ["الحالة الكاملة.",
                    "أي صعوبة في السحب."])],
    tips=["التقنية: الرسغ ممدود على منشفة ملفوفة، الإبرة بزاوية 30–45 درجة، والمقطع بيوضح الـ radial artery والـ radius والـ flexor retinaculum."],
))
