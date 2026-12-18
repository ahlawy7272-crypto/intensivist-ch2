# -*- coding: utf-8 -*-
EN = lambda s: f'<span class="en">{s}</span>'
CARDS = []

CARDS.append(dict(
    tile="النقطة 3", ico="clip",
    title="أماكن الـ Limb Leads بالألوان",
    key="lab69_colors",
    dc_head="Limb leads by colour",
    paras=[
        "النقطة التالتة: أماكن الـ " + EN("Limb leads") + ".",
        "طبعاً معروفة بالألوان لأن الألوان دي ثابتة في العالم كله.",
        EN("Green") + " = " + EN("Left leg") + ".",
        EN("Yellow") + " = " + EN("Left arm") + ".",
        EN("Red") + " = " + EN("Right arm") + ".",
        EN("Black") + " = " + EN("Right leg") + ".",
    ],
    rows=[
        ("Green", "Left leg."),
        ("Yellow", "Left arm."),
        ("Red", "Right arm."),
        ("Black", "Right leg."),
    ],
    flag=[
        "الكتاب بيقول إن ألوان الـ limb leads ثابتة في العالم كله، لكن فيه نظامين مختلفين للألوان. النظام اللي الكتاب بيشرحه هو نظام IEC: أحمر للـ right arm، أصفر للـ left arm، أخضر للـ left leg، أسود للـ right leg. وفيه نظام تاني هو American Heart Association (AHA): أبيض للـ right arm، أسود للـ left arm، أحمر للـ left leg، أخضر للـ right leg. فاللي بيشتغل بنظام AHA هيشوف ألوان مختلفة عن اللي في الكتاب.",
    ],
    flag_src="المصدر: My-EKG — EKG Electrode Color Coding (IEC و AHA)، en.my-ekg.com",
    rfl=["كل لون ليه طرف ثابت.",
         "الأحمر للـ right arm.",
         "الأسود للـ right leg."],
    prec=["راجع اللون قبل اللزق.",
          "اتأكد من الطرف الصح.",
          "راجع التسجيل بعد التوصيل."],
    nurse=[("قبل التسجيل", ["لون كل سلك.",
                          "الطرف اللي عليه.",
                          "ثبات الإلكترود."]),
           ("بلّغ", ["أي سلك في مكان غلط.",
                    "أي تسجيل مش واضح."])],
    tips=["Limb leads بالألوان: Green = left leg، Yellow = left arm، Red = right arm، Black = right leg."],
))

CARDS.append(dict(
    tile="التبديل", ico="warn",
    title="تبديل الألوان: إيه اللي ينفع وإيه اللي مينفعش",
    key="lab69_swap",
    dc_head="Swapping colours",
    paras=[
        "ممكن تبدل الأسود مع الأحمر؟ آه عادي، مفيش مشكلة ومفيش حاجة هتحصل.",
        "إنما مش ممكن أبداً تبدل الأحمر مع الأصفر.",
        "كدا الـ " + EN("ECG") + " بتاعك هيبقى مقلوب وغلط.",
    ],
    rows=[
        ("الأسود مع الأحمر", "عادي، مفيش مشكلة."),
        ("الأحمر مع الأصفر", "ممنوع تماماً."),
        ("لو بدلتهم", "الـ ECG هيبقى مقلوب وغلط."),
    ],
    rfl=["تبديل الأسود بالأحمر مش بيأثر.",
         "تبديل الأحمر بالأصفر بيفسد التسجيل.",
         "التسجيل المقلوب تسجيل غلط."],
    prec=["راجع ألوان الأسلاك قبل التوصيل.",
          "متخلطش الأحمر بالأصفر.",
          "لو التسجيل غريب راجع التوصيل."],
    nurse=[("قبل التسجيل", ["ألوان الأسلاك.",
                          "إن الأحمر في الـ right arm.",
                          "إن الأصفر في الـ left arm."]),
           ("بلّغ", ["أي تسجيل مقلوب.",
                    "أي سلك في غير مكانه."])],
    tips=["الأسود مع الأحمر عادي، لكن الأحمر مع الأصفر ممنوع لأن الـ ECG هيبقى مقلوب وغلط."],
))

CARDS.append(dict(
    tile="بتر أو جبس", ico="chart",
    title="لو فيه Amputation أو Burn أو جبس",
    key="lab69_amp",
    dc_head="Amputation or burn",
    paras=[
        "طيب لو المريض عامل بتر (" + EN("amputation") + ") أو مثلاً متجبس أو عنده " + EN("Burn") + "، هتحط الـ " + EN("Lead") + " بتاعك فين؟",
        "الإجابة: على أقرب نقطة من الشريان الرئيسي.",
        "قرب الـ " + EN("ankle") + " مش متاح؟ جرب فوق الـ " + EN("knee") + " مباشرة.",
        "طيب لو عامل بتر كامل مثلاً؟ في الحالة دي هتحط إلكترود على الـ " + EN("femoral") + " وتوصل سلك الجهاز بيه وخلاص.",
    ],
    rows=[
        ("القاعدة", "أقرب نقطة من الشريان الرئيسي."),
        ("قرب الـ ankle مش متاح", "جرب فوق الـ knee مباشرة."),
        ("بتر كامل", "إلكترود على الـ femoral وتوصل السلك بيه."),
        ("الهدف", "تسجيل ECG من غير ما تفقد الـ lead."),
    ],
    rfl=["متبطش الإلكترود على الجبس أو الجرح.",
         "دور على أقرب نقطة من الشريان الرئيسي.",
         "البتر الكامل ليه حل: الإلكترود على الـ femoral."],
    prec=["اختار مكان سليم على الجلد.",
          "اتأكد إن الإلكترود ملزوق كويس.",
          "راجع التسجيل بعد التوصيل."],
    nurse=[("قبل التسجيل", ["وجود بتر أو جبس أو burn.",
                          "مكان الشريان الرئيسي.",
                          "التسجيل."]),
           ("بلّغ", ["أي صعوبة في التوصيل.",
                    "أي تسجيل مش واضح."])],
    tips=["لو فيه amputation أو burn أو جبس: حط الإلكترود على أقرب نقطة من الشريان الرئيسي، ولو قرب الـ ankle مش متاح جرب فوق الـ knee، ولو بتر كامل حط إلكترود على الـ femoral."],
))

CARDS.append(dict(
    tile="أنواع الـ Leads", ico="list",
    title="Bipolar وUnipolar Leads",
    key="lab69_bip",
    dc_head="Bipolar vs unipolar",
    paras=[
        "عندنا " + EN("Lead I") + " و" + EN("Lead II") + " و" + EN("Lead III") + " بنسميهم " + EN("Bipolar Limb Leads") + ".",
        "ودا لأنهم بيقيسوا الكهرباء في نقطتين.",
        "إنما " + EN("avR") + " و" + EN("avL") + " و" + EN("avF") + " دول بنسميهم " + EN("Unipolar Leads") + ".",
        "لأنهم بيقيسوا الكهرباء في نقطة واحدة بس.",
    ],
    rows=[
        ("Lead I وLead II وLead III", "Bipolar Limb Leads."),
        ("ليه bipolar", "بيقيسوا الكهرباء في نقطتين."),
        ("avR وavL وavF", "Unipolar Leads."),
        ("ليه unipolar", "بيقيسوا الكهرباء في نقطة واحدة بس."),
    ],
    rfl=["الـ I وII وIII bipolar.",
         "الـ avR وavL وavF unipolar.",
         "الفرق في عدد النقط اللي بتقيس الكهرباء."],
    prec=["اعرف تصنيف كل lead.",
          "متخلطش بين bipolar وunipolar.",
          "راجع الـ leads المطلوبة."],
    nurse=[("قبل التسجيل", ["نوع الـ lead.",
                          "عدد النقط.",
                          "ترتيب الـ leads."]),
           ("بلّغ", ["أي lead ناقص.",
                    "أي تسجيل مش واضح."])],
    tips=["Lead I وII وIII = bipolar limb leads لأنهم بيقيسوا الكهرباء في نقطتين، وavR وavL وavF = unipolar leads لأنهم بيقيسوا الكهرباء في نقطة واحدة بس."],
))

CARDS.append(dict(
    tile="اقتباس", ico="clip",
    title="اقتباس في آخر الصفحة",
    key="lab69_quote",
    dc_head="Quote",
    paras=[
        "The best preparation for tomorrow is doing your best today.",
    ],
    rows=[
        ("القائل", "H. Jackson Brown, Jr."),
        ("المعنى", "أحسن تحضير لبكرة إنك تعمل أقصى اللي تقدر عليه النهاردة."),
    ],
))
