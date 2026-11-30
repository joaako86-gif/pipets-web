/* ==========================================================================
   PIPETS · INTERACCIONES DEL PROTOTIPO
   Menú móvil, carrito lateral (simulado), estimador de despacho por comuna,
   selector de etapa de alimento y avisos. Sin librerías externas.
   ========================================================================== */
(function () {
  "use strict";

  var CFG = window.PIPETS_CONFIG || { despacho: { zonaPropia: {}, courier: {} }, comunasRM: [] };
  var formatoCLP = new Intl.NumberFormat("es-CL", { style: "currency", currency: "CLP", maximumFractionDigits: 0 });
  var PEND = function (txt) { return '<span class="pendiente">[PENDIENTE: ' + txt + "]</span>"; };

  function guardar(clave, valor) { try { sessionStorage.setItem("pipets:" + clave, JSON.stringify(valor)); } catch (e) {} }
  function leer(clave, porDefecto) {
    try { var v = sessionStorage.getItem("pipets:" + clave); return v ? JSON.parse(v) : porDefecto; } catch (e) { return porDefecto; }
  }

  /* ---------- Aviso (toast) ---------- */
  var toastEl = document.querySelector(".toast");
  var toastTimer;
  function avisar(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg;
    toastEl.classList.add("is-visible");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.classList.remove("is-visible"); }, 3200);
  }

  /* ---------- Header con borde al hacer scroll ---------- */
  var header = document.querySelector(".header");
  if (header) {
    var alScroll = function () { header.classList.toggle("is-scrolled", window.scrollY > 8); };
    window.addEventListener("scroll", alScroll, { passive: true });
    alScroll();
  }

  /* ---------- Paneles laterales ---------- */
  var capa = document.querySelector(".capa");
  var panelAbierto = null;
  var origenFoco = null;

  function abrirPanel(id) {
    var panel = document.getElementById(id);
    if (!panel) return;
    cerrarPanel(true);
    origenFoco = document.activeElement;
    panel.classList.add("is-abierto");
    panel.setAttribute("aria-hidden", "false");
    capa && capa.classList.add("is-visible");
    document.documentElement.style.overflow = "hidden";
    panelAbierto = panel;
    document.querySelectorAll('[aria-controls="' + id + '"]').forEach(function (b) { b.setAttribute("aria-expanded", "true"); });
    var foco = panel.querySelector("[data-cerrar]");
    setTimeout(function () { foco && foco.focus(); }, 60);
  }
  function cerrarPanel(silencioso) {
    if (!panelAbierto) return;
    var id = panelAbierto.id;
    panelAbierto.classList.remove("is-abierto");
    panelAbierto.setAttribute("aria-hidden", "true");
    capa && capa.classList.remove("is-visible");
    document.documentElement.style.overflow = "";
    document.querySelectorAll('[aria-controls="' + id + '"]').forEach(function (b) { b.setAttribute("aria-expanded", "false"); });
    panelAbierto = null;
    if (!silencioso && origenFoco && origenFoco.focus) origenFoco.focus();
  }
  document.addEventListener("click", function (e) {
    var abrir = e.target.closest("[data-abrir]");
    if (abrir) { e.preventDefault(); abrirPanel(abrir.getAttribute("data-abrir")); return; }
    if (e.target.closest("[data-cerrar]") || e.target === capa) cerrarPanel();
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") cerrarPanel();
    if (e.key === "Tab" && panelAbierto) {   // mantiene el foco dentro del panel
      var focos = panelAbierto.querySelectorAll('a[href], button:not([disabled]), select, input, [tabindex]:not([tabindex="-1"])');
      if (!focos.length) return;
      var primero = focos[0], ultimo = focos[focos.length - 1];
      if (e.shiftKey && document.activeElement === primero) { e.preventDefault(); ultimo.focus(); }
      else if (!e.shiftKey && document.activeElement === ultimo) { e.preventDefault(); primero.focus(); }
    }
  });

  /* ---------- Despacho por comuna ---------- */
  var COURIER = "__courier__";
  function estimarDespacho(comuna) {
    if (!comuna) return "";
    var d = CFG.despacho || {};
    var zona = (d.zonaPropia || {})[comuna];
    if (comuna === COURIER) {
      var c = d.courier || {};
      return "Despacho por courier: " +
        (c.precio != null ? "<strong>" + formatoCLP.format(c.precio) + "</strong>" : PEND("precio")) + " · " +
        (c.plazo ? "<strong>" + c.plazo + "</strong>" : PEND("plazo"));
    }
    if (zona) {
      return "Despacho propio a " + comuna + ": <strong>" + formatoCLP.format(zona.precio) + "</strong> · llega en <strong>" + zona.plazo + "</strong>";
    }
    if (!Object.keys(d.zonaPropia || {}).length) {
      return "Despacho a <strong>" + comuna + "</strong>: " + PEND("precio y plazo; zona propia por definir");
    }
    return "Despacho a <strong>" + comuna + "</strong> por courier: " + PEND("precio y plazo");
  }

  var comunaGuardada = leer("comuna", "");
  var selects = document.querySelectorAll(".js-comuna");
  selects.forEach(function (sel) {
    var frag = document.createDocumentFragment();
    var ini = document.createElement("option");
    ini.value = ""; ini.textContent = "Elige tu comuna";
    frag.appendChild(ini);
    var grupo = document.createElement("optgroup");
    grupo.label = "Región Metropolitana";
    (CFG.comunasRM || []).forEach(function (c) {
      var o = document.createElement("option"); o.value = c; o.textContent = c; grupo.appendChild(o);
    });
    frag.appendChild(grupo);
    var otra = document.createElement("option");
    otra.value = COURIER; otra.textContent = "Otra región (courier)";
    frag.appendChild(otra);
    sel.appendChild(frag);
    sel.value = comunaGuardada;
  });
  function pintarEstimaciones(valor) {
    document.querySelectorAll(".js-estimacion").forEach(function (out) { out.innerHTML = estimarDespacho(valor); });
    selects.forEach(function (s) { if (s.value !== valor) s.value = valor; });
    actualizarResumen();
  }
  selects.forEach(function (sel) {
    sel.addEventListener("change", function () { guardar("comuna", sel.value); comunaGuardada = sel.value; pintarEstimaciones(sel.value); });
  });

  /* ---------- Carrito (simulado) ---------- */
  var carrito = leer("carrito", []);
  var listaEl = document.querySelector(".js-lineas");
  var vacioEl = document.querySelector(".js-carrito-vacio");
  var pieEl = document.querySelector(".js-carrito-pie");

  function precioTexto(p) { return p == null ? PEND("precio") : formatoCLP.format(p); }

  function render() {
    var total = carrito.reduce(function (n, l) { return n + l.cantidad; }, 0);
    document.querySelectorAll(".contador-carrito").forEach(function (c) { c.textContent = total; c.setAttribute("data-cantidad", total); });
    document.querySelectorAll(".js-total-items").forEach(function (c) { c.textContent = total ? "(" + total + ")" : ""; });
    if (!listaEl) return;
    vacioEl.hidden = carrito.length > 0;
    pieEl.hidden = carrito.length === 0;
    listaEl.innerHTML = carrito.map(function (l, i) {
      return '<li class="linea-carrito">' +
        '<div class="foto foto--cuadrada" aria-hidden="true"></div>' +
        '<div><p class="linea-carrito__nombre">' + l.nombre + "</p>" +
        '<p class="linea-carrito__meta">' + l.formato + "</p>" +
        '<div class="cantidad" role="group" aria-label="Cantidad de ' + l.nombre.replace(/<[^>]+>/g, "") + '">' +
        '<button type="button" data-restar="' + i + '" aria-label="Quitar una unidad">−</button>' +
        "<output>" + l.cantidad + "</output>" +
        '<button type="button" data-sumar="' + i + '" aria-label="Agregar una unidad">+</button></div></div>' +
        '<div style="display:grid;gap:8px;justify-items:end">' +
        '<span class="precio">' + (l.precio == null ? PEND("precio") : formatoCLP.format(l.precio * l.cantidad)) + "</span>" +
        '<button type="button" class="linea-carrito__quitar" data-quitar="' + i + '">Quitar</button></div></li>';
    }).join("");
    actualizarResumen();
    guardar("carrito", carrito);
  }

  function actualizarResumen() {
    var sub = document.querySelector(".js-subtotal");
    if (!sub) return;
    var sinPrecio = carrito.some(function (l) { return l.precio == null; });
    var monto = carrito.reduce(function (n, l) { return n + (l.precio || 0) * l.cantidad; }, 0);
    sub.innerHTML = sinPrecio ? PEND("precio") : formatoCLP.format(monto);
    var desp = document.querySelector(".js-despacho-resumen");
    if (desp) {
      if (!comunaGuardada) desp.textContent = "Elige tu comuna";
      else {
        var z = (CFG.despacho.zonaPropia || {})[comunaGuardada];
        desp.innerHTML = z ? formatoCLP.format(z.precio) : PEND("según comuna");
      }
    }
  }

  document.addEventListener("click", function (e) {
    var agregar = e.target.closest("[data-agregar]");
    if (agregar) {
      var datos = JSON.parse(agregar.getAttribute("data-agregar"));
      var existente = carrito.find(function (l) { return l.id === datos.id; });
      if (existente) existente.cantidad += 1; else carrito.push(Object.assign({ cantidad: 1 }, datos));
      render();
      abrirPanel("panel-carrito");
      return;
    }
    var s = e.target.closest("[data-sumar]"), r = e.target.closest("[data-restar]"), q = e.target.closest("[data-quitar]");
    if (s) { carrito[+s.dataset.sumar].cantidad++; render(); }
    if (r) { var l = carrito[+r.dataset.restar]; l.cantidad--; if (l.cantidad < 1) carrito.splice(+r.dataset.restar, 1); render(); }
    if (q) { carrito.splice(+q.dataset.quitar, 1); render(); }
  });

  /* ---------- Selector de etapa (alimento) ---------- */
  document.querySelectorAll("[data-etapa]").forEach(function (chip) {
    chip.addEventListener("click", function () {
      var etapa = chip.getAttribute("data-etapa");
      document.querySelectorAll("[data-etapa]").forEach(function (c) { c.setAttribute("aria-pressed", String(c === chip)); });
      document.querySelectorAll("[data-panel-etapa]").forEach(function (p) { p.hidden = p.getAttribute("data-panel-etapa") !== etapa; });
    });
  });

  /* ---------- Enlaces a páginas que aún no existen ---------- */
  document.addEventListener("click", function (e) {
    var a = e.target.closest("[data-pendiente]");
    if (!a) return;
    e.preventDefault();
    cerrarPanel(true);
    avisar(a.getAttribute("data-pendiente") || "Esta página se construye en la Fase B.");
  });

  /* ---------- Formularios simulados ---------- */
  document.querySelectorAll("form[data-simulado]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      avisar(f.getAttribute("data-simulado"));
    });
  });

  pintarEstimaciones(comunaGuardada);
  render();
})();
