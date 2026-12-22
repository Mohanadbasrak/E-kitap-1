(function(){
  'use strict';
  /* Üç dilin program metinleri (metin/<dil>/program.txt); derle.py doldurur. */
  var METIN = /*⟦METIN⟧*/{};

  var html = document.documentElement, body = document.body;
  var depo = {
    al: function(k){ try { return window.localStorage.getItem(k); } catch(e){ return null; } },
    koy: function(k,v){ try { window.localStorage.setItem(k,v); } catch(e){} },
    sil: function(k){ try { window.localStorage.removeItem(k); } catch(e){} }
  };
  var dizi = function(liste){ return Array.prototype.slice.call(liste); };

  /* =========================================================
     DİLLER
     Türkçe sayfanın içinde hazır durur; İngilizce ve Arapça <template> içinde bekler.
     Ekranda tek dil bulunur. Her dilin gövdesi bir kez kurulur, sonra saklanır.
     ========================================================= */
  var dil = METIN[html.lang] ? html.lang : 'tr';
  var kokler = { tr: { dil: 'tr', el: document.getElementById('kok'), kurulu: false } };
  var gorseller = {};

  function gorselKoy(el, i){
    dizi(el.querySelectorAll('img[data-i="' + i + '"]')).forEach(function(g){ g.src = gorseller[i]; });
  }
  /* Fotoğraflar metinden sonra, sayfanın sonunda gelir ve üç dilde ortaktır. */
  window.GORSEL = function(i, veri){
    gorseller[i] = veri;
    Object.keys(kokler).forEach(function(d){ gorselKoy(kokler[d].el, i); });
  };

  function kokAl(d){
    if (!kokler[d]){
      var t = document.getElementById('dil-' + d);
      kokler[d] = { dil: d, el: document.adoptNode(t.content.firstElementChild), kurulu: false };
      Object.keys(gorseller).forEach(function(i){ gorselKoy(kokler[d].el, i); });
    }
    return kokler[d];
  }

  /* Baskıda sayfa üstündeki kitap adı ve logonun yeri */
  var baskiEl = document.getElementById('baski'), baskiHam = baskiEl.textContent;
  function belgeyiAyarla(){
    var m = METIN[dil], b = baskiHam.replace(/content:"[^"]*"/, 'content:' + JSON.stringify(m.kosu));
    if (m.yon === 'rtl') b = b.replace('@top-left', '@@').replace('@top-right', '@top-left').replace('@@', '@top-right').replace("'Inter Tight'", "'IBM Plex Sans Arabic'");
    baskiEl.textContent = b;
    html.lang = dil; html.dir = m.yon;
    document.title = m.baslik;
    var a = document.querySelector('meta[name="description"]'); if (a) a.setAttribute('content', m.aciklama);
  }

  /* Okunan yer: gövdenin iskeleti üç dilde aynı olduğu için ekranın üstündeki parça, sırasıyla bulunur. */
  var PARCA = 'section,article,p,li,h1,h2,h3,h4,h5,tr,figure,details,dl,dt,dd';
  function parcalar(el){ return el.querySelector('main').querySelectorAll(PARCA); }
  function ustSinir(){ return 76; }
  function yerOku(el){
    if (window.scrollY < 8) return null;
    var y = ustSinir(), son = -1, oran = 0, l = parcalar(el);
    for (var i = 0; i < l.length; i++){
      var r = l[i].getBoundingClientRect();
      if (r.height && r.top <= y && r.bottom > y){ son = i; oran = (y - r.top) / r.height; }
      else if (son < 0 && r.height && r.top > y){ son = i; oran = 0; break; }
    }
    return son < 0 ? null : { i: son, oran: oran };
  }
  function yereGit(el, yer){
    var y = 0, p = yer && parcalar(el)[yer.i];
    if (p){ var r = p.getBoundingClientRect(); y = window.scrollY + r.top + yer.oran * r.height - ustSinir(); }
    html.style.scrollBehavior = 'auto';
    window.scrollTo(0, Math.max(0, Math.round(y)));
    html.style.scrollBehavior = '';
  }

  /* Hesaplayıcıya yazılanlar, işaretlenen kutular ve açılan kartlar dil değişince kaybolmaz. */
  function durumTasi(a, b){
    var x = a.querySelectorAll('main input, main select'), y = b.querySelectorAll('main input, main select'), i;
    if (x.length === y.length) for (i = 0; i < x.length; i++){
      if (x[i].id === 'probFinder') continue;
      if (x[i].type === 'checkbox') y[i].checked = x[i].checked; else y[i].value = x[i].value;
    }
    x = a.querySelectorAll('main details'); y = b.querySelectorAll('main details');
    if (x.length === y.length) for (i = 0; i < x.length; i++) y[i].open = x[i].open;
  }

  function dileGec(yeni){
    if (yeni === dil || !METIN[yeni]) return;
    var eski = kokler[dil], k = kokAl(yeni), yer = yerOku(eski.el);
    eski.menuKapat(); eski.cekmeceKapat(true);
    dil = yeni;
    belgeyiAyarla();
    eski.el.parentNode.replaceChild(k.el, eski.el);
    if (k.kurulu) k.tabloIpucu(); else kur(k);
    durumTasi(eski.el, k.el);
    k.hesapla();
    yereGit(k.el, yer);
    kaydirildi();
    k.dilBtn.focus({ preventScroll: true });
    /* Yazı tipi sonradan inerse satırlar kayar; okur bu arada kaydırmadıysa yer düzeltilir. */
    var y = window.scrollY;
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function(){ if (dil === yeni && Math.abs(window.scrollY - y) < 2) yereGit(k.el, yer); });
    depo.koy('cas-dil', yeni);
    adresiYaz();
  }
  function adresiYaz(){
    try {
      var u = new URL(window.location.href);
      if (dil === 'tr') u.searchParams.delete('lang'); else u.searchParams.set('lang', dil);
      window.history.replaceState(window.history.state, '', u);
    } catch(e){}
  }

  /* =========================================================
     BİR DİLİN GÖVDESİNİ ÇALIŞTIR
     ========================================================= */
  function kur(k){
    var M = METIN[k.dil], kok = k.el;
    k.kurulu = true;
    var $ = function(id){ return kok.querySelector('#' + id); };
    var hepsi = function(s){ return dizi(kok.querySelectorAll(s)); };
    var yaz = function(kalip, deger){ return kalip.replace(/\{(\w+)\}/g, function(t, a){ return a in deger ? deger[a] : t; }); };
    var nf = function(v, d){ if (!isFinite(v)) return '—'; return v.toLocaleString(M.sayi, {maximumFractionDigits: d == null ? 0 : d, minimumFractionDigits: 0}); };
    var gram = function(v, d){ return yaz(M.gram, {n: nf(v, d)}); };
    var lira = function(v){ if (!isFinite(v)) return '—'; return yaz(M.lira, {n: v.toLocaleString(M.sayi, {minimumFractionDigits: 2, maximumFractionDigits: 2})}); };
    var adet = function(n){
      var t = M.adet.other;
      if (k.dil !== 'tr' && window.Intl && Intl.PluralRules) t = M.adet[new Intl.PluralRules(k.dil).select(n)] || t;
      return yaz(t, {n: nf(n)});
    };
    var num = function(id){ var el = $(id); if (!el) return 0; var v = parseFloat(String(el.value).replace(',', '.')); return isFinite(v) ? v : 0; };
    var dinle = function(idler, is){ idler.forEach(function(id){ var el = $(id); if (el){ el.addEventListener('input', is); el.addEventListener('change', is); } }); };

    /* ---------- Yazı boyutu ---------- */
    var boylar = ['s', 'm', 'l'];
    $('fsBtn').addEventListener('click', function(){
      var y = boylar[(boylar.indexOf(html.getAttribute('data-fs')) + 1) % boylar.length];
      html.setAttribute('data-fs', y); depo.koy('cas-fs', y); k.tabloIpucu();
    });

    /* ---------- Dil menüsü ---------- */
    var dilKutu = $('dil'), dilBtn = k.dilBtn = $('dilBtn'), dilMenu = $('dilMenu');
    k.menuAcik = function(){ return !dilMenu.hidden; };
    k.menuKapat = function(odak){ if (dilMenu.hidden) return; dilMenu.hidden = true; dilBtn.setAttribute('aria-expanded', 'false'); if (odak) dilBtn.focus({ preventScroll: true }); };
    function menuAc(){ dilMenu.hidden = false; dilBtn.setAttribute('aria-expanded', 'true'); }
    dilBtn.addEventListener('click', function(){ if (dilMenu.hidden) menuAc(); else k.menuKapat(); });
    dilKutu.addEventListener('keydown', function(e){
      if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
      e.preventDefault(); if (dilMenu.hidden) menuAc();
      var l = dizi(dilMenu.querySelectorAll('a')), i = l.indexOf(document.activeElement);
      l[i < 0 ? (e.key === 'ArrowDown' ? 0 : l.length - 1) : (i + (e.key === 'ArrowDown' ? 1 : l.length - 1)) % l.length].focus();
    });
    dilKutu.addEventListener('focusout', function(e){ if (e.relatedTarget && !dilKutu.contains(e.relatedTarget)) k.menuKapat(); });
    hepsi('a[data-dil]').forEach(function(a){
      a.addEventListener('click', function(e){
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;   /* yeni sekmede açmak isteyen okur */
        e.preventDefault();
        if (a.getAttribute('data-dil') === k.dil){ k.menuKapat(true); return; }
        dileGec(a.getAttribute('data-dil'));
      });
    });

    /* ---------- Çekmece ---------- */
    var drawer = $('drawer'), tocBtn = $('tocBtn');
    drawer.inert = true;
    k.cekmeceKapat = function(sessiz){
      if (!body.classList.contains('drawer-open')) return;
      body.classList.remove('drawer-open'); drawer.inert = true; drawer.setAttribute('aria-hidden', 'true'); tocBtn.setAttribute('aria-expanded', 'false');
      if (!sessiz) tocBtn.focus({ preventScroll: true });
    };
    function cekmeceAc(){
      k.menuKapat();
      body.classList.add('drawer-open'); drawer.inert = false; drawer.setAttribute('aria-hidden', 'false'); tocBtn.setAttribute('aria-expanded', 'true');
      var a = drawer.querySelector('nav a.active') || drawer.querySelector('nav a'); if (a) a.scrollIntoView({ block: 'center' });
      setTimeout(function(){ $('drawerClose').focus(); }, 50);
    }
    tocBtn.addEventListener('click', cekmeceAc);
    $('drawerClose').addEventListener('click', function(){ k.cekmeceKapat(); });
    $('drawerBg').addEventListener('click', function(){ k.cekmeceKapat(); });
    drawer.addEventListener('click', function(e){ if (e.target.closest('nav a')) k.cekmeceKapat(); });

    /* ---------- İlerleme, başa dön ---------- */
    k.prog = $('prog'); k.totop = $('totop');
    k.totop.addEventListener('click', function(){ window.scrollTo({ top: 0, behavior: 'smooth' }); });

    /* ---------- Bölüm takibi ---------- */
    var tbTitle = $('tbTitle'), kapakBaslik = tbTitle.innerHTML;
    var baglar = {}; hepsi('#drawerNav a[href^="#"]').forEach(function(a){ baglar[a.getAttribute('href').slice(1)] = a; });
    var simdi = null, kayit = null;
    function etkin(sec){
      if (!sec || sec === simdi) return; simdi = sec;
      var ch = sec.closest('article.chapter') || sec;
      tbTitle.innerHTML = '<b>' + ch.getAttribute('data-num') + '</b> · ' + ch.getAttribute('data-short');
      Object.keys(baglar).forEach(function(i){ baglar[i].classList.remove('active'); });
      if (baglar[sec.id]) baglar[sec.id].classList.add('active');
      if (baglar[ch.id]) baglar[ch.id].classList.add('active');
      clearTimeout(kayit); kayit = setTimeout(function(){ depo.koy('cas-last', sec.id); }, 800);
    }
    if ('IntersectionObserver' in window){
      var io = new IntersectionObserver(function(l){
        l.forEach(function(en){ if (en.isIntersecting) etkin(en.target.classList.contains('ch-open') ? en.target.closest('article.chapter') : en.target); });
      }, { rootMargin: '-20% 0px -70% 0px' });
      hepsi('article.chapter section[id]').forEach(function(s){ io.observe(s); });
      hepsi('article.chapter .ch-open').forEach(function(h){ io.observe(h); });
      var io2 = new IntersectionObserver(function(l){
        l.forEach(function(en){
          if (!en.isIntersecting) return;
          simdi = null;
          tbTitle.innerHTML = en.target.id === 'kapak' ? kapakBaslik : M.son;
        });
      }, { rootMargin: '0px 0px -60% 0px' });
      if ($('kapak')) io2.observe($('kapak')); if ($('kapanis')) io2.observe($('kapanis'));
    }

    /* ---------- Kaldığınız yer ---------- */
    var toast = $('toast');
    k.toastKapat = function(){ toast.classList.remove('show'); };
    $('toastClose').addEventListener('click', k.toastKapat);
    $('toastLink').addEventListener('click', k.toastKapat);
    k.kaldiginizYer = function(){
      var son = depo.al('cas-last'), hedef = son && !window.location.hash && /^[\w-]+$/.test(son) && $(son);
      if (!hedef) return;
      var h = hedef.querySelector(hedef.matches('article') ? 'h2' : 'h3'), ad = h ? h.textContent.replace(/\s+/g, ' ').trim() : '';
      ad = ad.replace(/^(\d+(?:\.\d+)?)\s*(?=[^\d\s])/, '$1 · ');     // rozet numarası ile başlık arasına ayraç
      if (ad.length > 60) ad = ad.slice(0, 58) + '…';
      $('toastTxt').textContent = yaz(M.kaldiginiz, {bolum: ad});
      $('toastLink').setAttribute('href', '#' + son);
      setTimeout(function(){ if (window.scrollY < 400) toast.classList.add('show'); }, 900);
      setTimeout(k.toastKapat, 12000);
    };

    /* ---------- Kontrol listeleri ---------- */
    hepsi('.checklist[data-key]').forEach(function(liste){
      var anahtar = 'cas-chk-' + liste.getAttribute('data-key');
      var kutular = liste.querySelectorAll('input[type="checkbox"]');
      var kayitli = (depo.al(anahtar) || '').split('');
      function sakla(){ var s = ''; kutular.forEach(function(b){ s += b.checked ? '1' : '0'; }); depo.koy(anahtar, s); }
      kutular.forEach(function(b, i){ b.checked = kayitli[i] === '1'; b.addEventListener('change', sakla); });
      var li = document.createElement('li'), btn = document.createElement('button');
      btn.type = 'button'; btn.className = 'reset'; btn.textContent = M.sifirla;
      btn.addEventListener('click', function(){ kutular.forEach(function(b){ b.checked = false; }); depo.sil(anahtar); });
      li.appendChild(btn); liste.appendChild(li);
    });

    /* ---------- Sorun bulucu ---------- */
    var arama = $('probFinder');
    if (arama){
      var sorunlar = hepsi('details.prob');
      var sade = function(s){
        s = (s || '').replace(/[\u2060'\u2018\u2019\u02bc\u0060\u00b4]/g, '').toLocaleLowerCase(k.dil === 'tr' ? 'tr-TR' : k.dil);
        if (k.dil === 'ar') s = s.replace(/[\u061c\u200e\u200f\u2066-\u2069\u064b-\u0652\u0640]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي').replace(/ؤ/g, 'و').replace(/ئ/g, 'ي');
        return s;
      };
      var dizin = sorunlar.map(function(p){ return sade((p.getAttribute('data-k') || '') + ' ' + p.textContent); });
      arama.addEventListener('input', function(){
        var sozcuk = sade(arama.value.trim()).split(/\s+/).filter(Boolean), bulunan = 0;
        sorunlar.forEach(function(p, i){
          var uyar = sozcuk.every(function(t){ return dizin[i].indexOf(t) > -1; });
          p.classList.toggle('hide', !uyar);
          if (uyar){ bulunan++; if (sozcuk.length) p.open = true; }
        });
        $('probEmpty').style.display = bulunan ? 'none' : 'block';
      });
    }

    /* ---------- Hesaplayıcı: kalıp ---------- */
    function calcKalip(){
      if (!$('kSu')) return;
      var su = num('kSu'), es = num('kEs') / 100, n = Math.max(1, Math.round(num('kAdet')));
      var mum = su * 0.82 * n, wax10 = mum / (1 + es) * 1.10;
      $('kMum').textContent = gram(mum);
      $('kWax10').textContent = gram(wax10);
      $('kEsG').textContent = gram(wax10 * es);
      $('kBoya').textContent = yaz(M.gram, {n: nf(wax10 / 1000 * 0.7, 1) + '–' + nf(wax10 / 1000, 1)});
    }
    dinle(['kSu', 'kEs', 'kAdet'], calcKalip);

    /* ---------- Hesaplayıcı: elimdeki wax ---------- */
    function calcTers(){
      if (!$('tWax')) return;
      var w = num('tWax'), cap = num('tKap'), es = num('tEs') / 100;
      if (cap <= 0) return;
      var n = Math.floor((w * (1 + es)) / cap + 1e-9), toplam = n * cap, kul = toplam / (1 + es), esg = toplam - kul;
      $('tAdet').textContent = adet(n);
      $('tEsG').textContent = gram(esg);
      $('tKul').textContent = gram(kul);
      $('tArt').textContent = gram(Math.max(0, w - kul));
    }
    dinle(['tWax', 'tKap', 'tEs'], calcTers);

    /* ---------- Hesaplayıcı: malzeme ---------- */
    var TUR = { kalip: {es: 8, dok: 'kalip'}, kap: {es: 8, dok: 'kap'}, parafin: {es: 6, dok: 'parafin'}, melt: {es: 10, dok: 'kalip'}, jel: {es: 3, dok: 'jel'} };
    function calcMalzeme(){
      if (!$('mTur')) return;
      var t = $('mTur').value;
      var cap = num('mKap'), n = Math.max(1, Math.round(num('mAdet'))), es = Math.min(num('mEs'), 10) / 100, pay = num('mFire') / 100;
      var toplam = cap * n, wax = toplam / (1 + es) * (1 + pay), st = wax * 10 / 110;
      $('mWax').textContent = gram(wax);
      $('mEsG').textContent = gram(wax * es);
      $('mBoya').textContent = t === 'jel' ? M.cokaz : yaz(M.gram, {n: nf(wax / 1000 * 0.7, 1) + '–' + nf(wax / 1000, 1)});
      $('mDok').textContent = M.dok[TUR[t].dok];
      $('mNot').textContent = yaz(M.not[t], {par: nf(wax - st), st: nf(st)});
    }
    if ($('mTur')){
      $('mEs').value = TUR[$('mTur').value].es;
      $('mTur').addEventListener('change', function(){ $('mEs').value = TUR[$('mTur').value].es; });
    }
    dinle(['mTur', 'mKap', 'mAdet', 'mEs', 'mFire'], calcMalzeme);

    /* ---------- Hesaplayıcı: maliyet ---------- */
    function calcMaliyet(){
      if (!$('cWaxG')) return;
      var wax = num('cWaxG') / 1000 * num('cWaxP'), es = num('cEsG') * num('cEsP') / 100;
      var mal = wax + es + num('cKap') + num('cDiger'), birim = mal + num('cIs');
      var m = num('cMarj') / 100, kom = num('cKom') / 100, payda = 1 - m - kom;
      $('cMal').textContent = lira(mal);
      $('cTop').textContent = lira(birim);
      if (payda <= 0){ $('cFiy').textContent = '—'; $('cKar').textContent = '—'; return; }
      var fiy = birim / payda;
      $('cFiy').textContent = lira(fiy);
      $('cKar').textContent = lira(fiy * (1 - kom) - birim);
    }
    dinle(['cWaxG', 'cWaxP', 'cEsG', 'cEsP', 'cKap', 'cDiger', 'cIs', 'cMarj', 'cKom'], calcMaliyet);

    k.hesapla = function(){ calcKalip(); calcTers(); calcMalzeme(); calcMaliyet(); };
    k.hesapla();

    /* ---------- Ekrana sığmayan tabloların altında "yana kaydırın" yazar ---------- */
    var tablolar = hepsi('.tbl > .scroll');
    k.tabloIpucu = function(){
      var tasan = tablolar.map(function(t){ return t.scrollWidth > t.clientWidth + 2; });
      tablolar.forEach(function(t, i){ t.parentNode.classList.toggle('kayar', tasan[i]); });
    };
    k.tabloIpucu();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(k.tabloIpucu);
  }

  /* =========================================================
     BÜTÜN DİLLERDE ORTAK
     ========================================================= */
  var bekleyen = false;
  function kaydirildi(){
    if (bekleyen) return; bekleyen = true;
    window.requestAnimationFrame(function(){
      var k = kokler[dil], h = html.scrollHeight - window.innerHeight, p = h > 0 ? (window.scrollY / h) * 100 : 0;
      k.prog.style.width = p.toFixed(2) + '%';
      k.totop.classList.toggle('show', window.scrollY > 1200);
      bekleyen = false;
    });
  }
  window.addEventListener('scroll', kaydirildi, { passive: true });
  window.addEventListener('resize', function(){ kokler[dil].tabloIpucu(); });
  document.addEventListener('keydown', function(e){
    if (e.key !== 'Escape') return;
    var k = kokler[dil]; if (k.menuAcik()) k.menuKapat(true); else k.cekmeceKapat();
  });
  document.addEventListener('click', function(e){ if (!e.target.closest('#dil')) kokler[dil].menuKapat(); });

  /* Baskıda açılır kartların hepsi açık olur */
  window.addEventListener('beforeprint', function(){ dizi(document.querySelectorAll('details')).forEach(function(d){ d.setAttribute('data-was', d.open ? '1' : '0'); d.open = true; }); });
  window.addEventListener('afterprint', function(){ dizi(document.querySelectorAll('details[data-was]')).forEach(function(d){ d.open = d.getAttribute('data-was') === '1'; d.removeAttribute('data-was'); }); });

  /* ---------- Başlat ---------- */
  var ilk = kokAl(dil);
  if (dil !== 'tr'){
    kokler.tr.el.parentNode.replaceChild(ilk.el, kokler.tr.el);
    belgeyiAyarla();
    if (!/[?&]lang=/i.test(window.location.search)) adresiYaz();
  }
  kur(ilk);
  html.classList.remove('bekle');
  kaydirildi();
  if (window.location.hash.length > 1){
    var hedef = document.getElementById(decodeURIComponent(window.location.hash.slice(1)));
    if (hedef){
      var hedefeGit = function(){ html.style.scrollBehavior = 'auto'; hedef.scrollIntoView(); html.style.scrollBehavior = ''; };
      hedefeGit();
      var varilan = window.scrollY;
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(function(){ if (Math.abs(window.scrollY - varilan) < 2) hedefeGit(); });
    }
  }
  ilk.kaldiginizYer();
})();
