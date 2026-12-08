/* No network, storage, framework or remote dependencies. */
(() => {
  'use strict';
  const slides = Array.from(document.querySelectorAll('.slide'));
  if (!slides.length) return;
  const byId = new Map(slides.map((slide, i) => [slide.id, i]));
  const get = id => document.getElementById(id);
  const controls = document.querySelector('.controls');
  const overview = get('overview-dialog');
  const notePanel = get('notes-panel');
  const root = document.documentElement;
  const deck = get('deck');
  const presenter = new URLSearchParams(location.search).has('presenter') && window.opener;
  const previewFrame = get('next-preview-frame');
  const offline = location.protocol === 'file:';
  const targetOrigin = offline ? '*' : location.origin;
  let index = 0;
  let noticeTimer;
  let speakerWindow;
  let speakerWatch;
  let audience = false;

  // Title-slide music: "Jingle Bells" (J. L. Pierpont, 1857, public domain), synthesised with
  // the Web Audio API — bell melody, oom-pah bass and sleigh bells. No audio files, no network.
  // Plays only in the audience/normal window, never in the speaker view. Key M toggles it.
  const music = (() => {
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    if (!AudioCtx || presenter) return { update() {}, unlock() {}, toggle() {} };
    const hz = { C3: 130.81, D3: 146.83, E3: 164.81, F3: 174.61, G3: 196, A3: 220, C5: 523.25, D5: 587.33, E5: 659.25, F5: 698.46, G5: 783.99 };
    const tune = 'E5 1 E5 1 E5 2|E5 1 E5 1 E5 2|E5 1 G5 1 C5 1.5 D5 .5|E5 4|F5 1 F5 1 F5 1.5 F5 .5|F5 1 E5 1 E5 1 E5 .5 E5 .5|E5 1 D5 1 D5 1 E5 1|D5 2 G5 2|'
      + 'E5 1 E5 1 E5 2|E5 1 E5 1 E5 2|E5 1 G5 1 C5 1.5 D5 .5|E5 4|F5 1 F5 1 F5 1.5 F5 .5|F5 1 E5 1 E5 1 E5 .5 E5 .5|G5 1 G5 1 F5 1 D5 1|C5 4';
    const bars = tune.split('|').map(bar => bar.trim().split(' ').reduce((notes, v, i, all) => (i % 2 ? notes : notes.concat([[v, +all[i + 1]]])), []));
    const chords = ['C3 G3', 'C3 G3', 'C3 G3', 'C3 G3', 'F3 C3', 'C3 G3', 'D3 A3', 'G3 D3', 'C3 G3', 'C3 G3', 'C3 G3', 'C3 G3', 'F3 C3', 'C3 G3', 'G3 D3', 'C3 G3'];
    const beat = 60 / 168;
    let ctx, master, noise, timer, muted = false, playing = false, bar = 0, nextBar = 0;

    function bell(time, freq, length) {
      const env = ctx.createGain();
      env.gain.setValueAtTime(0.0001, time);
      env.gain.exponentialRampToValueAtTime(0.32, time + 0.006);
      env.gain.exponentialRampToValueAtTime(0.0001, time + Math.min(1.4, length * 1.1 + 0.25));
      env.connect(master);
      [[1, 'triangle', 1], [2.76, 'sine', 0.35], [5.4, 'sine', 0.12]].forEach(([ratio, type, level]) => {
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = type;
        osc.frequency.value = freq * ratio;
        gain.gain.value = level;
        osc.connect(gain).connect(env);
        osc.start(time);
        osc.stop(time + 1.7);
      });
    }

    function bass(time, freq) {
      const osc = ctx.createOscillator();
      const env = ctx.createGain();
      osc.type = 'sine';
      osc.frequency.value = freq;
      env.gain.setValueAtTime(0.0001, time);
      env.gain.exponentialRampToValueAtTime(0.28, time + 0.01);
      env.gain.exponentialRampToValueAtTime(0.0001, time + beat * 0.9);
      osc.connect(env).connect(master);
      osc.start(time);
      osc.stop(time + beat);
    }

    function jingle(time, accent) {
      // A sleigh-bell shake: a few quick high-passed noise grains.
      for (let k = 0; k < 3; k++) {
        const src = ctx.createBufferSource();
        const filter = ctx.createBiquadFilter();
        const env = ctx.createGain();
        const t = time + k * 0.018;
        src.buffer = noise;
        filter.type = 'bandpass';
        filter.frequency.value = 7000 + k * 1500;
        filter.Q.value = 3;
        env.gain.setValueAtTime(0.0001, t);
        env.gain.exponentialRampToValueAtTime((accent ? 0.5 : 0.25) / (k + 1), t + 0.004);
        env.gain.exponentialRampToValueAtTime(0.0001, t + 0.09);
        src.connect(filter).connect(env).connect(master);
        src.start(t, Math.random() * 0.5, 0.12);
      }
    }

    function scheduleBar(start) {
      let t = start;
      bars[bar].forEach(([note, beats]) => { bell(t, hz[note], beats * beat); t += beats * beat; });
      const [root, fifth] = chords[bar].split(' ');
      [root, fifth, root, fifth].forEach((note, i) => bass(start + i * beat, hz[note]));
      for (let i = 0; i < 8; i++) jingle(start + i * beat / 2, i % 2 === 0);
      bar = (bar + 1) % bars.length;
      return start + 4 * beat;
    }

    function tick() {
      while (nextBar < ctx.currentTime + 0.6) nextBar = scheduleBar(Math.max(nextBar, ctx.currentTime + 0.05));
    }

    function start() {
      if (!ctx) {
        ctx = new AudioCtx();
        master = ctx.createGain();
        master.gain.value = 0;
        master.connect(ctx.destination);
        noise = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate);
        const data = noise.getChannelData(0);
        for (let i = 0; i < data.length; i++) data[i] = Math.random() * 2 - 1;
      }
      if (ctx.state === 'suspended') ctx.resume().catch(() => {});
      if (playing) return;
      playing = true;
      bar = 0;
      nextBar = ctx.currentTime + 0.1;
      master.gain.cancelScheduledValues(ctx.currentTime);
      master.gain.setValueAtTime(master.gain.value, ctx.currentTime);
      master.gain.linearRampToValueAtTime(0.3, ctx.currentTime + 1.2);
      tick();
      timer = setInterval(tick, 150);
    }

    function stop() {
      if (!playing) return;
      playing = false;
      clearInterval(timer);
      const now = ctx.currentTime;
      master.gain.cancelScheduledValues(now);
      master.gain.setValueAtTime(master.gain.value, now);
      master.gain.linearRampToValueAtTime(0, now + 0.8);
    }

    function update() {
      if (!muted && slides[index].classList.contains('hero')) start();
      else stop();
    }

    return {
      update,
      unlock() { if (ctx && ctx.state === 'suspended') ctx.resume().catch(() => {}); update(); },
      toggle() { muted = !muted; update(); notify(muted ? 'Musik aus (M schaltet sie wieder ein).' : 'Musik an.'); },
    };
  })();

  function hashIndex() {
    try { return byId.get(decodeURIComponent(location.hash.slice(1))) ?? 0; }
    catch (_) { return 0; }
  }

  function fitPreview() {
    if (presenter && !previewFrame.hidden) {
      previewFrame.style.setProperty('--preview-scale', String(previewFrame.clientWidth / 1600));
    }
  }

  function showPreview(upcoming) {
    previewFrame.hidden = !upcoming;
    const title = get('next-preview-title');
    if (!upcoming) {
      previewFrame.replaceChildren();
      title.textContent = 'Keine weitere Folie.';
      return;
    }
    // Keep layout attributes, not duplicate document IDs or speaker notes.
    const thumbnail = upcoming.cloneNode(true);
    thumbnail.removeAttribute('id');
    thumbnail.removeAttribute('aria-labelledby');
    thumbnail.querySelectorAll('[id]').forEach(element => element.removeAttribute('id'));
    thumbnail.querySelector('.speaker-notes').remove();
    thumbnail.hidden = false;
    previewFrame.replaceChildren(thumbnail);
    title.textContent = thumbnail.querySelector('h1').innerText.replace(/\s+/g, ' ');
    fitPreview();
  }

  function show(requested, updateHash = true) {
    index = Math.max(0, Math.min(slides.length - 1, requested));
    slides.forEach((slide, i) => {
      slide.hidden = i !== index;
      slide.setAttribute('aria-hidden', String(i !== index));
    });
    const slide = slides[index];
    get('counter').textContent = `${index + 1} / ${slides.length}`;
    get('prev').disabled = index === 0;
    get('next').disabled = index === slides.length - 1;
    get('progress').style.width = `${(index + 1) / slides.length * 100}%`;
    get('note-content').innerHTML = slide.querySelector('.speaker-notes').innerHTML;
    notePanel.scrollTop = 0;
    if (presenter) showPreview(slides[index + 1]);
    overview.querySelectorAll('[data-slide]').forEach(button => {
      button.setAttribute('aria-current', String(button.dataset.slide === slide.id));
    });
    document.title = `${slide.querySelector('h1').innerText.replace(/\s+/g, ' ')} · Shift Happens · DEVK`;
    if (updateHash) {
      // Works on file:// too; failure must not prevent navigation.
      try { history.replaceState(null, '', `#${encodeURIComponent(slide.id)}`); }
      catch (_) { location.hash = slide.id; }
    }
    if (audience) send(speakerWindow, 'slide', slide.id);
    music.update();
  }

  function fit() {
    if (!audience) root.style.setProperty('--controls-height', `${controls.offsetHeight}px`);
    const scale = Math.min(deck.clientWidth / 1600, deck.clientHeight / 900);
    root.style.setProperty('--scale', String(Math.max(.01, scale)));
    fitPreview();
  }

  function notes(open = notePanel.hidden) {
    notePanel.hidden = !open;
    get('notes').setAttribute('aria-expanded', String(open));
    if (open) get('close-notes').focus();
    else get('notes').focus();
  }

  function notify(message) {
    get('notice').textContent = message;
    get('notice').hidden = false;
    clearTimeout(noticeTimer);
    noticeTimer = setTimeout(() => { get('notice').hidden = true; }, 6000);
  }

  function send(peer, type, value) {
    if (peer && !peer.closed) peer.postMessage({ slideDeck: type, value }, targetOrigin);
  }

  function select(requested) {
    if (presenter) send(presenter, 'jump', slides[requested].id);
    else show(requested);
  }

  function step(offset) {
    if (presenter) send(presenter, 'step', offset);
    else show(index + offset);
  }

  function startPresentation() {
    if (speakerWindow && !speakerWindow.closed) { speakerWindow.focus(); return; }
    const url = new URL(location.href);
    url.searchParams.set('presenter', '');
    url.hash = slides[index].id;
    speakerWindow = window.open(url.href, '_blank', 'popup,width=1200,height=800');
    if (!speakerWindow) {
      notify('Die Sprecheransicht konnte nicht geöffnet werden. Bitte Pop-ups für diese Seite erlauben.');
      return;
    }
    clearInterval(speakerWatch);
    speakerWatch = setInterval(() => {
      if (speakerWindow.closed) stopPresentation();
    }, 500);
  }

  function stopPresentation() {
    clearInterval(speakerWatch);
    if (speakerWindow && !speakerWindow.closed) speakerWindow.close();
    speakerWindow = null;
    if (!audience) return;
    audience = false;
    root.classList.remove('audience');
    if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
    get('present').focus();
    fit();
  }

  window.addEventListener('message', event => {
    // On file:// the browser may serialize the origin as null; still require the exact peer window.
    if (offline ? !['null', 'file://'].includes(event.origin) : event.origin !== location.origin) return;
    const peer = presenter || speakerWindow;
    if (!peer || event.source !== peer || !event.data) return;
    const { slideDeck: type, value } = event.data;
    if (presenter) {
      if (type === 'slide' && byId.has(value)) show(byId.get(value));
      return;
    }
    if (type === 'ready') {
      audience = true;
      notePanel.hidden = true;
      get('notes').setAttribute('aria-expanded', 'false');
      if (overview.open) overview.close();
      get('notice').hidden = true;
      root.classList.add('audience');
      deck.focus();
      fit();
      send(speakerWindow, 'slide', slides[index].id);
    } else if (audience && type === 'stop') stopPresentation();
    else if (audience && type === 'jump' && byId.has(value)) show(byId.get(value));
    else if (audience && type === 'step' && (value === -1 || value === 1)) step(value);
  });

  async function fullscreen() {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else if (document.documentElement.requestFullscreen) await document.documentElement.requestFullscreen();
      else notify('Vollbild wird hier nicht unterstützt. Bitte die Vollbildfunktion des Browsers verwenden.');
    } catch (_) { notify('Vollbild konnte nicht gestartet werden. Bitte die Vollbildfunktion des Browsers verwenden.'); }
  }

  get('prev').addEventListener('click', () => step(-1));
  get('next').addEventListener('click', () => step(1));
  get('notes').addEventListener('click', () => notes());
  get('close-notes').addEventListener('click', () => notes(false));
  get('fullscreen').addEventListener('click', fullscreen);
  get('present').addEventListener('click', startPresentation);
  get('stop-presenting').addEventListener('click', () => send(presenter, 'stop'));
  get('print').addEventListener('click', () => window.print());
  get('overview').addEventListener('click', () => overview.showModal());
  get('close-overview').addEventListener('click', () => overview.close());
  overview.querySelectorAll('[data-slide]').forEach(button => {
    button.addEventListener('click', () => { select(byId.get(button.dataset.slide)); overview.close(); });
  });
  window.addEventListener('hashchange', () => {
    const requested = hashIndex();
    if (requested === index) return;
    if (presenter) select(requested);
    else show(requested, false);
  });
  window.addEventListener('resize', fit);
  document.addEventListener('fullscreenchange', () => {
    const active = Boolean(document.fullscreenElement);
    const button = get('fullscreen');
    button.setAttribute('aria-pressed', String(active));
    if (active && document.activeElement === button) get('deck').focus();
    fit();
  });
  document.addEventListener('keydown', event => {
    if (event.altKey || event.ctrlKey || event.metaKey || event.isComposing) return;
    if (overview.open) return; // Native dialog handles focus and Escape.
    if (event.target.closest('input,textarea,select,[contenteditable="true"]')) return;
    const key = event.key.toLowerCase();
    if (key === 'escape' && audience && !document.fullscreenElement) { stopPresentation(); event.preventDefault(); return; }
    if (key === 'escape' && !presenter && !notePanel.hidden) { notes(false); event.preventDefault(); return; }
    // Keep native Space/Enter activation on focused controls.
    if (event.target.closest('button,a') && (key === ' ' || key === 'enter')) return;
    const handlers = {
      arrowright: () => step(1), pagedown: () => step(1), ' ': () => step(1),
      arrowleft: () => step(-1), pageup: () => step(-1),
      home: () => select(0), end: () => select(slides.length - 1)
    };
    if (!presenter) handlers.f = fullscreen;
    if (!presenter) handlers.m = () => music.toggle();
    if (!audience) handlers.o = () => overview.showModal();
    if (!presenter && !audience) handlers.n = () => notes();
    if (Object.prototype.hasOwnProperty.call(handlers, key)) { event.preventDefault(); handlers[key](); }
  });
  let touchStart = null;
  get('deck').addEventListener('touchstart', event => {
    if (event.touches.length !== 1 || event.target.closest('a,button')) return;
    touchStart = { x: event.touches[0].clientX, y: event.touches[0].clientY };
  }, { passive: true });
  get('deck').addEventListener('touchend', event => {
    if (!touchStart || !event.changedTouches.length) return;
    const dx = event.changedTouches[0].clientX - touchStart.x;
    const dy = event.changedTouches[0].clientY - touchStart.y;
    if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.5) step(dx < 0 ? 1 : -1);
    touchStart = null;
  }, { passive: true });
  get('deck').addEventListener('touchcancel', () => { touchStart = null; }, { passive: true });

  // Browsers only allow audio after a user gesture; retry the title music on the first one.
  ['keydown', 'pointerdown'].forEach(type => window.addEventListener(type, () => music.unlock(), { capture: true }));
  // Only activate single-slide mode after every control has been initialized.
  root.classList.add('enhanced');
  if (presenter) {
    root.classList.add('presenter');
    notePanel.hidden = false;
    get('presenter-help').hidden = false;
    get('next-preview').hidden = false;
    get('stop-presenting').hidden = false;
  }
  controls.hidden = false;
  show(hashIndex(), false);
  fit();
  if (typeof ResizeObserver === 'function') new ResizeObserver(fit).observe(controls);
  if (presenter) send(presenter, 'ready');
})();
