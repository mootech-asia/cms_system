(function () {
  'use strict';
  var canvas, context, poster, current, queued, started = 0, frame = -1, raf = 0, visible = true, requestId = 0;
  var cfg = window.EVENT_CONFIG.mascot;
  var columns = cfg.atlas.columns, tileWidth = cfg.atlas.tileWidth, tileHeight = cfg.atlas.tileHeight;
  var partFrames = columns * cfg.atlas.rows;
  var cache = new Map();
  var reduced = matchMedia('(prefers-reduced-motion: reduce)');
  function clip(src) { return cfg.clips[src]; }
  function trim(keep) {
    cache.forEach(function (_, key) { if (cache.size > 2 && key !== keep && (!current || key !== current.src) && (!queued || key !== queued.src)) cache.delete(key); });
  }
  function load(src) {
    if (!cache.has(src)) cache.set(src, Promise.all(clip(src).images.map(function (url) {
      return new Promise(function (resolve, reject) {
        var image = new Image();
        image.decoding = 'async';
        image.onload = function () { image.decode().then(function () { resolve(image); }, reject); };
        image.onerror = reject;
        image.src = url;
      });
    })).then(function (images) { trim(src); return images; }).catch(function (error) { cache.delete(src); throw error; }));
    var pending = cache.get(src);
    cache.delete(src); cache.set(src, pending);
    return pending;
  }
  function stopped() { return document.hidden || !visible || reduced.matches; }
  function draw(i) {
    if ((i === 0 || i === current.frameCount - 1) && poster.complete && poster.naturalWidth) context.drawImage(poster, 0, 0, 600, 750);
    else {
      var local = i % partFrames;
      context.drawImage(current.images[Math.floor(i / partFrames)], local % columns * tileWidth, Math.floor(local / columns) * tileHeight, tileWidth, tileHeight, 0, 0, 600, 750);
    }
    canvas.dataset.frame = String(i);
  }
  function tick(time) {
    raf = 0;
    if (stopped() || !current) { if (current && frame !== 0) { draw(0); frame = 0; } return; }
    if (!started) started = time;
    var elapsed = time - started;
    if (elapsed >= current.durationMs) {
      if (queued) {
        // A late animation callback can jump past the outgoing anchor. Paint it
        // before starting the next clock, even after a long main-thread stall.
        if (frame !== current.frameCount - 1) {
          frame = current.frameCount - 1;
          draw(frame);
          raf = requestAnimationFrame(tick);
          return;
        }
        current = queued;
        queued = null;
        canvas.dataset.clip = current.src;
        trim(current.src);
        elapsed = 0;
        frame = -1;
      } else {
        elapsed %= current.durationMs;
      }
      started = time - elapsed;
    }
    var i = Math.min(current.frameCount - 1, Math.floor(elapsed * current.frameCount / current.durationMs));
    if (i !== frame) { draw(i); frame = i; }
    raf = requestAnimationFrame(tick);
  }
  function resume() {
    cancelAnimationFrame(raf); raf = 0; started = 0; frame = -1;
    if (current) draw(0);
    if (!stopped() && current) raf = requestAnimationFrame(tick);
  }
  window.ChristmasActor = {
    load: load,
    init: function () {
      canvas = document.getElementById('mascotCanvas'); context = canvas.getContext('2d');
      poster = document.getElementById('mascot');
      // Every tile covers the whole canvas. Copy its color and alpha together.
      context.globalCompositeOperation = 'copy';
      new IntersectionObserver(function (entries) {
        var inView = entries[0].isIntersecting && entries[0].intersectionRatio >= .3;
        if (visible !== inView) {
          visible = inView;
          resume();
        }
      }, { threshold: [0, .3] }).observe(canvas);
      document.addEventListener('visibilitychange', resume);
      reduced.addEventListener('change', resume);
    },
    request: async function (src) {
      var token = ++requestId;
      queued = null;
      try {
        var images = await load(src);
        if (token !== requestId) return;
        var metadata = clip(src);
        var next = { src: src, images: images, frameCount: metadata.frameCount, durationMs: metadata.durationMs };
        trim(src);
        poster.hidden = true; canvas.hidden = false;
        if (!current || stopped()) { current = next; queued = null; canvas.dataset.clip = src; resume(); }
        else queued = next;
        trim(src);
      } catch (error) {
        if (!current) { canvas.hidden = true; poster.hidden = false; }
      }
    }
  };
})();
