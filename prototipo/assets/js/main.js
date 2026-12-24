/* ==========================================================================
   PIPETS · INTERACCIONES DEL PROTOTIPO (sin librerías externas)
   1 utilidades · 2 paneles · 3 despacho · 4 tarjetas · 5 carrito · 6 colección
   7 ficha · 8 calculadora de duración · 9 pago simulado
   ========================================================================== */
(function () {
  "use strict";
  var CFG = window.PIPETS_CONFIG, PROD = window.PIPETS_PRODUCTOS || [], TIPOS = window.PIPETS_TIPOS || {};
  var $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var clp = function (n) { return "$" + Math.round(n).toLocaleString("es-CL"); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; }); };
  var PEND = function (t) { return '<span class="pendiente">[PENDIENTE: ' + t + "]</span>"; };
  var porSku = function (k) { return PROD.filter(function (p) { return p.sku === k; })[0]; };
  function guardar(k, v) { try { sessionStorage.setItem("pipets:" + k, JSON.stringify(v)); } catch (e) {} }
  function leer(k, d) { try { var v = sessionStorage.getItem("pipets:" + k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }
  var toast = $(".toast"), reloj;
  function avisar(m) { toast.textContent = m; toast.classList.add("is-visible"); clearTimeout(reloj); reloj = setTimeout(function () { toast.classList.remove("is-visible"); }, 3200); }

  /* ---------- 2. Header y paneles ---------- */
  var header = $(".header"), alScroll = function () { header.classList.toggle("is-scrolled", scrollY > 8); };
  addEventListener("scroll", alScroll, { passive: true }); alScroll();
  var capa = $(".capa"), abierto = null, origen = null;
  function abrir(id) {
    cerrar(true); origen = document.activeElement; abierto = document.getElementById(id);
    abierto.classList.add("is-abierto"); abierto.setAttribute("aria-hidden", "false"); capa.classList.add("is-visible");
    document.documentElement.style.overflow = "hidden"; marcar(id, "true");
    setTimeout(function () { var b = abierto && $("[data-cerrar]", abierto); if (b) b.focus(); }, 60);
  }
  function cerrar(mudo) {
    if (!abierto) return; marcar(abierto.id, "false"); abierto.classList.remove("is-abierto"); abierto.setAttribute("aria-hidden", "true");
    capa.classList.remove("is-visible"); document.documentElement.style.overflow = ""; abierto = null; if (!mudo && origen) origen.focus();
  }
  function marcar(id, v) { $$('[aria-controls="' + id + '"]').forEach(function (b) { b.setAttribute("aria-expanded", v); }); }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") cerrar();
    if (e.key !== "Tab" || !abierto) return;
    var f = $$('a[href],button:not([disabled]),select,input', abierto).filter(function (x) { return x.offsetParent; }), a = f[0], z = f[f.length - 1];
    if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
  });

  /* ---------- 3. Despacho por comuna (datos en config.js) ---------- */
  var OTRA = "__courier__", comuna = leer("comuna", "");
  function despacho(sub) {
    if (!comuna) return { txt: "Elige tu comuna para ver costo y plazo.", precio: null };
    var d = CFG.despacho, z = d.zonaPropia[comuna], n = comuna === OTRA ? "otra región" : comuna, r = z || d.courier;
    if (r.precio == null) return { txt: (z ? "Despacho propio" : "Despacho") + " a <strong>" + n + "</strong>: " + PEND("precio y plazo"), precio: null };
    var p = d.gratisDesde && sub >= d.gratisDesde ? 0 : r.precio;
    return { txt: (z ? "Despacho propio a " : "Courier a ") + "<strong>" + n + "</strong>: <strong>" + (p ? clp(p) : "gratis") + "</strong>, llega en " + r.plazo, precio: p };
  }
  $$(".js-comuna").forEach(function (s) {
    s.innerHTML = '<option value="">Elige tu comuna</option><optgroup label="Región Metropolitana">' + CFG.comunasRM.map(function (c) { return "<option>" + c + "</option>"; }).join("") + '</optgroup><option value="' + OTRA + '">Otra región (courier)</option>';
    s.value = comuna; s.addEventListener("change", function () { comuna = s.value; guardar("comuna", comuna); $$(".js-comuna").forEach(function (x) { x.value = comuna; }); pintarDespacho(); });
  });
  function pintarDespacho() { $$(".js-estimacion").forEach(function (o) { o.innerHTML = despacho(subtotal()).txt; }); resumen(); }

  /* ---------- 4. Ilustraciones y tarjetas ---------- */
  var DIB = {
    alimento: '<path d="M62 48h76l8 18v82a10 10 0 0 1-10 10H64a10 10 0 0 1-10-10V66z"/><path d="M54 66h92M74 48l4-10h44l4 10"/><rect x="72" y="86" width="56" height="44" rx="10"/><path d="M84 108h32"/>',
    snack: '<rect x="58" y="44" width="20" height="112" rx="9"/><rect x="90" y="36" width="20" height="120" rx="9"/><rect x="122" y="44" width="20" height="112" rx="9"/><path d="M58 66h20M90 58h20M122 66h20"/>',
    arena: '<path d="M44 96h112l-12 52a8 8 0 0 1-8 6H64a8 8 0 0 1-8-6z"/><path d="M52 96c8-16 24-14 32-6 8-14 30-14 36-2 8-6 24-4 28 8"/><path d="M128 74l22-32M144 36l14 10"/>',
    higiene: '<rect x="70" y="40" width="60" height="50" rx="16"/><path d="M78 90v12M90 90v16M102 90v16M114 90v16M124 90v12M100 40V26"/><path d="M48 140c14-10 26 10 40 0s26 10 40 0 20 4 24 2"/>',
    juguete: '<circle cx="100" cy="98" r="50"/><path d="M58 72c26 14 58 14 84 0M58 124c26-14 58-14 84 0"/>',
    paseo: '<path d="M60 148c-18-30-14-84 40-92s66 52 36 84"/><circle cx="60" cy="150" r="9"/><rect x="124" y="138" width="26" height="16" rx="8"/><path d="M92 56l16-2"/>',
    descanso: '<ellipse cx="100" cy="112" rx="64" ry="36"/><ellipse cx="100" cy="104" rx="42" ry="19"/><path d="M36 112v12c0 20 28 34 64 34s64-14 64-34v-12"/>'
  };
  var FONDO = { alimento: "#E3E7DD", snack: "#F0E8DC", arena: "#EDE5D8", higiene: "#E3E7DD", juguete: "#F0E8DC", paseo: "#E3E7DD", descanso: "#EDE5D8" };
  function dibujo(p) {
    return '<div class="ilu" style="background:' + FONDO[p.tipo] + '"><svg viewBox="0 0 200 200" fill="none" stroke="#65745A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + DIB[p.tipo] + "</svg></div>";
  }
  var unidad = function (p, precio, pack) { var n = (p.un || 0) * (pack || 1); return n ? clp(precio / n) + " por " + p.u : p.kgA || p.kg ? clp(precio / (p.kgA || p.kg)) + " por kilo" : ""; };
  var PARA = { perro: "Perro", gato: "Gato", ambos: "Perro y gato" };
  function tarjeta(p) {
    return '<li class="producto"><a class="producto__foto" href="producto.html#' + p.sku + '" tabindex="-1" aria-hidden="true">' + dibujo(p) + (p.ej ? '<span class="insignia insignia--arena">Ejemplo</span>' : "") + "</a>" +
      '<div class="producto__info"><p class="producto__marca">' + esc(p.marca) + '</p><h3 class="producto__nombre"><a href="producto.html#' + p.sku + '">' + esc(p.nombre) + '</a></h3><p class="producto__formato">' + PARA[p.para] + (unidad(p, p.precio) ? " · " + unidad(p, p.precio) : "") + '</p><p class="producto__precio precio">' + clp(p.precio) + "</p></div>" +
      '<button class="boton boton--secundario boton--chico boton--bloque" type="button" data-agregar="' + p.sku + '" aria-label="Agregar ' + esc(p.nombre) + ' al carrito">Agregar</button></li>';
  }
  $$("[data-lista]").forEach(function (u) {
    var k = u.dataset.lista, L = PROD.filter(function (p) { return k === "destacados" ? p.destacado : p.tipo === k; });
    u.innerHTML = L.slice(0, +u.dataset.max || 8).map(tarjeta).join("");
  });

  /* ---------- 5. Carrito ---------- */
  var carro = leer("carro", []).filter(function (l) { return porSku(l.sku); });
  var linP = function (l) { return porSku(l.sku).precio * l.pack; };
  function subtotal() { return carro.reduce(function (a, l) { return a + linP(l) * l.n; }, 0); }
  function agregar(sku, pack, n) {
    var l = carro.filter(function (x) { return x.sku === sku && x.pack === pack; })[0];
    if (l) l.n = Math.min(99, l.n + n); else carro.push({ sku: sku, pack: pack, n: n });
    pintarCarro(); abrir("panel-carrito");
  }
  var nombreL = function (l) { return porSku(l.sku).nombre + (l.pack > 1 ? " · pack de " + l.pack : ""); };
  function pintarCarro() {
    guardar("carro", carro); var t = carro.reduce(function (a, l) { return a + l.n; }, 0);
    $$(".contador-carrito").forEach(function (c) { c.textContent = t; c.dataset.cantidad = t; }); $(".js-total-items").textContent = t ? "(" + t + ")" : "";
    $(".js-carrito-vacio").hidden = !!t; $(".js-carrito-pie").hidden = !t; $(".js-carrito-envio").hidden = !t;
    $(".js-lineas").innerHTML = carro.map(function (l, i) {
      return '<li class="linea-carrito">' + dibujo(porSku(l.sku)) + '<div><p class="linea-carrito__nombre">' + esc(nombreL(l)) + '</p><p class="linea-carrito__meta">' + clp(linP(l)) + ' c/u</p><div class="cantidad" role="group" aria-label="Cantidad"><button type="button" data-suma="-1" data-i="' + i + '" aria-label="Quitar una unidad">−</button><output>' + l.n + '</output><button type="button" data-suma="1" data-i="' + i + '" aria-label="Agregar una unidad">+</button></div></div><div class="linea-carrito__fin"><span class="precio">' + clp(linP(l) * l.n) + '</span><button type="button" class="linea-carrito__quitar" data-quitar="' + i + '">Quitar</button></div></li>';
    }).join("");
    var esp = carro.map(function (l) { return porSku(l.sku).para; }), sug = PROD.filter(function (p) { return !p.ej && p.precio < 15000 && p.tipo !== "alimento" && !carro.some(function (l) { return l.sku === p.sku || porSku(l.sku).tipo === p.tipo; }) && (esp.indexOf(p.para) > -1); }).slice(0, 2);
    $(".js-sugeridos").innerHTML = t && sug.length ? '<p class="campo-titulo">Aprovecha el mismo despacho</p>' + sug.map(function (p) { return '<div class="sugerido">' + dibujo(p) + "<div><a href=\"producto.html#" + p.sku + '">' + esc(p.nombre) + '</a><span class="precio">' + clp(p.precio) + '</span></div><button class="boton boton--secundario boton--chico" type="button" data-agregar="' + p.sku + '" aria-label="Agregar ' + esc(p.nombre) + '">Agregar</button></div>'; }).join("") : "";
    pintarDespacho();
  }
  function resumen() {
    var s = subtotal(), d = despacho(s);
    $$(".js-subtotal").forEach(function (e) { e.textContent = clp(s); });
    $$(".js-despacho-resumen").forEach(function (e) { e.innerHTML = d.precio == null ? (comuna ? "Por confirmar" : "Elige tu comuna") : d.precio ? clp(d.precio) : "Gratis"; });
    $$(".js-total").forEach(function (e) { e.textContent = clp(s + (d.precio || 0)) + (d.precio == null ? " + despacho" : ""); });
  }

  document.addEventListener("click", function (e) {
    var b;
    if ((b = e.target.closest("[data-abrir]"))) { e.preventDefault(); return abrir(b.dataset.abrir); }
    if (e.target === capa || e.target.closest("[data-cerrar]")) cerrar();
    if ((b = e.target.closest("[data-pendiente]"))) { e.preventDefault(); cerrar(true); return avisar(b.dataset.pendiente); }
    if ((b = e.target.closest("[data-agregar]"))) return agregar(b.dataset.agregar, 1, 1);
    if ((b = e.target.closest("[data-suma]"))) { var i = +b.dataset.i, dir = b.dataset.suma; carro[i].n += +dir; if (carro[i].n < 1) carro.splice(i, 1); pintarCarro(); var f = $('[data-suma="' + dir + '"][data-i="' + i + '"]'); if (f) f.focus(); return; }
    if ((b = e.target.closest("[data-quitar]"))) { carro.splice(+b.dataset.quitar, 1); pintarCarro(); $("#panel-carrito [data-cerrar]").focus(); }
  });
  $$("form[data-simulado]").forEach(function (f) { f.addEventListener("submit", function (e) { e.preventDefault(); avisar(f.dataset.simulado); }); });

  /* ---------- 6. Colección: coleccion.html#perros, #gatos, #snack… ---------- */
  var COL = {
    todo: ["Toda la tienda", "Un catálogo corto, elegido para que decidir sea fácil."], perros: ["Perros", "Alimento, premios, paseo y juego."], gatos: ["Gatos", "Alimento, snacks, arena y juego."],
    alimento: ["Alimento", "Lo que se compra todos los meses. Te decimos cuánto dura y te avisamos antes de que se acabe."], snack: ["Snacks y premios", "Para premiar, entrenar o acompañar su alimento."], arena: ["Arena sanitaria", "Aglutinante, de maíz o de tofu."],
    higiene: ["Higiene y limpieza", "Para tu animal y para la casa."], juguete: ["Juguetes", "Para jugar solo o contigo."], paseo: ["Paseo y descanso", "Lo que usa todos los días, afuera y en casa."]
  };
  if ($("#col")) {
    var tipo = "", orden = $("#col-orden");
    var pintarCol = function () {
      var k = COL[location.hash.slice(1)] ? location.hash.slice(1) : "todo", c = COL[k];
      $("#col-t").textContent = c[0]; $("#col-b").textContent = c[1]; document.title = c[0] + " | Pipets";
      var B = PROD.filter(function (p) { return k === "todo" || (k === "perros" ? p.para !== "gato" : k === "gatos" ? p.para !== "perro" : k === "paseo" ? p.tipo === "paseo" || p.tipo === "descanso" : p.tipo === k); });
      var T = Object.keys(TIPOS).filter(function (t) { return B.some(function (p) { return p.tipo === t; }); }); if (T.indexOf(tipo) < 0) tipo = "";
      $("#col-f").innerHTML = T.length > 1 ? [["", "Todo"]].concat(T.map(function (t) { return [t, TIPOS[t]]; })).map(function (t) { return '<button class="chip" type="button" data-tipo="' + t[0] + '" aria-pressed="' + (t[0] === tipo) + '">' + t[1] + "</button>"; }).join("") : "";
      var L = B.filter(function (p) { return !tipo || p.tipo === tipo; });
      if (orden.value !== "r") L.sort(function (a, b) { return orden.value === "a" ? a.precio - b.precio : b.precio - a.precio; });
      $("#col-n").textContent = L.length + (L.length === 1 ? " producto" : " productos"); $("#col").innerHTML = L.map(tarjeta).join("");
      $$("[data-col]").forEach(function (a) { a.dataset.col === k ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current"); });
    };
    $("#col-f").addEventListener("click", function (e) { var b = e.target.closest("[data-tipo]"); if (b) { tipo = b.dataset.tipo; pintarCol(); $('[data-tipo="' + tipo + '"]').focus(); } });
    orden.addEventListener("change", pintarCol); addEventListener("hashchange", function () { tipo = ""; cerrar(true); pintarCol(); scrollTo(0, 0); }); pintarCol();
  }

  /* ---------- 8. Calculadora: cuánto dura el saco ---------- */
  function duracion(kg, gr, n) { return kg > 0 && gr > 0 ? Math.floor(kg * 1000 / (gr * Math.max(1, n || 1))) : 0; }
  var fecha = function (d) { var f = new Date(); f.setDate(f.getDate() + d); return f.toLocaleDateString("es-CL", { day: "numeric", month: "long" }); };
  function calcular(f) {
    var v = function (n) { var e = f.elements[n]; return e ? +String(e.value).replace(",", ".") : 0; }, d = duracion(v("kg"), v("gr"), v("n")), o = $(".js-dura", f), pr = v("precio") || +f.dataset.precio || 0;
    o.innerHTML = d ? '<b>' + d + (d === 1 ? " día" : " días") + "</b><span>Se acabaría cerca del " + fecha(d) + ". " + (pr ? "Cuesta " + clp(pr / d) + " al día. " : "") + "Te avisaríamos el " + fecha(Math.max(0, d - 7)) + ".</span>" : "<span>Completa los kilos y los gramos al día para calcular.</span>";
  }
  $$("form[data-calculo]").forEach(function (f) { f.addEventListener("input", function () { calcular(f); }); f.addEventListener("submit", function (e) { e.preventDefault(); }); calcular(f); });

  /* ---------- 7. Ficha de producto: producto.html#SKU ---------- */
  if ($("#ficha")) {
    var pack = 1, cant = 1, ojo = "IntersectionObserver" in window ? new IntersectionObserver(function (x) { var u = x[x.length - 1]; $("#barra-compra").classList.toggle("is-visible", !u.isIntersecting && u.boundingClientRect.top < 0); }) : null;
    var pintarFicha = function () {
      var p = porSku(decodeURIComponent(location.hash.slice(1))) || porSku("USA621"), cat = p.tipo === "descanso" ? "paseo" : p.tipo; pack = 1; cant = 1; document.title = p.nombre + " | Pipets";
      var md = $('meta[name="description"]'), ld = $("#ld-producto") || document.head.appendChild(Object.assign(document.createElement("script"), { id: "ld-producto", type: "application/ld+json" })); md.content = p.resumen + " " + clp(p.precio) + " con IVA. Despacho en Santiago y regiones.";
      ld.textContent = p.ej ? "{}" : JSON.stringify({ "@context": "https://schema.org", "@type": "Product", name: p.nombre, sku: p.sku, brand: { "@type": "Brand", name: p.marca }, description: p.resumen, offers: { "@type": "Offer", price: p.precio, priceCurrency: "CLP", availability: "https://schema.org/InStock" } });
      var dato = function (t, x) { return "<details" + (t === "Cómo se usa" ? " open" : "") + "><summary>" + t + "</summary><p>" + x + "</p></details>"; };
      $("#ficha").innerHTML = '<nav class="migas" aria-label="Ruta"><a href="coleccion.html#todo">Tienda</a> <span aria-hidden="true">/</span> <a href="coleccion.html#' + cat + '">' + COL[cat][0] + "</a></nav>" +
        '<div class="ficha"><div class="ficha__foto">' + dibujo(p) + '<p class="ficha__aviso">Ilustración. La foto real se agrega cuando llegue el producto.</p></div><div class="ficha__info">' +
        '<p class="etiqueta">' + esc(p.marca) + "</p><h1>" + esc(p.nombre) + '</h1><p class="bajada">' + esc(p.resumen) + '</p><p class="ficha__precio precio"><span class="js-fp"></span> <small class="js-fu"></small></p>' +
        (p.packs ? '<div class="campo"><span class="campo-titulo" id="lp">¿Cuántos llevas?</span><div class="chips" role="group" aria-labelledby="lp">' + p.packs.map(function (n) { return '<button class="chip" type="button" data-pack="' + n + '">' + (n === 1 ? "1 envase" : "Pack de " + n) + "</button>"; }).join("") + "</div></div>" : "") +
        '<div class="ficha__compra"><div class="cantidad" role="group" aria-label="Cantidad"><button type="button" data-c="-1" aria-label="Menos">−</button><output class="js-c">1</output><button type="button" data-c="1" aria-label="Más">+</button></div><button class="boton boton--principal" type="button" data-comprar>Agregar al carrito</button></div>' +
        (p.kg ? '<form class="dura" data-precio="' + p.precio + '"><h2>¿Cuánto te dura?</h2><div class="dura__campos"><label>Gramos al día<input class="input" name="gr" id="f-gr" type="number" min="1" inputmode="numeric" value="' + p.gr + '"></label><label>Animales<input class="input" name="n" id="f-n" type="number" min="1" inputmode="numeric" value="1"></label><input type="hidden" name="kg" value="' + p.kg + '"></div><p class="dura__res js-dura" role="status"></p><p class="nota">Usa los gramos que indica el envase para el peso de tu animal.</p></form>' : "") +
        '<div class="estimador"><div class="campo"><label for="comuna-ficha">Despacho a</label><select class="select" id="comuna-ficha"></select></div><p class="estimador__resultado js-estimacion" aria-live="polite"></p></div>' +
        '<div class="datos">' + dato("Cómo se usa", esc(p.uso)) + dato("Para quién es", PARA[p.para] + (p.ej ? ". Etapa y tamaño según el envase." : ".")) + dato(p.tipo === "alimento" || p.tipo === "snack" ? "Ingredientes y análisis" : "Materiales y medidas", PEND("ficha técnica del proveedor")) + dato("Cambios y garantía", 'Tienes 10 días para arrepentirte y 6 meses de garantía legal. <a href="cambios.html">Ver cambios y devoluciones</a>.') + "</div></div></div>";
      var s = $("#comuna-ficha"), base = $("#panel-carrito .js-comuna"); s.innerHTML = base.innerHTML; s.value = comuna; s.addEventListener("change", function () { base.value = s.value; base.dispatchEvent(new Event("change")); });
      var f = $("form.dura"); if (f) { f.addEventListener("input", function () { calcular(f); }); f.addEventListener("submit", function (e) { e.preventDefault(); }); calcular(f); }
      $("#barra-n").textContent = p.nombre; $("#rel").innerHTML = PROD.filter(function (x) { return x.sku !== p.sku && !x.ej && (x.para === p.para || x.para === "ambos" || p.para === "ambos"); }).sort(function (a, b) { return (a.tipo === p.tipo) - (b.tipo === p.tipo) || (b.destacado || 0) - (a.destacado || 0); }).slice(0, 4).map(tarjeta).join("");
      precios(p); pintarDespacho(); if (ojo) { ojo.disconnect(); ojo.observe($(".ficha__compra")); }
    };
    var precios = function (p) {
      p = p || porSku(decodeURIComponent(location.hash.slice(1))) || porSku("USA621"); $(".js-fp").textContent = clp(p.precio * pack); $(".js-fu").textContent = unidad(p, p.precio * pack, pack) || "IVA incluido"; $(".js-c").textContent = cant; $("#barra-p").textContent = clp(p.precio * pack * cant);
      $$("[data-pack]").forEach(function (b) { b.setAttribute("aria-pressed", +b.dataset.pack === pack); });
    };
    document.addEventListener("click", function (e) {
      var b; if ((b = e.target.closest("[data-pack]"))) { pack = +b.dataset.pack; precios(); }
      if ((b = e.target.closest("[data-c]"))) { cant = Math.max(1, Math.min(99, cant + +b.dataset.c)); precios(); }
      if (e.target.closest("[data-comprar]")) agregar((porSku(decodeURIComponent(location.hash.slice(1))) || porSku("USA621")).sku, pack, cant);
    });
    addEventListener("hashchange", function () { cerrar(true); pintarFicha(); scrollTo(0, 0); }); pintarFicha();
  }

  /* ---------- 9. Pago simulado: no cobra ni guarda datos ---------- */
  if ($("#pago")) {
    var pf = $("#pago"), lin = function () {
      $("#pago-lineas").innerHTML = carro.map(function (l) { return '<li><span>' + esc(nombreL(l)) + " × " + l.n + '</span><span class="precio">' + clp(linP(l) * l.n) + "</span></li>"; }).join("");
      $("#pago-vacio").hidden = !!carro.length; $("#pago-lleno").hidden = !carro.length;
    }; lin();
    $("#panel-carrito").addEventListener("click", function () { setTimeout(lin, 0); });
    var MSG = { correo: "Escribe un correo válido, por ejemplo ana@correo.cl.", nombre: "Escribe tu nombre y apellido.", tel: "Escribe un celular de 9 dígitos, por ejemplo 9 1234 5678.", comuna: "Elige tu comuna.", dir: "Escribe calle y número." };
    var malo = function (c) { var v = c.value.trim(); return c.name === "correo" ? !/^\S+@\S+\.\S+$/.test(v) : c.name === "tel" ? v.replace(/\D/g, "").replace(/^56/, "").length !== 9 : !v; };
    var revisar = function (c) { var m = malo(c), o = document.getElementById(c.id + "-e"); o.textContent = m ? MSG[c.name] : ""; c.setAttribute("aria-invalid", m); return !m; };
    var campos = Object.keys(MSG).map(function (n) { return pf.elements[n]; });
    campos.forEach(function (c) { c.addEventListener("input", function () { if (c.getAttribute("aria-invalid") === "true") revisar(c); }); });
    pf.addEventListener("submit", function (e) {
      e.preventDefault(); var mal = campos.filter(function (c) { return !revisar(c); }); if (mal.length) return mal[0].focus();
      $("#ok-n").textContent = pf.elements.nombre.value.trim().split(" ")[0]; $("#ok-c").textContent = pf.elements.correo.value.trim(); $("#ok-m").textContent = pf.elements.medio.value; $("#ok-r").hidden = !pf.elements.aviso.checked;
      $("#ok-l").innerHTML = $("#pago-lineas").innerHTML; $("#ok-t").textContent = $(".js-total").textContent;
      $("#pago-lleno").hidden = true; $("#listo").hidden = false; carro = []; pintarCarro(); pf.reset(); scrollTo(0, 0); $("#listo h1").focus();
    });
  }
  /* ---------- 10. Ganchos: al tocar, la foto responde ---------- */
  $$(".gancho__cara").forEach(function (b) {
    b.addEventListener("click", function () {
      var si = b.getAttribute("aria-expanded") !== "true";
      $$(".gancho__cara").forEach(function (x) { var y = x === b && si; x.setAttribute("aria-expanded", y); document.getElementById(x.getAttribute("aria-controls")).hidden = !y; x.parentNode.classList.toggle("is-abierto", y); });
      if (si) b.parentNode.scrollIntoView({ block: "nearest", inline: "center", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
    });
  });
  pintarCarro();
})();
