/* ------------------------------------------------------------------ *
 * الأستاذ هاني مصيلحي — سكربت الصفحة
 * 1) روابط واتساب برسالة جاهزة
 * 2) الاختبار التفاعلي (٨ أسئلة من امتحان بناء الأفعال)
 * ------------------------------------------------------------------ */

(function () {
  'use strict';

  var WHATSAPP = '201061923405';

  var MESSAGES = {
    general: 'السلام عليكم أستاذ هاني، عايز أعرف تفاصيل الحصص والمواعيد.',
    grade3: 'السلام عليكم أستاذ هاني، عايز أحجز حصة للصف الثالث الثانوي.',
    grade1: 'السلام عليكم أستاذ هاني، عايز أعرف تفاصيل حصص الصف الأول الابتدائي.',
    grade2: 'السلام عليكم أستاذ هاني، عايز أعرف تفاصيل حصص الصف الثاني الابتدائي.',
    grade5: 'السلام عليكم أستاذ هاني، عايز أعرف تفاصيل حصص الصف الخامس الابتدائي.',
    binaa: 'السلام عليكم أستاذ هاني، عايز أحجز درس بناء الأفعال — الصف الثالث الثانوي.'
  };

  function waLink(key) {
    var text = MESSAGES[key] || MESSAGES.general;
    return 'https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(text);
  }

  document.querySelectorAll('[data-wa]').forEach(function (el) {
    el.setAttribute('href', waLink(el.getAttribute('data-wa')));
    el.setAttribute('target', '_blank');
    el.setAttribute('rel', 'noopener');
  });

  /* ------------------------------------------------------------ quiz --- */

  var QUESTIONS = [
    {
      q: 'أيُّ فعلٍ ماضٍ بُنِيَ على الفتح مع اتصاله بضمير رفع؟',
      options: ['أتقَنُوا', 'أتقَنْتُ', 'أتقَنْت', 'أتقَنَا'],
      answer: 3,
      why: '«أتقَنَا» اتصلت به ألف الاثنين، فبُني على الفتح. أما «أتقَنُوا» فبُني على الضم لاتصاله بواو الجماعة، و«أتقَنْتُ / أتقَنْت» بُني على السكون.'
    },
    {
      q: 'ما علامة بناء الفعل في: «المهندسون أتقنوا عملهم»؟',
      options: ['السكون', 'الضم', 'الفتح', 'حذف النون'],
      answer: 1,
      why: 'الفعل اتصل بواو الجماعة، فبُني على الضم، والواو ضمير في محل رفع فاعل.'
    },
    {
      q: 'ما حكم «تُهمِلْن» في: «يا طالبات، لا تُهمِلْن واجباتكنّ»؟',
      options: ['مجزوم بحذف النون', 'مبني على الفتح', 'مبني على السكون في محل جزم', 'مرفوع بالضمة'],
      answer: 2,
      why: 'اتصل بنون النسوة فبُني على السكون، وهو في محل جزم بـ«لا» الناهية.'
    },
    {
      q: 'ما حكم «لأحفظنّ» في: «والله لأحفظنّ العهد»؟',
      options: ['مبني على الفتح', 'مبني على السكون', 'منصوب بالفتحة', 'مرفوع بالضمة'],
      answer: 0,
      why: 'اتصل مباشرة بنون التوكيد، فبُني على الفتح.'
    },
    {
      q: 'اختر الضبط الصحيح على أن تكون الفاء للسببية: «لا تؤجّل عمل اليوم ......... عليك الأعمال».',
      options: ['فَتَتَرَاكْم', 'فَتَتَرَاكُم', 'فَتَتَرَاكَم', 'فَتَتَرَاكِم'],
      answer: 2,
      why: 'الفعل بعد فاء السببية منصوب، وعلامة نصبه الفتحة الظاهرة: «فَتَتَرَاكَم».'
    },
    {
      q: 'ما علامة بناء الأمر في: «اقضِ بين الناس بالعدل»؟',
      options: ['حذف النون', 'حذف حرف العلة', 'السكون', 'الفتح'],
      answer: 1,
      why: 'الأمر المعتل الآخر يُبنى على حذف حرف العلة، والمحذوف هنا الياء.'
    },
    {
      q: 'ما علامة إعراب «يرقى» في: «يرقى المرء بخلقه»؟',
      options: ['الفتحة المقدرة', 'الضمة الظاهرة', 'الضمة المقدرة', 'حذف حرف العلة'],
      answer: 2,
      why: 'فعل مضارع مرفوع، وعلامة رفعه الضمة المقدرة على الألف للتعذر.'
    },
    {
      q: 'أي الأفعال الآتية من الأفعال الملازمة للبناء للمجهول؟',
      options: ['سُمِع', 'قِيل', 'يُكرَم', 'أُغمِي عليه'],
      answer: 3,
      why: '«أُغمي عليه» لازم للبناء للمجهول، فلا يُستعمل مبنيًّا للمعلوم.'
    }
  ];

  var LETTERS = ['أ', 'ب', 'ج', 'د'];

  var form = document.getElementById('quiz-form');
  var host = document.getElementById('quiz-questions');
  if (!form || !host) return;

  var progressEl = document.getElementById('quiz-progress');
  var resultEl = document.getElementById('quiz-result');
  var submitBtn = document.getElementById('quiz-submit');
  var resetBtn = document.getElementById('quiz-reset');

  function build() {
    var frag = document.createDocumentFragment();
    var list = document.createElement('ol');

    QUESTIONS.forEach(function (item, i) {
      var li = document.createElement('li');
      var card = document.createElement('div');
      card.className = 'q';
      card.id = 'q-' + i;

      var head = document.createElement('div');
      head.className = 'q-head';
      head.innerHTML = '<span class="q-num" aria-hidden="true">' + (i + 1) + '</span>' +
        '<span class="q-text" id="qt-' + i + '">' + item.q + '</span>';
      card.appendChild(head);

      var opts = document.createElement('div');
      opts.className = 'opts';
      opts.setAttribute('role', 'radiogroup');
      opts.setAttribute('aria-labelledby', 'qt-' + i);

      item.options.forEach(function (text, k) {
        var label = document.createElement('label');
        label.className = 'opt';
        label.setAttribute('data-k', String(k));

        var input = document.createElement('input');
        input.type = 'radio';
        input.name = 'q' + i;
        input.value = String(k);
        input.setAttribute('aria-label', LETTERS[k] + ') ' + text);

        var letter = document.createElement('span');
        letter.className = 'opt-letter';
        letter.setAttribute('aria-hidden', 'true');
        letter.textContent = LETTERS[k];

        var span = document.createElement('span');
        span.className = 'opt-text';
        span.textContent = text;

        label.appendChild(input);
        label.appendChild(letter);
        label.appendChild(span);
        opts.appendChild(label);
      });

      card.appendChild(opts);
      li.appendChild(card);
      list.appendChild(li);
    });

    frag.appendChild(list);
    host.appendChild(frag);

    host.addEventListener('change', function (e) {
      if (e.target && e.target.type === 'radio') {
        var card = e.target.closest('.q');
        if (card) {
          card.querySelectorAll('.opt').forEach(function (o) { o.classList.remove('is-picked'); });
          var picked = e.target.closest('.opt');
          if (picked) picked.classList.add('is-picked');
        }
        updateProgress();
      }
    });
  }

  function answeredCount() {
    var n = 0;
    QUESTIONS.forEach(function (_, i) {
      if (form.querySelector('input[name="q' + i + '"]:checked')) n++;
    });
    return n;
  }

  function updateProgress() {
    progressEl.textContent = 'جاوبت ' + toArabic(answeredCount()) + ' من ' + toArabic(QUESTIONS.length);
  }

  function toArabic(n) {
    return String(n).replace(/[0-9]/g, function (d) { return '٠١٢٣٤٥٦٧٨٩'[Number(d)]; });
  }

  function grade() {
    var score = 0;
    var unanswered = 0;

    QUESTIONS.forEach(function (item, i) {
      var card = document.getElementById('q-' + i);
      var picked = form.querySelector('input[name="q' + i + '"]:checked');
      var correctOpt = card.querySelector('.opt[data-k="' + item.answer + '"]');

      card.querySelectorAll('input').forEach(function (inp) { inp.disabled = true; });
      correctOpt.classList.add('is-correct');

      var feedback = card.querySelector('.q-feedback');
      if (!feedback) {
        feedback = document.createElement('p');
        feedback.className = 'q-feedback';
        card.appendChild(feedback);
      }

      if (!picked) {
        unanswered++;
        card.classList.add('is-wrong');
        feedback.innerHTML = '<strong>الإجابة الصحيحة: ' + LETTERS[item.answer] + ') ' +
          item.options[item.answer] + '.</strong> ' + item.why;
        return;
      }

      if (Number(picked.value) === item.answer) {
        score++;
        card.classList.add('is-right');
        feedback.innerHTML = '<strong>صح.</strong> ' + item.why;
      } else {
        card.classList.add('is-wrong');
        var wrongOpt = picked.closest('.opt');
        if (wrongOpt) wrongOpt.classList.add('is-wrong-pick');
        feedback.innerHTML = '<strong>الإجابة الصحيحة: ' + LETTERS[item.answer] + ') ' +
          item.options[item.answer] + '.</strong> ' + item.why;
      }
    });

    var total = QUESTIONS.length;
    var pct = Math.round((score / total) * 100);
    var verdict;
    if (score === total) verdict = 'ممتاز — الدرجة كاملة. جاهز لأسئلة الامتحان.';
    else if (pct >= 75) verdict = 'كويس جدًا. راجع الأسئلة اللي غلطت فيها وشوف السبب.';
    else if (pct >= 50) verdict = 'محتاج مراجعة لعلامات البناء. اقرا التصحيح تحت كل سؤال.';
    else verdict = 'يستاهل تبدأ من أول الدرس تاني، وبعدها ارجع للاختبار.';

    resultEl.hidden = false;
    resultEl.innerHTML =
      '<p class="score">درجتك: ' + toArabic(score) + ' من ' + toArabic(total) + '</p>' +
      '<p>' + verdict + (unanswered ? ' وفيه ' + toArabic(unanswered) + ' سؤال من غير إجابة.' : '') + '</p>' +
      '<p>الامتحان الكامل ٢٠ سؤال والدرجة من ٢٦ — تقدر تنزّله من قسم الامتحانات.</p>';

    submitBtn.hidden = true;
    resetBtn.hidden = false;
    resultEl.scrollIntoView({ behavior: 'smooth', block: 'center' });
  }

  function reset() {
    form.querySelectorAll('input[type="radio"]').forEach(function (inp) {
      inp.checked = false;
      inp.disabled = false;
    });
    form.querySelectorAll('.q').forEach(function (card) {
      card.classList.remove('is-right', 'is-wrong');
      card.querySelectorAll('.opt').forEach(function (o) {
        o.classList.remove('is-correct', 'is-wrong-pick', 'is-picked');
      });
      var f = card.querySelector('.q-feedback');
      if (f) f.remove();
    });
    resultEl.hidden = true;
    resultEl.innerHTML = '';
    submitBtn.hidden = false;
    resetBtn.hidden = true;
    updateProgress();
    document.getElementById('quiz').scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    grade();
  });

  resetBtn.addEventListener('click', reset);

  build();
  updateProgress();
})();
