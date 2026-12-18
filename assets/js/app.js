/* Frenoteca · interacciones de la propuesta y del sitio. Sin librerías. */
(() => {
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];

  /* ---------- Revelado al hacer scroll ---------- */
  const reveals = $$('.reveal');
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    reveals.forEach((el) => io.observe(el));
  } else reveals.forEach((el) => el.classList.add('is-in'));

  /* ---------- Cabecera y menú ---------- */
  const header = $('.site-header');
  if (header) addEventListener('scroll', () => header.classList.toggle('is-scrolled', scrollY > 8), { passive: true });

  const menuBtn = $('.menu-btn');
  const setMenu = (open) => {
    document.body.classList.toggle('menu-open', open);
    menuBtn.setAttribute('aria-expanded', open);
    menuBtn.setAttribute('aria-label', open ? 'Cerrar menú' : 'Abrir menú');
  };
  if (menuBtn) {
    menuBtn.addEventListener('click', () => setMenu(!document.body.classList.contains('menu-open')));
    $$('#menu a').forEach((a) => a.addEventListener('click', () => setMenu(false)));
    addEventListener('keydown', (e) => { if (e.key === 'Escape' && document.body.classList.contains('menu-open')) { setMenu(false); menuBtn.focus(); } });
  }

  /* ---------- Horario: "abierto ahora" en hora de Medellín ---------- */
  // Festivos de Colombia (cerrado), iguales a Google Business Profile. Cargar los del año siguiente cada diciembre.
  const FESTIVOS = new Set(['2026-12-25', '2027-01-01', '2027-01-11', '2027-03-22', '2027-03-25', '2027-03-26', '2027-05-01',
    '2027-05-10', '2027-05-31', '2027-06-07', '2027-07-05', '2027-07-12', '2027-07-20', '2027-08-07', '2027-08-16',
    '2027-10-18', '2027-11-01', '2027-11-15', '2027-12-08', '2027-12-25']);
  const HORARIO = { 1: [480, 990], 2: [480, 990], 3: [480, 990], 4: [480, 990], 5: [480, 990], 6: [480, 780] }; // L-V 8:00-16:30, sáb 8:00-13:00
  const DIAS = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'];
  const hora = (m) => { const h = Math.floor(m / 60), mm = String(m % 60).padStart(2, '0'); return `${h > 12 ? h - 12 : h}:${mm} ${h < 12 ? 'a. m.' : 'p. m.'}`; };
  const isoBogota = (d) => new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Bogota' }).format(d);
  const ahoraBogota = (d = new Date()) => {
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-US', { timeZone: 'America/Bogota', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' })
      .formatToParts(d).map((x) => [x.type, x.value]));
    return { dia: ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(p.weekday), min: +p.hour * 60 + +p.minute, iso: isoBogota(d) };
  };
  const estado = ({ dia, min, iso }, ahora = new Date()) => {
    const abre = (i) => FESTIVOS.has(isoBogota(new Date(ahora.getTime() + i * 864e5))) ? null : HORARIO[(dia + i) % 7]; // Colombia no tiene horario de verano
    const hoy = abre(0), festivo = FESTIVOS.has(iso);
    if (hoy && min >= hoy[0] && min < hoy[1]) return { open: true, txt: `Abierto ahora · cierra a las ${hora(hoy[1])}` };
    if (hoy && min < hoy[0]) return { open: false, txt: `Cerrado · abre hoy a las ${hora(hoy[0])}` };
    for (let i = 1; i <= 14; i++) {
      const h = abre(i);
      if (h) return { open: false, txt: `${festivo ? 'Cerrado por festivo' : 'Cerrado'} · abre ${i === 1 ? 'mañana' : 'el ' + DIAS[(dia + i) % 7]} a las ${hora(h[0])}` };
    }
  };
  const e = estado(ahoraBogota());
  $$('[data-abierto]').forEach((el) => { el.classList.add(e.open ? 'is-open' : 'is-closed'); $('[data-abierto-txt]', el).textContent = e.txt; });

  /* ---------- Medición (GTM): una sola conversión «whatsapp_conversion» (clic o cotización) ---------- */
  document.addEventListener('click', (e) => {
    const l = e.target.closest('a[href*="wa.me/"]');
    if (e.target.closest('a[href^="tel:"]')) (window.dataLayer = window.dataLayer || []).push({ event: 'llamada_click', numero: e.target.closest('a').getAttribute('href').slice(4) });
    if (l) (window.dataLayer = window.dataLayer || []).push({ event: 'whatsapp_conversion', tipo: 'clic', ubicacion: l.className || 'enlace', pagina: location.pathname });
  });

  /* ---------- Agenda paso a paso → WhatsApp ---------- */
  $$('[data-agenda]').forEach((form) => {
    const f = form.elements, fecha = f.fecha, err = $('.form-error', form);
    const pasos = $$('.wiz-paso', form), total = pasos.length;
    const atras = $('.wiz-atras', form), sig = $('.wiz-sig', form), enviar = $('.wiz-enviar', form);
    const hoyISO = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Bogota' }).format(new Date());
    fecha.min = hoyISO;
    const diaDe = (iso) => new Date(iso + 'T12:00:00').getDay();
    const fechaTxt = (iso) => new Intl.DateTimeFormat('es-CO', { weekday: 'long', day: 'numeric', month: 'long' }).format(new Date(iso + 'T12:00:00'));
    let n = 0;

    // Horas posibles según el día: sábado hasta la 1 p. m.; hoy, solo las que no han pasado
    const filtrarHoras = () => {
      const sab = diaDe(fecha.value) === 6, hoy = fecha.value === hoyISO;
      const ahora = +new Intl.DateTimeFormat('en-US', { timeZone: 'America/Bogota', hour: 'numeric', hourCycle: 'h23' }).format(new Date());
      $$('[name="hora"]', form).forEach((r) => {
        const h = +r.dataset.h, off = (sab && h >= 13) || (hoy && h <= ahora);
        r.disabled = off; r.closest('.opcion').hidden = off;
        if (off) r.checked = false;
      });
    };

    const mensaje = () => {
      const nota = f.nota.value.trim();
      return ['Hola Frenoteca 👋 Quiero agendar una visita y recibir una cotización.', '',
        `*Nombre:* ${f.nombre.value.trim()}`, `*Carro:* ${f.carro.value.trim()}`, `*Servicio:* ${f.servicio.value}`,
        `*Día:* ${fechaTxt(fecha.value)}`, `*Hora:* ${f.hora.value}`, ...(nota ? [`*Comentario:* ${nota}`] : [])].join('\n');
    };

    const mostrar = (i) => {
      n = i;
      pasos.forEach((p, k) => p.classList.toggle('is-on', k === n));
      $('.wiz-prog span', form).style.width = `${((n + 1) / total) * 100}%`;
      $('.wiz-n', form).textContent = n < total - 1 ? `Paso ${n + 1} de ${total - 1}` : '¡Listo!';
      atras.hidden = n === 0;
      sig.hidden = n === total - 1;
      enviar.hidden = n !== total - 1;
      if (n === 4) filtrarHoras();
      if (n === total - 1) $('.wiz-resumen', form).textContent = mensaje().replace(/\*/g, '');
      err.textContent = '';
    };

    const valido = () => {
      const p = pasos[n];
      $$('[aria-invalid]', p).forEach((el) => el.removeAttribute('aria-invalid'));
      const bad = $$('input, textarea', p).find((el) => !el.disabled && !el.checkValidity());
      if (bad) {
        if (bad.type !== 'radio') bad.setAttribute('aria-invalid', 'true');
        err.textContent = bad.type === 'radio' ? 'Escoge una opción para seguir.' : 'Completa este dato para seguir.';
        bad.focus(); return false;
      }
      if (p.contains(fecha)) {
        const m = diaDe(fecha.value) === 0 ? 'Los domingos está cerrado. Escoge de lunes a sábado.'
          : FESTIVOS.has(fecha.value) ? 'Ese día es festivo y está cerrado. Escoge otro día.'
          : fecha.value < hoyISO ? 'Escoge hoy o un día después.' : '';
        if (m) { fecha.setAttribute('aria-invalid', 'true'); err.textContent = m; fecha.focus(); return false; }
        filtrarHoras();
        if (!$$('[name="hora"]:not(:disabled)', form).length) { err.textContent = 'Para hoy ya no quedan horas. Escoge otro día.'; return false; }
      }
      return true;
    };
    const avanzar = () => {
      if (!valido()) return;
      mostrar(n + 1);
      const foco = $('input:not(:disabled), textarea, button', pasos[n]);
      if (foco && n < total - 1) foco.focus({ preventScroll: true });
    };

    sig.addEventListener('click', avanzar);
    atras.addEventListener('click', () => mostrar(n - 1));
    // Las opciones de botón avanzan solas al tocarlas
    $$('[data-auto] input', form).forEach((r) => r.addEventListener('change', () => setTimeout(avanzar, 180)));
    form.addEventListener('keydown', (e) => { if (e.key === 'Enter' && e.target.tagName === 'INPUT') { e.preventDefault(); avanzar(); } });
    form.addEventListener('submit', (ev) => {
      ev.preventDefault();
      (window.dataLayer = window.dataLayer || []).push({ event: 'whatsapp_conversion', tipo: 'cotizacion', ubicacion: 'formulario cotizar', servicio: f.servicio.value, pagina: location.pathname });
      window.open(`https://wa.me/${form.dataset.wa}?text=${encodeURIComponent(mensaje())}`, '_blank', 'noopener');
    });
    mostrar(0);
  });

  /* ---------- Galería: ampliar foto ---------- */
  const lb = $('.lightbox');
  if (lb && lb.showModal) {
    const fotos = $$('.gal-item'), img = $('img', lb);
    let i = 0;
    const ver = (n) => { i = (n + fotos.length) % fotos.length; img.src = fotos[i].dataset.full; img.alt = $('img', fotos[i]).alt; };
    fotos.forEach((b, n) => b.addEventListener('click', () => { ver(n); lb.showModal(); }));
    $$('[data-gal-open]').forEach((b) => b.addEventListener('click', () => { ver(0); lb.showModal(); }));
    $('.lb-close', lb).addEventListener('click', () => lb.close());
    $('.lb-prev', lb).addEventListener('click', () => ver(i - 1));
    $('.lb-next', lb).addEventListener('click', () => ver(i + 1));
    lb.addEventListener('click', (e) => { if (e.target === lb) lb.close(); });
    lb.addEventListener('keydown', (e) => { if (e.key === 'ArrowLeft') ver(i - 1); if (e.key === 'ArrowRight') ver(i + 1); });
    let x0 = null;
    lb.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', (e) => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 50) ver(i + (dx < 0 ? 1 : -1)); x0 = null; });
  }

  /* ---------- WhatsApp flotante: muestra el mensaje un momento tras unos segundos ---------- */
  const waf = $('.wa-float');
  if (waf) {
    setTimeout(() => { waf.classList.add('is-hint'); setTimeout(() => waf.classList.remove('is-hint'), 6000); }, 4000);
  }

  /* ---------- Mustang clásico rojo, visto desde arriba, que persigue el cursor (solo con mouse) ---------- */
  // El cursor normal se conserva; el carro gira hacia donde va y lo sigue. Se apaga en pantallas táctiles y con «reducir movimiento».
  if (matchMedia('(hover: hover) and (pointer: fine)').matches && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const car = document.createElement('div');
    car.className = 'mustang'; car.setAttribute('aria-hidden', 'true');
    // Vista cenital mirando a la derecha (viewBox 60 × 30): capó largo adelante, techo fastback atrás, franjas de carrera
    car.innerHTML = `<svg viewBox="0 0 60 30">`
      + `<rect x="3.5" y="5.5" width="55" height="22" rx="7" fill="rgba(0,0,0,.25)"/>`                    // sombra
      + `<rect x="9" y="1.6" width="8" height="3.4" rx="1.2" fill="#151515"/><rect x="41" y="1.6" width="8" height="3.4" rx="1.2" fill="#151515"/>`
      + `<rect x="9" y="25" width="8" height="3.4" rx="1.2" fill="#151515"/><rect x="41" y="25" width="8" height="3.4" rx="1.2" fill="#151515"/>`  // llantas
      + `<path fill="#c52b2d" d="M8 3.6H46Q55 3.6 57.5 9Q58.6 15 57.5 21Q55 26.4 46 26.4H8Q2.4 26.4 2 21V9Q2.4 3.6 8 3.6Z"/>`  // carrocería
      + `<path d="M3 12.6H57.4M3 17.4H57.4" stroke="#fff" stroke-width="2"/>`                              // franjas de carrera
      + `<path fill="#1d1d1f" d="M33 6.4Q36 15 33 23.6L37.6 22.2Q39.4 15 37.6 7.8Z"/>`                         // parabrisas
      + `<path fill="#1d1d1f" d="M11.5 7.6Q9.6 15 11.5 22.4L16.4 21.4Q15.2 15 16.4 8.6Z"/>`                   // vidrio trasero (fastback)
      + `<path fill="#1d1d1f" d="M18 5.4H31.5L30.6 6.6H18.8ZM18 24.6H31.5L30.6 23.4H18.8Z"/>`                 // ventanas laterales
      + `<rect x="55.4" y="5.6" width="2.2" height="3.6" rx="1" fill="#fff3c4"/><rect x="55.4" y="20.8" width="2.2" height="3.6" rx="1" fill="#fff3c4"/>`  // farolas
      + `<rect x="2" y="5.8" width="1.6" height="3.4" rx=".6" fill="#2a0708"/><rect x="2" y="20.8" width="1.6" height="3.4" rx=".6" fill="#2a0708"/>`      // stops
      + `<rect x="30" y="1.8" width="2.6" height="2" rx=".8" fill="#c52b2d"/><rect x="30" y="26.2" width="2.6" height="2" rx=".8" fill="#c52b2d"/>`      // espejos
      + `</svg>`;
    document.body.append(car);
    let mx = 0, my = 0, x = 0, y = 0, vel = 0, rumbo = 0, humo = 0, prev = 0, activo = false, corriendo = false;
    addEventListener('mousemove', (e) => {
      mx = e.clientX; my = e.clientY;
      if (!activo) { activo = true; x = mx - 30; y = my; rumbo = 0; car.classList.add('is-on'); }
      if (!corriendo) { corriendo = true; prev = 0; requestAnimationFrame(mover); }
    }, { passive: true });
    document.documentElement.addEventListener('mouseleave', () => { activo = false; car.classList.remove('is-on'); });

    // Bocanada de humo que sale por detrás y se disipa en sentido contrario a la marcha
    const humito = (fuerte) => {
      const p = document.createElement('span'); p.className = 'humo';
      const t = 6 + Math.random() * 6, c = Math.cos(rumbo), s = Math.sin(rumbo);
      p.style.cssText = `left:${x - c * 29}px;top:${y - s * 29}px;width:${t}px;height:${t}px`;
      document.body.append(p);
      const d = 14 + Math.random() * 14 + (fuerte ? 18 : 0), lado = (Math.random() - .5) * 14;
      p.animate([
        { transform: 'translate(-50%, -50%) scale(.4)', opacity: fuerte ? .7 : .45 },
        { transform: `translate(calc(-50% + ${-c * d - s * lado}px), calc(-50% + ${-s * d + c * lado}px)) scale(${1.8 + Math.random() * 1.2})`, opacity: 0 },
      ], { duration: 900 + Math.random() * 600, easing: 'cubic-bezier(.22, 1, .36, 1)' }).onfinish = () => p.remove();
    };

    const mover = (t) => {
      const dt = Math.min((t - prev) / 16.67 || 1, 3); prev = t;      // movimiento igual a 60 o 120 Hz
      const dx = mx - x, dy = my - y, dist = Math.hypot(dx, dy);
      // Conduce como un carro de verdad: gira el volante hacia el cursor y solo avanza hacia adelante (nunca en reversa)
      let giro = Math.atan2(dy, dx) - rumbo;
      giro = Math.atan2(Math.sin(giro), Math.cos(giro));               // camino más corto
      if (dist > 4) rumbo += giro * Math.min(1, 0.2 * dt);
      const deseada = Math.max(0, dist - 30) * 0.3;                     // se detiene con la trompa justo detrás del cursor
      vel = deseada < vel ? deseada : vel + (deseada - vel) * Math.min(1, 0.3 * dt);  // acelera suave y frena a tiempo (no se pasa del cursor)
      const avance = vel * Math.max(0, Math.cos(giro));                // si el cursor quedó atrás, frena y da la vuelta
      x += Math.cos(rumbo) * avance * dt; y += Math.sin(rumbo) * avance * dt;
      humo -= dt;
      if (activo && humo <= 0) { const fuerte = vel > 1.5; humito(fuerte); humo = fuerte ? 4 : 24; }  // más humo al acelerar
      car.style.transform = `translate(${x - 28}px, ${y - 14}px) rotate(${rumbo}rad)`;
      if (activo) requestAnimationFrame(mover); else corriendo = false;  // sin mouse en la página, no gasta CPU
    };
  }
})();
