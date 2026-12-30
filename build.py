#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني صفحات موقع الأستاذ هاني مصيلحي من قالب واحد (هيدر/فوتر مشتركين)."""

WA = "https://wa.me/201061923405?text="
import urllib.parse

MSG = {
    "general": "السلام عليكم أستاذ هاني، عايز أعرف تفاصيل الحصص والمواعيد.",
    "grade3": "السلام عليكم أستاذ هاني، عايز أحجز حصة للصف الثالث الثانوي.",
    "grade1": "السلام عليكم أستاذ هاني، عايز أعرف تفاصيل حصص الصف الأول الابتدائي.",
    "grade2": "السلام عليكم أستاذ هاني، عايز أعرف تفاصيل حصص الصف الثاني الابتدائي.",
    "grade5": "السلام عليكم أستاذ هاني، عايز أعرف تفاصيل حصص الصف الخامس الابتدائي.",
    "binaa": "السلام عليكم أستاذ هاني، عايز أحجز درس بناء الأفعال — الصف الثالث الثانوي.",
}


def wa(key):
    return WA + urllib.parse.quote(MSG[key], safe="")


def header(current):
    """current: 'home' أو مفتاح الصف"""
    def link(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}>{label}</a>'

    return f"""<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="الأستاذ هاني مصيلحي — الصفحة الرئيسية">
      <span class="brand-mark" aria-hidden="true">هـ</span>
      <span class="brand-text">
        <span class="brand-name">الأستاذ هاني مصيلحي</span>
        <span class="brand-role">مدرس لغة عربية</span>
      </span>
    </a>

    <nav class="nav" aria-label="أقسام الموقع">
      {link("index.html", "الرئيسية", "home")}
      {link("index.html#grades", "الصفوف", "")}
      {link("grade-3.html", "الثالث الثانوي", "g3")}
      {link("grade-1.html", "الأول الابتدائي", "g1")}
      {link("grade-2.html", "الثاني الابتدائي", "g2")}
      {link("grade-5.html", "الخامس الابتدائي", "g5")}
      {link("index.html#why", "ليه معايا", "")}
    </nav>

    <a class="btn btn-gold header-cta" href="{wa('general')}" target="_blank" rel="noopener">احجز واتساب</a>
  </div>
</header>"""


def footer():
    return f"""<footer class="site-footer">
  <div class="wrap footer-inner">
    <div>
      <p class="footer-name">الأستاذ هاني مصيلحي — مدرس لغة عربية</p>
      <p class="footer-note">
        نسخة أولى · ديسمبر ٢٠٢٦. المحتوى اللي على الموقع هو الملفات الجاهزة بس،
        والباقي بيتجهّز.
      </p>
    </div>
    <nav class="footer-nav" aria-label="روابط">
      <a href="index.html">الرئيسية</a>
      <a href="grade-3.html">الثالث الثانوي</a>
      <a href="grade-1.html">الأول الابتدائي</a>
      <a href="grade-2.html">الثاني الابتدائي</a>
      <a href="grade-5.html">الخامس الابتدائي</a>
      <a href="{wa('general')}" target="_blank" rel="noopener">واتساب</a>
    </nav>
  </div>
</footer>"""


def page(title, desc, current, body, extra_script=""):
    script = f'\n<script src="quiz.js"></script>' if extra_script == "quiz" else '\n<script src="quiz.js"></script>'
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0b1f38">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&family=Amiri:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230b1f38'/%3E%3Ctext x='32' y='45' font-size='34' text-anchor='middle' fill='%23c9a227' font-family='serif'%3E%D9%87%D9%80%3C/text%3E%3C/svg%3E">
</head>
<body>
{header(current)}
{body}
{footer()}
{script}
</body>
</html>
"""


GRADES = [
    ("g3", "grade-3.html", "الثالث الثانوي", "بيدرّسها الأستاذ",
     "بناء الأفعال: امتحان ٢٠ سؤال بنموذج إجابة، واختبار تفاعلي ٨ أسئلة بدرجة فورية، وكتب الوزارة الثلاثة."),
    ("g1", "grade-1.html", "الأول الابتدائي", "امتحان جاهز",
     "امتحان اللغة العربية للفصل الدراسي الأول، الدرجة من ٢٠، ونموذج الإجابة في آخر الملف."),
    ("g2", "grade-2.html", "الثاني الابتدائي", "امتحان جاهز",
     "امتحان اللغة العربية للفصل الدراسي الأول، الدرجة من ٢٠، ونموذج الإجابة في آخر الملف."),
    ("g5", "grade-5.html", "الخامس الابتدائي", "امتحان جاهز",
     "امتحان اللغة العربية للفصل الدراسي الأول، الدرجة من ٣٠، ونموذج الإجابة في آخر الملف."),
]


def grade_cards(exclude=None):
    out = []
    for key, href, name, pill, desc in GRADES:
        if key == exclude:
            continue
        cls = "grade-card grade-card-featured" if key == "g3" else "grade-card"
        out.append(f"""        <a class="{cls}" href="{href}">
          <div class="grade-top"><span class="pill{' pill-gold' if key == 'g3' else ''}">{pill}</span></div>
          <h3>{name}</h3>
          <p class="grade-desc">{desc}</p>
          <span class="card-more">افتح صفحة الصف ←</span>
        </a>""")
    return "\n".join(out)


def grade_switch(exclude):
    return f"""  <section class="section section-alt">
    <div class="wrap">
      <p class="kicker">صفوف تانية</p>
      <h2>تنقّل بين الصفوف</h2>
      <div class="grade-grid">
{grade_cards(exclude)}
      </div>
    </div>
  </section>"""


BOOKING = f"""  <section class="section section-book" id="book">
    <div class="wrap book-inner">
      <div>
        <p class="kicker kicker-light">احجز</p>
        <h2 class="light">الحجز والاستفسار على واتساب</h2>
        <p class="book-note">
          ابعت على واتساب وهتلاقي رد بمواعيد الحصص والتفاصيل. الرسالة جاهزة، مش محتاج
          تكتب حاجة.
        </p>
      </div>
      <div class="book-card">
        <p class="book-phone" dir="ltr">0106 192 3405</p>
        <a class="btn btn-gold btn-wide" href="{wa('general')}" target="_blank" rel="noopener">افتح واتساب</a>
        <p class="book-small">أو من زر الواتساب اللي فوق في أي وقت.</p>
      </div>
    </div>
  </section>"""

# ------------------------------------------------------------------ home ---

HOME = f"""<main>

  <section class="hero" id="home">
    <div class="wrap hero-inner">
      <div class="hero-copy">
        <p class="eyebrow">لغة عربية · نحو وبلاغة وأدب ونصوص</p>
        <h1 class="hero-title">العربية تُفهم<span class="dash">…</span> ولا تُحفظ</h1>
        <p class="hero-lede">
          اختار صفك، وهتلاقي محتواه في صفحة واحدة مرتبة: الدروس، والامتحانات بنموذج
          إجابة، والكتب، والاختبار التفاعلي. كل صف لوحده، وترجع للرئيسية في أي وقت.
        </p>
        <div class="hero-actions">
          <a class="btn btn-gold" href="#grades">اختار صفك</a>
          <a class="btn btn-ghost" href="grade-3.html">الثالث الثانوي</a>
        </div>
        <ul class="hero-facts" aria-label="المتاح الآن">
          <li><strong>٤</strong><span>صفوف عليها محتوى</span></li>
          <li><strong>٤</strong><span>امتحانات جاهزة</span></li>
          <li><strong>٣</strong><span>كتب وزارة</span></li>
        </ul>
      </div>

      <div class="hero-art" aria-hidden="true">
        <svg viewBox="0 0 420 420" role="presentation">
          <defs>
            <linearGradient id="goldLine" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0" stop-color="#e8cf8a"/>
              <stop offset="1" stop-color="#b8902a"/>
            </linearGradient>
          </defs>
          <g fill="none" stroke="url(#goldLine)">
            <circle cx="210" cy="210" r="192" stroke-width="1" opacity=".35"/>
            <circle cx="210" cy="210" r="150" stroke-width="1" opacity=".25"/>
            <rect x="98" y="98" width="224" height="224" stroke-width="1.4" opacity=".6"/>
            <rect x="98" y="98" width="224" height="224" stroke-width="1.4" opacity=".4" transform="rotate(45 210 210)"/>
            <rect x="141" y="141" width="138" height="138" stroke-width="1" opacity=".3" transform="rotate(22.5 210 210)"/>
          </g>
          <text x="210" y="248" text-anchor="middle" font-family="Amiri, Cairo, serif" font-size="112" font-weight="700" fill="url(#goldLine)" opacity=".95">هـ</text>
        </svg>
      </div>
    </div>
  </section>

  <section class="section" id="grades">
    <div class="wrap">
      <p class="kicker">اختار صفك</p>
      <h2>كل صف في صفحته</h2>
      <p class="section-note">
        اللي مكتوب عليه «جاهز» ملفاته موجودة فعلًا على الموقع. تدخل صفحة الصف تلاقي
        الدروس والامتحانات والكتب بتاعته لوحدها، وترجع بضغطة واحدة.
      </p>

      <div class="grade-grid">
{grade_cards()}
      </div>

      <p class="soon-line">
        <strong>قريبًا:</strong> باقي الصفوف (إعدادي، وأول وثاني ثانوي، وباقي ابتدائي) —
        المحتوى بيتجهّز، ومفيش عليها ملفات لسه.
      </p>
    </div>
  </section>

  <section class="section section-alt" id="why">
    <div class="wrap">
      <p class="kicker">ليه معايا</p>
      <h2>الطريقة نفسها، مش وعود</h2>

      <ol class="why-list">
        <li>
          <h3>الشرح بالترتيب</h3>
          <p>كل قاعدة لوحدها، بأمثلتها، وبعدها تدريب على نمط سؤال الامتحان — مش حفظ قواعد منفصلة.</p>
        </li>
        <li>
          <h3>امتحان بنموذج إجابة</h3>
          <p>بتعرف إجابتك صح ولا غلط، وبتعرف السبب، والدرجة محسوبة قدامك من الأول.</p>
        </li>
        <li>
          <h3>تصحيح فوري</h3>
          <p>الاختبار التفاعلي بيصحّح لوحده، وبيوريك الإجابة الصحيحة وليه هي صح.</p>
        </li>
        <li>
          <h3>كتب الوزارة في نفس المكان</h3>
          <p>كتب الثالث الثانوي من المكتبة الإلكترونية للوزارة، من غير ما تدوّر عليها.</p>
        </li>
      </ol>
    </div>
  </section>

{BOOKING}

</main>"""

# --------------------------------------------------------------- grade 3 ---

G3 = f"""<main>

  <section class="page-hero">
    <div class="wrap">
      <nav class="breadcrumb" aria-label="مسار الصفحة">
        <a href="index.html">الرئيسية</a> <span aria-hidden="true">/</span> <span>الثالث الثانوي</span>
      </nav>
      <span class="pill pill-gold">بيدرّسها الأستاذ</span>
      <h1>الثالث الثانوي</h1>
      <p class="page-lede">
        المحتوى الجاهز دلوقتي على فرع النحو: بناء الأفعال — امتحان بنموذج إجابة،
        واختبار تفاعلي بيصحّح لوحده. وكتب الوزارة الثلاثة في آخر الصفحة.
      </p>
      <div class="hero-actions">
        <a class="btn btn-gold" href="{wa('grade3')}" target="_blank" rel="noopener">احجز حصة</a>
        <a class="btn btn-ghost" href="#quiz">جرّب الاختبار</a>
      </div>
    </div>
  </section>

  <section class="section" id="lessons">
    <div class="wrap">
      <p class="kicker">الدروس والشيتات</p>
      <h2>اللي جاهز فعلًا دلوقتي</h2>
      <p class="section-note">
        مفيش هنا أسماء دروس ولا شيتات مش موجودة. الكارت اللي تحت هو الملف اللي معاك
        بجد، وأي درس جديد بيتضاف بكارت زي ده.
      </p>

      <article class="lesson-card">
        <div class="lesson-head">
          <div>
            <span class="pill pill-gold">الثالث الثانوي · نحو</span>
            <h3>بناء الأفعال</h3>
            <p class="lesson-desc">
              بناء الماضي والأمر والمضارع، وعلامات البناء، والبناء للمجهول، والملازمة
              للبناء للمجهول — بأسئلة على نمط الامتحان.
            </p>
          </div>
          <a class="btn btn-gold" href="{wa('binaa')}" target="_blank" rel="noopener">احجز الدرس</a>
        </div>
        <ul class="lesson-items">
          <li>
            <span class="li-title">امتحان بناء الأفعال</span>
            <span class="li-meta">٢٠ سؤال · الدرجة من ٢٦ · نموذج إجابة في آخر الملف</span>
            <a class="li-link" href="exams/exam-binaa-af3al.pdf" download>نزّل PDF</a>
          </li>
          <li>
            <span class="li-title">اختبار تفاعلي</span>
            <span class="li-meta">٨ أسئلة اختيار من متعدد من نفس الامتحان · درجة فورية</span>
            <a class="li-link" href="#quiz">ابدأ الاختبار</a>
          </li>
        </ul>
      </article>

      <p class="soon-line">
        <strong>قريبًا:</strong> باقي دروس النحو، ومراجعات البلاغة والأدب. مش هتلاقي
        عليها أسماء هنا قبل ما تبقى جاهزة.
      </p>
    </div>
  </section>

  <section class="section section-navy" id="quiz">
    <div class="wrap">
      <p class="kicker kicker-light">اختبار تفاعلي</p>
      <h2 class="light">جرّب نفسك في بناء الأفعال</h2>
      <p class="section-note light">
        تمانية أسئلة اختيار من متعدد من امتحان بناء الأفعال للثالث الثانوي. اختار
        إجابتك، واضغط «صحّح إجابتي»، وهتلاقي الدرجة والتصحيح على طول.
      </p>

      <noscript>
        <p class="section-note light">الاختبار التفاعلي محتاج JavaScript. تقدر تنزّل الامتحان كامل PDF من قسم <a href="#exams">الامتحانات</a>.</p>
      </noscript>

      <form id="quiz-form" class="quiz" novalidate>
        <div id="quiz-questions"></div>

        <div class="quiz-bar">
          <p class="quiz-progress" id="quiz-progress" aria-live="polite">جاوبت ٠ من ٨</p>
          <div class="quiz-buttons">
            <button type="submit" class="btn btn-gold" id="quiz-submit">صحّح إجابتي</button>
            <button type="button" class="btn btn-ghost" id="quiz-reset" hidden>أعد المحاولة</button>
          </div>
        </div>

        <div class="quiz-result" id="quiz-result" hidden aria-live="polite"></div>
      </form>
    </div>
  </section>

  <section class="section" id="exams">
    <div class="wrap">
      <p class="kicker">الامتحانات</p>
      <h2>امتحان الثالث الثانوي</h2>
      <p class="section-note">
        ورقة الطالب، ونموذج الإجابة في آخر صفحة. الملف من ملفات الأستاذ هاني مصيلحي،
        وعليه اسمه.
      </p>

      <div class="exam-grid">
        <article class="exam-card">
          <span class="pill">الثالث الثانوي</span>
          <h3>امتحان على بناء الأفعال</h3>
          <dl class="exam-meta">
            <div><dt>الأسئلة</dt><dd>٢٠ سؤال</dd></div>
            <div><dt>الدرجة</dt><dd>٢٦</dd></div>
            <div><dt>الصفحات</dt><dd>٣ صفحات · التالتة نموذج إجابة</dd></div>
          </dl>
          <a class="btn btn-navy" href="exams/exam-binaa-af3al.pdf" download>نزّل الامتحان</a>
        </article>
      </div>
    </div>
  </section>

  <section class="section section-alt" id="books">
    <div class="wrap">
      <p class="kicker">الكتب</p>
      <h2>كتب الوزارة — الثالث الثانوي</h2>
      <p class="section-note">
        الفصل الدراسي الأول، طبعة ٢٠٢٦ / ٢٠٢٧، من المكتبة الإلكترونية لوزارة التربية
        والتعليم. كل كتاب بيفتح ملف PDF من سيرفر الوزارة.
      </p>

      <div class="book-list">
        <a class="book" href="https://elearnningcontent.blob.core.windows.net/elearnningcontent/2026_2027/Secondry/Secondry3/Term1/StudentBook/Arabic_language_Sec3.pdf" target="_blank" rel="noopener">
          <span class="book-title">اللغة العربية — كتاب الطالب</span>
          <span class="book-meta">الفصل الدراسي الأول · PDF</span>
        </a>
        <a class="book" href="https://elearnningcontent.blob.core.windows.net/elearnningcontent/2026_2027/Secondry/Secondry3/Term1/StudentBook/Arabic_language_Story_Sec3.pdf" target="_blank" rel="noopener">
          <span class="book-title">الأيام لطه حسين — قصة اللغة العربية</span>
          <span class="book-meta">الفصل الدراسي الأول · PDF</span>
        </a>
        <a class="book" href="https://elearnningcontent.blob.core.windows.net/elearnningcontent/2026_2027/Secondry/Secondry3/Term1/StudentBook/Arabic_language_NAHO_Sec3.pdf" target="_blank" rel="noopener">
          <span class="book-title">القواعد الأساسية للنحو والصرف</span>
          <span class="book-meta">الفصل الدراسي الأول · PDF</span>
        </a>
      </div>

      <p class="soon-line">
        <strong>قريبًا:</strong> كتاب التدريبات والمراجعة، وكتب باقي الصفوف.
      </p>
    </div>
  </section>

{grade_switch("g3")}

{BOOKING}

</main>"""

# ------------------------------------------------------------- primary -----

PRIMARY = {
    "g1": dict(
        file="grade-1.html", name="الأول الابتدائي", pdf="exam-grade1-primary.pdf",
        marks="٢٠", wa_key="grade1",
        note="امتحان اللغة العربية للفصل الدراسي الأول. ورقة التلميذ في الأول، ونموذج الإجابة في آخر الملف.",
    ),
    "g2": dict(
        file="grade-2.html", name="الثاني الابتدائي", pdf="exam-grade2-primary.pdf",
        marks="٢٠", wa_key="grade2",
        note="امتحان اللغة العربية للفصل الدراسي الأول. ورقة التلميذ في الأول، ونموذج الإجابة في آخر الملف.",
    ),
    "g5": dict(
        file="grade-5.html", name="الخامس الابتدائي", pdf="exam-grade5-primary.pdf",
        marks="٣٠", wa_key="grade5",
        note="امتحان اللغة العربية للفصل الدراسي الأول. ورقة التلميذ، ونموذج الإجابة في آخر الملف.",
    ),
}


def primary_body(key):
    d = PRIMARY[key]
    return f"""<main>

  <section class="page-hero">
    <div class="wrap">
      <nav class="breadcrumb" aria-label="مسار الصفحة">
        <a href="index.html">الرئيسية</a> <span aria-hidden="true">/</span> <span>{d['name']}</span>
      </nav>
      <span class="pill">امتحان جاهز</span>
      <h1>{d['name']}</h1>
      <p class="page-lede">
        {d['note']}
      </p>
      <div class="hero-actions">
        <a class="btn btn-gold" href="exams/{d['pdf']}" download>نزّل الامتحان</a>
        <a class="btn btn-ghost" href="{wa(d['wa_key'])}" target="_blank" rel="noopener">اسأل عن الحصص</a>
      </div>
    </div>
  </section>

  <section class="section" id="exams">
    <div class="wrap">
      <p class="kicker">الامتحانات</p>
      <h2>امتحان {d['name']}</h2>
      <p class="section-note">
        الملف من ملفات الأستاذ هاني مصيلحي، وعليه اسمه. تقدر تطبعه للتلميذ، وتحتفظ
        بنموذج الإجابة لنفسك.
      </p>

      <div class="exam-grid">
        <article class="exam-card">
          <span class="pill">{d['name']}</span>
          <h3>امتحان اللغة العربية</h3>
          <dl class="exam-meta">
            <div><dt>الفصل</dt><dd>الأول</dd></div>
            <div><dt>الدرجة</dt><dd>{d['marks']}</dd></div>
            <div><dt>الزمن</dt><dd>حصة ٤٥ دقيقة</dd></div>
          </dl>
          <a class="btn btn-navy" href="exams/{d['pdf']}" download>نزّل الامتحان</a>
        </article>
      </div>

      <p class="soon-line">
        <strong>قريبًا:</strong> دروس ومراجعات {d['name']} — المحتوى بيتجهّز، ومفيش
        عليه أسماء هنا قبل ما يبقى جاهز.
      </p>
    </div>
  </section>

{grade_switch(key)}

{BOOKING}

</main>"""


def write(name, html):
    with open(name, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", name, len(html), "bytes")


write("index.html", page(
    "الأستاذ هاني مصيلحي — مدرس اللغة العربية",
    "منصة الأستاذ هاني مصيلحي: اختار صفك، وهتلاقي الدروس والامتحانات بنموذج إجابة وكتب الوزارة والاختبار التفاعلي في صفحة الصف.",
    "home", HOME))

write("grade-3.html", page(
    "الثالث الثانوي — الأستاذ هاني مصيلحي",
    "الثالث الثانوي: امتحان بناء الأفعال بنموذج إجابة، اختبار تفاعلي بدرجة فورية، وكتب الوزارة الثلاثة.",
    "g3", G3))

for k in ("g1", "g2", "g5"):
    d = PRIMARY[k]
    write(d["file"], page(
        f"{d['name']} — الأستاذ هاني مصيلحي",
        f"امتحان اللغة العربية لل{d['name']}، الفصل الدراسي الأول، بنموذج إجابة، من ملفات الأستاذ هاني مصيلحي.",
        k, primary_body(k)))
