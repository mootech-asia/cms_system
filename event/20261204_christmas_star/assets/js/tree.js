(function () {
  'use strict';

  var cfg = window.EVENT_CONFIG;
  var I18n = window.EventI18n;
  var Sound = window.EventSound;
  var t = I18n.t;
  var pick = I18n.pick;
  var content = window.EventStore.load();
  var invalid = !window.EventStore.isValid(content);
  var prizes = invalid ? [] : content.prizes;
  var n = prizes.length;
  var PLAYER_KEY = 'event_20261204_christmas_star_player';
  var LABELS_KEY = 'event_20261204_christmas_star_labels';

  var $ = function (id) { return document.getElementById(id); };
  var stage = $('stage');
  var disc = $('wheelDisc');
  var btnSpin = $('btnSpin');
  var modal = $('resultModal');
  var toast = $('toast');
  var mascot = $('mascot');

  var encodePlayer = window.createPlayerEncoder();
  var player = loadPlayer();
  var recordPager = window.createRecordPager($('recordList'), t, renderRecords);
  var spinning = false;
  var toastTimer = null;
  var idleTimer = null;
  var idleIndex = 0;
  var mascotState = 'idle';
  var lastPrize = null;
  var resultIndex = 0, winIndex = 0, chaseTimer = 0, chaseStarted = 0;
  window.ChristmasActor.init();
  var autoResults = null;
  var autoRemaining = 0;
  var autoTotal = 0;
  var autoFast = false;
  var spinFinish = null;
  var resultFinish = null;
  var spinTimer = null;
  var resultTimer = null;
  var resultPending = false;
  var resultArtCache = {};

  function loadResultArt(src, priority) {
    if (!src) return Promise.resolve(true);
    var url = new URL(src, document.baseURI).href;
    var entry = resultArtCache[url];
    if (!entry || entry.failed) {
      var image = new Image();
      entry = { image: image, failed: false };
      resultArtCache[url] = entry;
      entry.promise = new Promise(function (resolve) {
        image.onload = function () {
          var decoded = image.decode ? image.decode() : Promise.resolve();
          decoded.then(function () { resolve(true); }, function () { entry.failed = true; resolve(false); });
        };
        image.onerror = function () { entry.failed = true; resolve(false); };
      });
      image.decoding = 'async';
      image.fetchPriority = priority;
      image.src = url;
    } else entry.image.fetchPriority = priority;
    return entry.promise;
  }

  function prepareResultArt(priority, prize) {
    if (prize && prize.icon) loadResultArt(prize.icon, priority);
    return Promise.all([
      loadResultArt(pick(cfg.images.modalBg), priority),
      loadResultArt(pick(cfg.images.btnPrimary), priority)
    ]).then(function (ready) { return ready.every(Boolean); });
  }

  function waitForResultArt(prize) {
    return new Promise(function (resolve) {
      var timer = setTimeout(function () { resolve(false); }, 5000);
      prepareResultArt('high', prize).then(function (ready) { clearTimeout(timer); resolve(ready); });
    });
  }

  function autoCount() { return Math.min(10, Math.max(0, Math.trunc(player.chances))); }

  function renderAutoControls() {
    var maximum = Math.min(10, Math.max(0, Math.trunc(player.chances)));
    btnSpin.disabled = spinning || resultPending || !modal.hidden || !maximum || !n;
    btnSpin.textContent = t('spin.text');
    btnSpin.classList.toggle('is-disabled', resultPending || player.chances <= 0 || !n);
    $('btnAutoSpin').disabled = spinning || resultPending || !modal.hidden || player.chances <= 0 || !n;
    $('btnAutoSpin').textContent = autoResults && spinning
      ? t('auto.progress', { n: autoResults.length + 1, total: autoTotal }) : t('auto.start', { n: autoCount() });
    $('btnSkipSpin').hidden = false;
    $('btnSkipSpin').disabled = !spinning;
  }

  function autoSpin() {
    if (spinning || resultPending || !modal.hidden || player.chances <= 0 || !n) return;
    autoResults = [];
    autoTotal = autoCount();
    resultIndex = 0;
    autoRemaining = autoTotal;
    autoFast = false;
    spin(true);
  }

  function skipSpin() {
    if (!spinning) return;
    Sound.stopSpin();
    window.ChristmasActor.skipAnticipation();
    if (autoResults) autoFast = true;
    if (spinFinish) spinFinish();
    if (resultFinish) resultFinish();
  }

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  // 後台改過內容（updatedAt 變了）就重發次數，避免沿用舊獎項的紀錄。
  function loadPlayer() {
    try {
      var s = JSON.parse(localStorage.getItem(PLAYER_KEY));
      if (s && s.version === content.updatedAt && typeof s.chances === 'number' && Array.isArray(s.records)) return s;
    } catch (e) { /* localStorage 不可用時退回記憶體狀態 */ }
    return freshPlayer();
  }

  function freshPlayer() {
    return { version: content.updatedAt, chances: Number(content.freeSpins) || 0, records: [] };
  }

  function savePlayer() {
    try { localStorage.setItem(PLAYER_KEY, encodePlayer(player)); } catch (e) { /* 同上 */ }
  }

  // 版面元件圖（徽章、卡片框…）以 CSS 變數 --ev-img-<key> 提供給 event.css；沒設定的 key 走 CSS 預設樣式
  function applyImageVars() {
    var root = document.documentElement.style;
    Object.keys(cfg.images).forEach(function (key) {
      var src = pick(cfg.images[key]);
      // CSS 變數裡的 url() 會以「使用它的樣式表」為基準解析相對路徑，所以先轉成絕對網址
      if (typeof src === 'string' && src) root.setProperty('--ev-img-' + key, 'url("' + new URL(src, document.baseURI).href + '")');
    });
  }

  function applyImages() {
    applyImageVars();
    document.querySelectorAll('[data-img]').forEach(function (el) {
      var key = el.getAttribute('data-img');
      var src = pick(cfg.images[key]);
      if (!src) return;
      if (el.tagName === 'IMG') { el.decoding = 'async'; el.src = src; }
      else el.style.backgroundImage = 'url("' + src + '")';
    });
  }

  function renderTree() { renderGiftLabels(); }

  function renderGiftLabels() {
    var groups = [[], [], []];
    $('wheelLabels').classList.toggle('is-dense', n > 9);
    var counts = { 3: [1, 1, 1], 4: [1, 1, 2], 5: [1, 2, 2], 6: [2, 2, 2], 7: [2, 2, 3], 8: [2, 3, 3], 9: [3, 3, 3], 10: [3, 3, 4], 11: [3, 4, 4], 12: [3, 4, 5] };
    var count = counts[n];
    // Coordinates are the actual metal hook curls in the 680×800 tree artwork.
    var hooks = [[[230, 289], [339, 291], [441, 289]], [[167, 450], [280, 473], [405, 473], [511, 450]], [[109, 645], [249, 675], [340, 687], [451, 675], [576, 645]]];
    var index = 0;
    count.forEach(function (amount, tier) {
      for (var j = 0; j < amount; j++) {
        var prize = prizes[index], name = String(pick(prize.name));
        var hook = hooks[tier][amount === 1 ? 1 : j];
        var x = hook[0] / 680 * 100, y = hook[1] / 800 * 100;
        groups[tier].push('<li class="cs-gift" data-prize="' + index + '" data-hook="' + hook.join(',') + '" style="left:' + x + '%;top:' + y + '%;--gift-size:15%" title="' + esc(name) + '"><button type="button" class="cs-gift-button" data-prize="' + index + '" aria-label="' + esc(name) + '"><img src="' + esc(cfg.images.gift) + '" alt=""/><span class="cs-gift-number">' + (index + 1) + '</span></button><span class="cs-gift-name">' + esc(name) + '</span></li>');
        index++;
      }
    });
    $('wheelLabels').innerHTML = groups.map(function (items, i) { return '<li class="cs-tier" data-tier="' + i + '"><ol>' + items.join('') + '</ol></li>'; }).join('');
    $('extraTreeHook').toggleAttribute('hidden', count[2] < 3);
  }

  function renderContent() {
    $('period').textContent = content.period ? t('period', { p: content.period }) : '';
    $('rulesTitle').textContent = pick(content.rulesTitle) || t('rules.title');
    var rules = (pick(content.rules) || []).filter(function (r) { return String(r).trim(); });
    $('rulesList').innerHTML = rules.map(function (r) { return '<li>' + esc(r) + '</li>'; }).join('');
    $('rulesList').hidden = !rules.length;
    $('rulesEmpty').hidden = rules.length > 0;
  }

  // 中獎跑馬燈：winners 由後台提供（prize 為獎項索引或 {en,ko,th,zh} 名稱）；內容複製一份讓捲動無縫
  function renderTicker() {
    var rows = Array.isArray(content.winners) ? content.winners : [];
    var sample = !rows.length;
    if (sample) {
      var available = prizes.filter(function (prize) { return !prize.isLose && prize.weight > 0; });
      var names = ['Yu***07', 'Mi***28', 'Ji***16', 'Ha***52', 'Su***39', 'Bo***81'];
      rows = available.length ? names.map(function (name, i) {
        return { name: name, prize: available[i % available.length].name };
      }) : [];
    }
    var group = document.createElement('span');
    group.className = 'cs-ticker-group';
    rows.forEach(function (row) {
      if (!row) return;
      var prize = typeof row.prize === 'number' ? (prizes[row.prize] || {}).name : row.prize;
      if (!row.name || !prize) return;
      var item = document.createElement('span');
      item.className = 'ev-ticker-item';
      item.textContent = t(sample ? 'ticker.sample' : 'ticker.item', { name: row.name, prize: pick(prize) });
      group.append(item);
    });
    var track = $('tickerItems');
    if (!group.childElementCount) { track.textContent = t('ticker.empty'); return; }
    var copy = group.cloneNode(true);
    copy.setAttribute('aria-hidden', 'true');
    track.replaceChildren(group, copy);
  }

  function renderRecords() {
    var list = $('recordList');
    var fragment = document.createDocumentFragment();
    $('recordEmpty').hidden = player.records.length > 0;
    recordPager.slice(player.records).forEach(function (r) {
      var li = document.createElement('li');
      li.className = 'ev-record';
      li.innerHTML = '<span>' + esc(pick(r.name)) + '</span><time>' + esc(r.time) + '</time>';
      fragment.appendChild(li);
    });
    list.replaceChildren($('recordEmpty'), fragment);
  }

  function renderChances() {
    $('chances').textContent = player.chances;
    renderAutoControls();
    btnSpin.classList.toggle('is-disabled', resultPending || player.chances <= 0 || !n);
  }

  function renderAssetLabels() {
    var specs = cfg.assetSpecs;
    document.querySelectorAll('[data-asset]').forEach(function (el) {
      el.textContent = el.getAttribute('data-asset').split(' ').map(function (k) {
        return (specs[k] || k).replace('{locale}', I18n.getLocale()).replace('{state}', mascotState);
      }).join('\n');
    });
  }

  // iframe 嵌入模式另有版面樣式；素材標籤僅在明確開啟時顯示。
  var embedded = (function () { try { return window.self !== window.top; } catch (e) { return true; } })();
  document.documentElement.classList.toggle('is-embedded', embedded);
  function labelsOn() {
    try {
      var v = localStorage.getItem(LABELS_KEY);
      return v === 'on';
    } catch (e) { return false; }
  }

  function renderLabelToggle() {
    var on = document.body.classList.contains('show-asset-labels');
    $('btnLabels').setAttribute('aria-pressed', String(on));
    $('labelsState').textContent = t(on ? 'mock.on' : 'mock.off');
  }

  // 所有吉祥物 GIF 都從同一張基準幀開始、回到同一張結束，且每段長度相同（cfg.mascot.loopMs），
  // 所以切換時等目前這段播完一輪（剛好回到基準幀）再換，畫面不會跳；第一次顯示則立即換。

  // Keep the current frame visible until the requested animation loads successfully.
  // 第一段動畫可用後再依序預載其他動作；省流量模式／2G 改為按需載入。
  function preloadMascots() {
    var net = navigator.connection || {};
    if (net.saveData || /2g/.test(net.effectiveType || '')) return;
    var list = [];
    [cfg.mascot.spinning].concat(cfg.mascot.result, cfg.mascot.idle).filter(Boolean).forEach(function (src) { list = list.concat(cfg.mascot.clips[src].images); });
    list = list.filter(function (url, i) { return list.indexOf(url) === i; });
    // Warm compressed responses; decoding every HD atlas competes with the visible performance.
    (function next(i) { if (i < list.length) fetch(list[i], { cache: 'force-cache' }).then(function (response) { return response.arrayBuffer(); }).catch(function () {}).then(function () { next(i + 1); }); })(0);
  }

  function showMascot(src, state) {
    mascotState = state;
    window.ChristmasActor.request(src);
    renderAssetLabels();
  }

  function setMascot(state) {
    clearTimeout(idleTimer);
    if (state === 'idle') {
      var i = idleIndex % cfg.mascot.idle.length;
      var src = cfg.mascot.idle[i];
      showMascot(src, src.split('/').pop().replace(/\.[a-z]+$/, ''));
      idleTimer = setTimeout(function () {
        idleIndex++;
        setMascot('idle');
      }, cfg.idleSwapMs);
    } else {
      // 「失望」動作還沒交付時先用「慶祝」那段
      var key = state === 'lose' && !cfg.mascot.lose ? 'result' : state;
      var clip = key === 'result' ? cfg.mascot.result[winIndex++ % cfg.mascot.result.length] : cfg.mascot[key];
      showMascot(clip, state);
    }
  }

  function finishChase(index) {
    clearTimeout(chaseTimer); chaseTimer = 0;
    document.querySelectorAll('.cs-gift').forEach(function (el) { el.classList.toggle('is-lit', Number(el.dataset.prize) === index); });
    stage.dataset.winner = String(index);
  }
  function startChase(index, duration) {
    clearTimeout(chaseTimer);
    document.querySelectorAll('.cs-gift').forEach(function (el) { el.classList.remove('is-lit'); });
    chaseStarted = performance.now();
    if (!duration || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var step = 0;
    function next() {
      var progress = Math.min(1, (performance.now() - chaseStarted) / duration);
      var active = progress > 0.9 ? index : step++ % n;
      if (!document.hidden) document.querySelectorAll('.cs-gift').forEach(function (el) { el.classList.toggle('is-lit', Number(el.dataset.prize) === active); });
      if (progress < 1) chaseTimer = setTimeout(next, 45 + Math.pow(progress, 3) * 240);
    }
    next();
  }

  function setStage(state) {
    if (state === 'idle') document.querySelectorAll('.cs-gift').forEach(function (el) { el.classList.remove('is-lit'); });
    stage.classList.toggle('is-spinning', state === 'spinning');
    stage.classList.toggle('is-result', state === 'result');
  }

  function pickIndex() {
    var total = prizes.reduce(function (s, p) { return s + Number(p.weight); }, 0);
    var r = Math.random() * total;
    for (var i = 0; i < n; i++) {
      r -= Number(prizes[i].weight);
      if (r < 0) return i;
    }
    return n - 1;
  }

  function showToast(text) {
    toast.textContent = text;
    toast.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.hidden = true; }, 2200);
  }

  function now() {
    var d = new Date();
    var p = function (x) { return String(x).padStart(2, '0'); };
    return d.getFullYear() + '/' + p(d.getMonth() + 1) + '/' + p(d.getDate()) + ' ' + p(d.getHours()) + ':' + p(d.getMinutes());
  }

  function pressFeedback() {
    btnSpin.classList.add('is-pressing');
    setTimeout(function () { btnSpin.classList.remove('is-pressing'); }, 140);
    // Vibration is optional: unsupported or denied devices retain visual feedback.
    try {
      if (typeof navigator.vibrate === 'function') navigator.vibrate(18);
    } catch (e) { /* The draw must not depend on device haptics. */ }
  }

  function spin(fromAuto) {
    if (spinning || resultPending || !modal.hidden || (autoResults && fromAuto !== true)) return;
    if (!n) { showToast(t('toast.noPrizes')); return; }
    if (player.chances <= 0) { showToast(t('toast.noChances')); return; }

    prepareResultArt('high');
    if (!autoFast) pressFeedback();
    var idx = pickIndex();
    var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var duration = autoFast ? 0 : reduced ? 600 : cfg.spinDurationMs;

    spinning = true;
    player.chances -= 1;
    savePlayer();
    renderChances();
    btnSpin.setAttribute('aria-busy', 'true');
    if (!autoFast) { setStage('spinning'); setMascot('spinning'); }
    renderAutoControls();
    if (!autoFast) Sound.drumroll(duration);

    startChase(idx, duration);
    disc.dataset.selected = String(idx);

    // Completion callbacks are cleared before settling so Skip cannot award twice.
    spinFinish = function () {
      if (!spinFinish) return;
      spinFinish = null;
      clearTimeout(spinTimer);
      finishChase(idx);
      var prize = prizes[idx];
      if (!autoFast) setStage('result');
      setMascot('result');
      if (!autoFast) Sound.finale(prize.isLose);
      if (prize.isLose) player.chances += 1;
      player.records.push({ name: prize.name, time: now() });
      savePlayer();
      renderChances();
      if (!autoFast) renderRecords();
      resultFinish = function () {
        if (!resultFinish) return;
        resultFinish = null;
        clearTimeout(resultTimer);
        spinning = false;
        btnSpin.removeAttribute('aria-busy');
        if (autoResults) {
          autoResults.push(prize);
          autoRemaining -= 1;
          if (autoRemaining > 0 && player.chances > 0) {
            spin(true);
            return;
          }
        }
        if (autoFast) { renderRecords(); setStage('result'); }
        openModal(prize);
        renderAutoControls();
      };
      if (autoFast) resultFinish();
      else resultTimer = setTimeout(resultFinish, cfg.resultHoldMs);
    };
    spinTimer = setTimeout(spinFinish, duration ? duration + 50 : 0);
  }

  function renderModal() {
    if (!lastPrize) return;
    var results = autoResults || [lastPrize];
    resultIndex = Math.min(resultIndex, results.length - 1);
    var prize = results[resultIndex];
    var summary = $('autoResults');
    summary.replaceChildren();
    summary.hidden = !autoResults;
    if (autoResults) autoResults.forEach(function (entry) { var li = document.createElement('li'); li.textContent = pick(entry.name); summary.appendChild(li); });
    $('resultTitle').textContent = t(prize.isLose ? 'modal.lose' : 'modal.win');
    $('resultName').hidden = false;
    $('resultName').textContent = pick(prize.name);
    $('resultName').title = pick(prize.name);
    $('resultIcon').hidden = !prize.icon;
    if (prize.icon) $('resultIcon').src = prize.icon;
    $('btnClose').textContent = t(autoResults ? 'modal.collectAll' : prize.isLose ? 'modal.ok' : 'modal.claim');
    $('resultPager').hidden = results.length < 2;
    $('resultPage').textContent = (resultIndex + 1) + ' / ' + results.length;
    $('btnPrev').disabled = resultIndex === 0;
    $('btnNext').disabled = resultIndex === results.length - 1;
  }

  function syncRewardRopes() {
    if (modal.hidden) return;
    modal.style.setProperty('--cs-rope-length', Math.max(0, modal.getBoundingClientRect().top - stage.getBoundingClientRect().top) + 'px');
  }
  window.addEventListener('resize', syncRewardRopes);

  async function openModal(prize) {
    resultPending = true;
    btnSpin.setAttribute('aria-busy', 'true');
    renderAutoControls();
    var ready = await waitForResultArt(prize);
    modal.querySelector('.ev-modal-box').classList.toggle('is-art-fallback', !ready);
    lastPrize = prize;
    resultIndex = 0;
    renderModal();
    resultPending = false;
    btnSpin.removeAttribute('aria-busy');
    modal.hidden = false;
    syncRewardRopes();
    stage.classList.add('has-reward');
    modal.scrollIntoView({ block: 'nearest', behavior: 'auto' });
    renderAutoControls();
    Sound.reward(autoResults ? !autoResults.some(function (result) { return !result.isLose; }) : prize.isLose);
    $('btnClose').focus({ preventScroll: true });
  }

  function closeModal() {
    modal.hidden = true;
    stage.classList.remove('has-reward');
    autoResults = null;
    autoFast = false;
    renderAutoControls();
    setStage('idle');
    setMascot('idle');
    Sound.stopReward();
    Sound.bgmDuck(false);
    btnSpin.focus();
  }

  function renderSound() {
    var on = Sound.isEnabled();
    $('btnSound').setAttribute('aria-pressed', String(on));
    $('btnSound').setAttribute('aria-label', t(on ? 'sound.off' : 'sound.on'));
    $('soundIcon').src = on ? cfg.images.soundOn : cfg.images.soundOff;
  }

  function renderLocale() {
    var skin = cfg.skins[cfg.activeSkin];
    if (skin && skin.strings && skin.strings['title.alt']) document.title = t('title.alt');
    applyImages();
    if (n) renderGiftLabels();
    renderContent();
    renderTicker();
    renderRecords();
    renderSound();
    renderAutoControls();
    renderModal();
    renderLabelToggle();
    renderAssetLabels();
  }

  function enabledControl(target) {
    var control = target.closest('button, a[href], [role="button"]');
    return control && !control.matches(':disabled, [aria-disabled="true"]') ? control : null;
  }
  document.addEventListener('pointerover', function (event) {
    if (event.pointerType === 'touch') return;
    var control = enabledControl(event.target);
    if (control && !control.contains(event.relatedTarget)) Sound.hover();
  });
  // Capture before a pager disables the arrow that was just activated.
  document.addEventListener('click', function (event) {
    var control = enabledControl(event.target);
    if (control && control.id !== 'btnSound') Sound.click();
  }, true);
  $('wheelLabels').addEventListener('click', function (event) { var button = event.target.closest('.cs-gift-button'); if (button) showToast(pick(prizes[Number(button.dataset.prize)].name)); });
  $('btnPrev').addEventListener('click', function () { resultIndex--; renderModal(); });
  $('btnNext').addEventListener('click', function () { resultIndex++; renderModal(); });
  btnSpin.addEventListener('click', function () { spin(); });
  $('btnAutoSpin').addEventListener('click', autoSpin);
  $('btnSkipSpin').addEventListener('click', skipSpin);
  $('btnClose').addEventListener('click', closeModal);
  modal.addEventListener('click', function (e) { if (e.target === modal) closeModal(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !modal.hidden) closeModal(); });
  $('btnSound').addEventListener('click', function () {
    Sound.setEnabled(!Sound.isEnabled());
    if (Sound.isEnabled()) Sound.click();
    renderSound();
  });
  $('btnLabels').addEventListener('click', function () {
    var on = !document.body.classList.contains('show-asset-labels');
    document.body.classList.toggle('show-asset-labels', on);
    try { localStorage.setItem(LABELS_KEY, on ? 'on' : 'off'); } catch (e) { /* 只在本次頁面生效 */ }
    renderLabelToggle();
  });
  $('btnReset').addEventListener('click', function () {
    if (spinning || resultPending) return;
    player = freshPlayer();
    player.chances = cfg.mockResetSpins;
    savePlayer();
    renderChances();
    renderRecords();
    showToast(t('toast.reset', { n: player.chances }));
  });
  // 獎項數量預覽（內部用）：獎項本來就由後台決定、扇區由程式依數量畫出；這裡只在本分頁暫時增減，
  // 方便看 3～12 項時盤面的樣子。快捷鍵 Ctrl+Alt+↑／↓（Mac：Control+Option+↑／↓），內部面板也有按鈕。
  // 減少＝取前 N 項；增加＝補上「Prize N」假獎項（圖示沿用現有獎項輪流）。不會寫回後台。
  var PRIZE_PREVIEW_KEY = 'event-christmas-star-prize-preview';
  var basePrizes = prizes.slice();
  function previewPrizes(count) {
    var list = basePrizes.slice(0, count);
    for (var k = list.length; k < count; k++) {
      var src = basePrizes[k % basePrizes.length] || {};
      list.push({ name: I18n.all('mock.prize', { n: k + 1 }), icon: src.icon, weight: 10, isLose: false, preview: true });
    }
    return list;
  }
  function setPrizeCount(count, silent) {
    if (!basePrizes.length || spinning || resultPending || !modal.hidden) return;
    var lim = cfg.prizeLimits;
    if (count < lim.min || count > lim.max) {
      if (!silent) showToast(t('toast.prizeLimit', { min: lim.min, max: lim.max }));
      return;
    }
    prizes = previewPrizes(count);
    n = prizes.length;
    renderTree();
    renderTicker();
    $('panelPrizeCount').textContent = n;
    try { sessionStorage.setItem(PRIZE_PREVIEW_KEY, String(n)); } catch (e) { /* 只在本次頁面生效 */ }
    if (!silent) showToast(t('toast.prizes', { n: n }));
  }
  document.addEventListener('keydown', function (e) {
    if (!e.ctrlKey || !e.altKey || e.metaKey || e.shiftKey) return;
    if (e.code !== 'ArrowUp' && e.code !== 'ArrowDown') return;
    var el = e.target;
    if (el && (el.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName))) return;
    e.preventDefault();
    setPrizeCount(n + (e.code === 'ArrowUp' ? 1 : -1));
  });
  $('panelPrizeCount').textContent = n;
  // 內部面板（獎項數、重設次數、換圖標籤）平常隱藏（老闆／客戶看不到）；手機與電腦同一個面板、同樣叫法：
  // 畫面同一個位置連點三下（手指或滑鼠）。本分頁內記住狀態。
  // 連點判斷：每一下和前一下相隔 0.5 秒內、相距 40px 內就累計（一般人連點三下約 0.6～1 秒，
  // 不能用「三下總共幾秒內」判斷）；點在按鈕、連結、輸入框上不算，避免誤觸抽獎或關閉彈窗。
  var MOCK_KEY = 'event-christmas-star-mock-tools';
  var panel = $('prizePanel');
  function setPanel(open) {
    panel.hidden = !open;
    try { sessionStorage.setItem(MOCK_KEY, open ? 'on' : 'off'); } catch (e) { /* 只在本次頁面生效 */ }
    if (open) panel.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
  }
  try { panel.hidden = sessionStorage.getItem(MOCK_KEY) !== 'on'; } catch (e) { /* 預設隱藏 */ }
  var taps = [];
  document.addEventListener('pointerup', function (e) {
    if (e.target.closest('button, a, input, select, textarea, label, [role="button"], #prizePanel')) { taps = []; return; }
    var now = performance.now();
    var last = taps[taps.length - 1];
    if (!last || now - last.t > 500 || Math.abs(last.x - e.clientX) > 40 || Math.abs(last.y - e.clientY) > 40) taps = [];
    taps.push({ t: now, x: e.clientX, y: e.clientY });
    if (taps.length >= 3) { taps = []; setPanel(panel.hidden); }
  });
  $('panelPrizeMore').addEventListener('click', function () { setPrizeCount(n + 1); });
  $('panelPrizeLess').addEventListener('click', function () { setPrizeCount(n - 1); });
  $('panelPrizeClose').addEventListener('click', function () { setPanel(false); });
  try {
    var savedCount = Number(sessionStorage.getItem(PRIZE_PREVIEW_KEY));
    if (savedCount && savedCount !== n) setPrizeCount(savedCount, true);
  } catch (e) { /* 預設用後台數量 */ }

  document.addEventListener('ev:locale', renderLocale);
  document.addEventListener('ev:skin', function () { if (n) renderTree(); });
  window.EventShare.init(showToast);
  // Only the current locale and first-screen art gate interaction.
  function runLoading() {
    var overlay = $('loading');
    var urls = {};
    var keys = ['loadingEmblem', 'stageBg', 'title', 'stageFloor', 'spotlight', 'lightPool',
      'tree', 'gift',
      'btnGo', 'bulbOn', 'bulbOff', 'periodBadge', 'chancesBadge', 'tickerBar',
      'share', 'soundOn'];
    function add(src) { if (typeof src === 'string' && src) urls[new URL(src, document.baseURI).href] = true; }
    keys.forEach(function (key) { add(pick(cfg.images[key])); });
    add(cfg.mascot.poster);
    prizes.forEach(function (p) { add(p.icon); });
    var list = Object.keys(urls);
    var done = 0;
    var finished = false;
    var deadline;
    var failed = false;
    var retry = document.createElement('button'); retry.type = 'button'; retry.className = 'cs-retry'; retry.textContent = t('loading.retry'); retry.hidden = true; overlay.querySelector('.ev-loading-box').appendChild(retry);
    retry.addEventListener('click', function () { retry.remove(); runLoading(); });
    function render() {
      var pct = list.length ? Math.round(done / list.length * 100) : 100;
      $('loadingFill').style.width = pct + '%';
      $('loadingPct').textContent = pct + '%';
      $('loadingProgress').setAttribute('aria-valuenow', pct);
    }
    function finish() {
      if (finished || failed) return;
      finished = true;
      clearTimeout(deadline);
      overlay.hidden = true;
      document.body.classList.remove('is-loading');
      stage.inert = false;
      document.querySelector('.ev-info').inert = false;
      prepareResultArt('low');
      if (window.requestIdleCallback) requestIdleCallback(Sound.preloadFeedback, { timeout: 3000 });
      else setTimeout(Sound.preloadFeedback, 500);
      // Start the first animation after the stage is usable, then warm later states serially.
      setMascot('idle');
      window.ChristmasActor.load(cfg.mascot.idle[0]).then(function () {
        if (window.requestIdleCallback) requestIdleCallback(preloadMascots, { timeout: 4000 });
        else setTimeout(preloadMascots, 1000);
      }).catch(function () {});
    }
    if (!overlay) { setMascot('idle'); return; }
    document.body.classList.add('is-loading');
    stage.inert = true;
    document.querySelector('.ev-info').inert = true;
    render();
    if (!list.length) { finish(); return; }
    // A stalled image must not trap the user behind the loading screen.
    function failure() { if (finished) return; clearTimeout(deadline); failed = true; retry.hidden = false; $('loadingTitle').textContent = t('loading.failed'); }
    deadline = setTimeout(failure, 20000);
    list.forEach(function (src) {
      var img = new Image();
      img.decoding = 'async';
      img.onload = function () {
        img.decode().then(function () { done += 1; render(); if (done === list.length) finish(); }, failure);
      };
      img.onerror = failure;
      img.src = src;
    });
  }
  // 支援的瀏覽器（Android 全螢幕／已安裝）直接鎖直向；不支援時由 .ev-rotate 提示層處理
  try {
    if (screen.orientation && screen.orientation.lock) screen.orientation.lock('portrait').catch(function () {});
  } catch (e) { /* 不支援 */ }

  document.body.classList.toggle('show-asset-labels', labelsOn());
  I18n.renderSwitcher($('langSwitch'));
  if (n) renderTree();
  else $('wheelEmpty').hidden = false;
  renderChances();
  if (cfg.mascot.poster) { mascot.decoding = 'async'; mascot.src = cfg.mascot.poster; }
  I18n.applyLocale();
  var inView = true;
  function pauseEnvironment() { stage.classList.toggle('is-paused', document.hidden || !inView); }
  new IntersectionObserver(function (entries) { inView = entries[0].isIntersecting; pauseEnvironment(); }).observe(stage);
  document.addEventListener('visibilitychange', pauseEnvironment);
  runLoading();
})();
