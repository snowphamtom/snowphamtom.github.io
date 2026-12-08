/* Sequestered Yeti gallery: poster-first loops. A video only loads when it is near the viewport,
   never under reduced motion or Save-Data, pauses offscreen, and every loop has a pause control. */
(function(){
  var rm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var sd = navigator.connection && navigator.connection.saveData;
  if (rm || sd) { document.querySelectorAll('.mtoggle').forEach(function(b){ b.hidden = true; }); return; }
  var paused = false;
  try { paused = sessionStorage.getItem('sy-motion') === 'off'; } catch(e){}
  var vids = [].slice.call(document.querySelectorAll('video[data-src]'));
  var small = innerWidth < 760;
  function load(v){ if (!v.src) { v.src = (small && v.dataset.srcSm) ? v.dataset.srcSm : v.dataset.src; v.addEventListener('playing', function(){ v.classList.add('on'); }, {once:true}); } }
  function play(v){ if (paused) return; load(v); var p = v.play(); if (p && p.catch) p.catch(function(){}); }
  var io = new IntersectionObserver(function(es){
    es.forEach(function(e){ var v = e.target; if (e.isIntersecting) play(v); else if (v.src) v.pause(); });
  }, {rootMargin:'200px 0px'});
  function start(){ vids.forEach(function(v){ io.observe(v); }); }
  if (document.readyState === 'complete') setTimeout(start, 300); else addEventListener('load', function(){ setTimeout(start, 300); });
  var ICON_P = '<svg viewBox="0 0 16 16" aria-hidden="true"><rect x="3" y="2" width="3.5" height="12" rx="1" fill="currentColor"/><rect x="9.5" y="2" width="3.5" height="12" rx="1" fill="currentColor"/></svg>';
  var ICON_G = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2.5v11l9-5.5z" fill="currentColor"/></svg>';
  function sync(){ document.querySelectorAll('.mtoggle').forEach(function(b){ b.innerHTML = paused ? ICON_G : ICON_P; b.setAttribute('aria-label', paused ? 'Play motion' : 'Pause motion'); b.setAttribute('aria-pressed', paused ? 'true' : 'false'); }); }
  document.querySelectorAll('.mtoggle').forEach(function(b){ b.addEventListener('click', function(ev){ ev.preventDefault(); ev.stopPropagation();
    paused = !paused; try { sessionStorage.setItem('sy-motion', paused ? 'off' : 'on'); } catch(e){}
    vids.forEach(function(v){ if (paused) { if (v.src) v.pause(); } else { var r = v.getBoundingClientRect(); if (r.bottom > 0 && r.top < innerHeight) play(v); } });
    sync(); }); });
  sync();
  /* interactive pieces open in place */
  document.querySelectorAll('[data-enter]').forEach(function(btn){ btn.addEventListener('click', function(){
    var m = btn.parentElement, f = document.createElement('iframe');
    f.src = btn.dataset.enter; f.title = btn.dataset.title || 'Interactive piece'; f.allow = 'autoplay; fullscreen'; f.setAttribute('allowfullscreen', '');
    m.appendChild(f); btn.remove(); f.focus();
  }); });
})();
