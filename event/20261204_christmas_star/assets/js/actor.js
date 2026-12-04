(function () {
  'use strict';
  var canvas, context, poster, current, queued, started = 0, frame = -1, raf = 0, visible = true, requestId = 0, base;
  var cache = new Map();
  var reduced = matchMedia('(prefers-reduced-motion: reduce)');
  function trim(keep) {
    cache.forEach(function (_, key) { if (cache.size > 3 && key !== keep && (!current || key !== current.src) && (!queued || key !== queued.src)) cache.delete(key); });
  }
  function load(src) {
    if (!cache.has(src)) cache.set(src, new Promise(function (resolve, reject) {
      var image = new Image();
      image.onload = function () { image.decode().then(function () { resolve(image); }, reject); };
      image.onerror = reject;
      image.src = src;
    }).then(function (image) { trim(src); return image; }).catch(function (error) { cache.delete(src); throw error; }));
    var pending = cache.get(src);
    cache.delete(src); cache.set(src, pending);
    return pending;
  }
  function stopped() { return document.hidden || !visible || reduced.matches; }
  function draw(image, i) {
    context.clearRect(0, 0, 600, 750);
    if ((i === 0 || i === 23) && base && base.complete && base.naturalWidth) { context.drawImage(base, 0, 0, 600, 750); canvas.dataset.frame = String(i); return; }
    context.drawImage(image, i % 6 * 600, Math.floor(i / 6) * 750, 600, 750, 0, 0, 600, 750);
    canvas.dataset.frame = String(i);
  }
  function tick(time) {
    raf = 0;
    if (stopped() || !current) { if (current && frame !== 0) { draw(current.image, 0); frame = 0; } return; }
    if (!started) started = time;
    var elapsed = time - started;
    if (elapsed >= 2000) {
      // All atlases share the same endpoint; only change clips at the wrapped boundary.
      started += Math.floor(elapsed / 2000) * 2000;
      if (queued) { current = queued; queued = null; canvas.dataset.clip = current.src; }
      elapsed = time - started;
    }
    var i = Math.min(23, Math.floor(elapsed * 12 / 1000));
    if (i !== frame) { draw(current.image, i); frame = i; }
    raf = requestAnimationFrame(tick);
  }
  function resume() {
    cancelAnimationFrame(raf); raf = 0; started = 0; frame = -1;
    if (current) draw(current.image, 0);
    if (!stopped() && current) raf = requestAnimationFrame(tick);
  }
  window.ChristmasActor = {
    load: load,
    init: function () {
      canvas = document.getElementById('mascotCanvas'); context = canvas.getContext('2d');
      poster = document.getElementById('mascot');
      base = new Image(); base.src = window.EVENT_CONFIG.mascot.poster;
      new IntersectionObserver(function (entries) { visible = entries[0].isIntersecting && entries[0].intersectionRatio >= .3; resume(); }, { threshold: [0, .3] }).observe(canvas);
      document.addEventListener('visibilitychange', resume);
      reduced.addEventListener('change', resume);
    },
    request: async function (src) {
      var token = ++requestId;
      try {
        var image = await load(src);
        if (token !== requestId) return;
        var next = { src: src, image: image };
        // Bound decoded atlas memory while retaining current and queued clips.
        trim(src);
        poster.hidden = true; canvas.hidden = false;
        if (!current || stopped()) { current = next; queued = null; canvas.dataset.clip = src; resume(); }
        else queued = next;
      } catch (error) {
        if (!current) { canvas.hidden = true; poster.hidden = false; }
      }
    }
  };
})();
