// Two bands of sugar dust pass at different heights, then the scene settles.
(function () {
  const scene = document.getElementById('scene');
  const loading = document.getElementById('loading');
  const reveal = document.getElementById('reveal');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const air = document.createElement('div');
  air.className = 'candy-breeze';
  air.setAttribute('aria-hidden', 'true');
  scene.appendChild(air);

  const animations = [];
  let inView = false;
  function build() {
    const firstCount = 36;
    const secondCount = 28;
    for (let i = 0; i < firstCount + secondCount; i++) {
      const second = i >= firstCount;
      const n = second ? i - firstCount : i;
      const speck = document.createElement('i');
      speck.className = n % 5 === 0 ? 'breeze-glint' : 'breeze-mote';
      speck.style.top = ((second ? 72 : 30) + Math.sin(n * 2.4) * 12) + '%';
      const size = n % 5 === 0 ? 8 : 3 + n % 3;
      speck.style.width = speck.style.height = size + 'px';
      air.appendChild(speck);

      // Sample the curved path at 12 poses per second, with a blank interval between gusts.
      const count = 34 + n % 5;
      const keys = [];
      for (let frame = 0; frame <= count; frame++) {
        const t = frame / count;
        const x = -6 + 114 * t;
        const y = -14 * t + Math.sin(t * Math.PI * 2 + n * .19) * (second ? 4 : 7);
        const opacity = Math.min(1, t * 7, (1 - t) * 6) * (.7 + .23 * Math.sin(t * 9 + n));
        keys.push({ transform: 'translate(' + x + 'cqw,' + y + 'cqh)', opacity, easing:'steps(1,end)' });
      }
      keys.forEach((key, index) => { key.offset = index / 96; });
      keys.push({offset:1, opacity:0, transform:keys[keys.length - 1].transform});
      const animation = speck.animate(keys, {duration:8000, iterations:Infinity, delay:(second ? 4200 : 180) + n * 24});
      animation.pause();
      animations.push(animation);
    }
  }
  function update() {
    const active = inView && !document.hidden && !reduced.matches && loading.hidden && reveal.hidden;
    air.hidden = !active;
    if (active && !animations.length) build();
    animations.forEach(animation => active ? animation.play() : animation.pause());
  }
  new IntersectionObserver(([entry]) => { inView = entry.isIntersecting; update(); }).observe(scene);
  const observer = new MutationObserver(update);
  [loading, reveal].forEach(el => observer.observe(el, {attributes:true, attributeFilter:['hidden']}));
  reduced.addEventListener('change', update);
  document.addEventListener('visibilitychange', update);
  update();
})();
