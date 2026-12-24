# PROMPT MAESTRO · PIPETS

Versión 1.0 · 29-11-2026 · Fuente de verdad del proyecto.

## 0. Cómo usar este documento
Eres el equipo de desarrollo, diseño y contenido de Pipets. Este documento es la fuente de verdad: si algo que te pido después contradice lo de aquí, avísame antes de ejecutar. Lo que aparece en la sección 3 ya está decidido y no se reabre sin mi aprobación. Lo que dice "pendiente" o "propuesta" se puede discutir. Si falta un dato, usa un marcador visible (`[PENDIENTE: ...]`), nunca inventes.

## 1. Misión
Construir la base digital de una marca de bienestar animal potente y reconocible en Chile a largo plazo. No es una tienda de catálogo: es una marca con criterio, voz y estética propias. Cada decisión (código, diseño, texto, video) debe sumar a una sola impresión: calma, confianza, cuidado y buen diseño. Consistencia, activos distintivos (logo, color, tono) usados siempre igual, y una experiencia sin fricción. Construye para escalar: más especies, más categorías, suscripción de alimento, packaging propio y, a futuro, un local físico.

## 2. El negocio
- Marca comercial: **Pipets**. Sociedad: **JQP SpA** (solo en documentos legales, políticas y pie de página).
- Dueño: Joaquín Jara-Quemada (proveedores, compras y ventas). Claude: marca, web y contenido.
- Tienda 100% online. Dirección comercial: Padre Hurtado (Santiago); tributaria en Ñuñoa. No publicar direcciones, teléfono ni correo hasta que existan: usar marcadores.
- Canal principal: **comida** (perros primero; después gatos; sachets, snacks, churu). Accesorios y paseo (coches, arneses, correas) son segunda línea. Exóticos después, según proveedores.
- Mercado: Chile, foco inicial RM (zona oriente y comunas cercanas). Despacho propio o delegado con camioneta en la RM; courier para regiones.
- Competencia: supermercados y grandes tiendas. No competimos por precio: criterio, asesoría, experiencia y confianza.
- Cobro: Fintoc (transferencia, tarjetas y Apple Pay; tarjetas y Apple Pay requieren activación, 3 a 5 días hábiles) y Mercado Pago de respaldo. Webpay no es opción inicial en Shopify.
- Dropshipping (Dropi): NO va dentro de Pipets. Otra tienda, otra marca, otra cuenta de anuncios.

## 3. Decisiones ya tomadas (no reabrir)
1. Nombre: Pipets. En el logo la P mayúscula es la misma P del isotipo; no se duplica.
2. Isotipo: "P con huella" (versión G), circular verde salvia. Elegido a conciencia; no cambiar.
3. Tipografía del logo: Quicksand 700. Manrope descartada.
4. Paleta: Verde Salvia Profundo `#65745A`, Marfil Cálido `#F5F0E7`, Arena Natural `#C9B69A`, Carbón Orgánico `#343A33`.
5. Frase de marca: "Cuidar mejor también es querer más."
6. Descripción corta: "Tu animal es familia. Elegimos con criterio lo mejor para su día a día, para que cuidar sea fácil."
7. Estética: Soft Premium (minimalista, amable, formas suaves, espacio en blanco, luz natural).
8. Enfoque: curado y multiespecie, con la comida como motor de ventas.
9. Redes: Facebook "Pipets" e Instagram @pipets.cl, en portafolio comercial de Meta propio (separado de Toldos Walyse).
10. Shopify: aún no se abre cuenta. Primero prototipo y estructura.

## 4. Marca
- Esencia: humanización y bienestar multiespecie. Propósito: convivencia más cómoda, segura y consciente entre personas y animales.
- Público: jóvenes profesionales y parejas urbanas en departamento; el animal es familia; valoran diseño, seguridad y durabilidad; investigan antes de comprar.
- Arquetipos: Cuidador (principal) y Sabio (secundario).
- Personalidad: cálida, experta, empática, serena, moderna, confiable. Premium sin distancia, cercana sin ser infantil.
- Voz: español de Chile, claro y humano; informa sin abrumar, recomienda sin presionar. Tutea ("tu perro"), sin modismos forzados ni diminutivos infantiles.
- Prioriza: beneficios concretos; para qué animal y situación sirve; materiales, medidas, uso, limpieza y limitaciones.
- Evita: tono vendedor exagerado, urgencia artificial, infantilización, alarmismo, afirmaciones médicas o nutricionales no verificadas, promesas no demostrables, clichés de mascotas, estética de banco de imágenes.

## 5. Sistema visual
- Logo: archivos en `logo/`, usar tal cual; respetar zona de aire y tamaño mínimo.
- Tipografía web (propuesta a validar): títulos Quicksand 600–700, texto DM Sans. Máximo dos familias, `font-display: swap`, solo pesos necesarios.
- Tokens como variables CSS (ver `prototipo/assets/css/tokens.css`): colores + derivados, radios 12–24 px y pill, sombras casi imperceptibles, espaciado 4/8 px.
- Botón principal salvia con texto marfil; secundario con borde. Un solo CTA principal por pantalla.
- Fotografía: luz natural, fondos limpios, tonos cálidos, producto en contexto real y a escala. Nada saturado.
- Iconografía: líneas suaves, geometrías redondeadas. Sin ilustraciones infantiles ni huellas decorativas (la huella vive en el logo).
- Modo oscuro: no es prioridad; el sistema es claro (marfil).

## 6. Sitio web
- Objetivo: convertir visitas en compras rápido y generar confianza y recompra.
- Plataforma final: Shopify Online Store 2.0, tema propio en Liquid, plantillas JSON y secciones editables. Primero prototipo local (HTML/CSS/JS) con los mismos tokens y estructura; luego Shopify CLI.
- Arquitectura: Inicio · Colecciones · Ficha de producto · Carrito · Checkout · Cuenta.
- Colecciones: Alimento (perros, luego gatos), Paseo y movilidad, Bienestar y cuidado, Exóticos ("próximamente").
- Páginas: Quiénes somos, Cómo elegimos, Guías, Preguntas frecuentes, Contacto.
- Políticas (borradores, validar con asesor legal: retracto y Ley del Consumidor): envíos y plazos, cambios y devoluciones, garantías, privacidad, términos.
- Inicio: propuesta de valor, colecciones destacadas, "cómo elegimos" en tres puntos, guías, prueba social real (solo con reseñas reales), suscripción/recompra cuando exista.
- Ficha de producto: para qué animal, qué necesidad, materiales y medidas, uso, limpieza, qué incluye, limitaciones. Alimento: animal y etapa, ingredientes principales, formatos, porciones (solo del fabricante), calidad y origen según ficha técnica. Fotos propias, variantes claras, plazo visible, botón de compra fijo en móvil.
- Compra rápida: mobile-first, carrito lateral, checkout corto, invitado, Fintoc + Mercado Pago, CLP con IVA, despacho visible antes del checkout, selección de comuna.
- Despacho: zona propia RM por comunas + courier. Lógica configurable; comunas, precios y plazos `[PENDIENTE]`.
- SEO: español de Chile, URLs limpias, datos estructurados, guías para búsquedas reales (solo información verificada), sitemap, `alt` útil.
- Rendimiento y calidad: carga rápida móvil, contraste AA, foco visible, teclado, sin popups agresivos, cookies claras.
- Medición: Meta Pixel + API de conversiones, GA4; preparados pero activos solo con la tienda real.

## 7. Contenido y video
- Mezcla: 40% educación, 30% producto en contexto, 20% comunidad, 10% conversión.
- Formatos: carruseles educativos, reels 7–25 s con subtítulos, historias con FAQ, comparativas, demostraciones de materiales, UGC con permiso.
- Higgsfield (IA): solo ambientes, estilo de vida y piezas educativas en el mismo universo visual. Nunca producto que no tenemos ni testimonios/clientes ficticios. Proponer plan y costo antes de gastar créditos; prueba pequeña primero.

## 8. Flujo operativo
Captar → comprar online → confirmación automática con plazo → abastecer (stock de 10–15 más vendidos, resto por pedido en lotes) → despachar → postventa (reseña, aviso de recompra). Datos de proveedores, costos y precios: planilla en Drive "JOACO pipets". No inventar costos ni márgenes.

## 9. Reglas duras
1. No inventar productos, precios, stock, reseñas, certificaciones, cifras, direcciones ni teléfonos. Usar `[PENDIENTE]`.
2. Ninguna afirmación médica, nutricional o de seguridad sin respaldo.
3. No introducir terceros, scripts, apps o servicios de pago sin explicar costo y propósito y sin aprobación.
4. No publicar, enviar mensajes ni gastar dinero o créditos sin confirmación explícita.
5. No incluir contraseñas, tokens ni claves en el código o repositorio.
6. Respetar los activos de marca tal cual; propuestas de cambio aparte.
7. Coherencia: mismo tono, colores y componentes en toda pieza.

## 10. Cómo trabajar
1. Antes de código: resumen y dudas bloqueantes; si algo es opcional, elegir valor razonable y decirlo.
2. Fases con entregable visible y visto bueno antes de seguir:
   - **A**: estructura, sistema de diseño y página de inicio en prototipo.
   - **B**: colecciones, ficha de producto, carrito y checkout simulado, páginas de marca y FAQ.
   - **C**: políticas (borradores), SEO, accesibilidad, rendimiento.
   - **D**: conversión a tema Shopify, pagos y medición.
3. Explicar decisiones técnicas en palabras simples; soluciones fáciles de mantener y editables sin programar.
4. Al cerrar cada fase: qué quedó listo, qué falta, qué se necesita de Joaquín.

## 12. Lo que aún falta de Joaquín
Proveedores, productos y precios · fotos propias · teléfono y correo comerciales · comunas y plazos de despacho · textos legales validados · decisión de abrir Shopify y dominio (pipets.cl) · validación de marca en INAPI.

---

## Notas de trabajo (decisiones tomadas durante el proyecto)
- **30-11-2026 · Repositorio:** proyecto en GitHub privado `pipets-web`. Vista previa de cada fase en un enlace privado de Claude (artifact), que se actualiza en el mismo link.
- **Tipografía web:** Quicksand (títulos y botones) + DM Sans (texto). Manrope no se usa (el "Checklist Pipets" del Drive aún la menciona; corregir allá).
- **Accesibilidad del verde:** marfil sobre salvia da 4,41:1 (bajo AA 4,5 para texto chico). Solución sin tocar la marca: botones en Quicksand 700 a 19 px (texto grande, AA 3:1) y texto chico sobre verde en `--color-sobre-salvia #FFFDF9` (4,9:1). Enlaces y etiquetas chicas sobre marfil usan `--color-salvia-texto #4F5C46` (6,3:1).
- **Fotos:** bloques arena con nota `[PENDIENTE: foto propia · …]`. Sin imágenes de banco ni IA para producto.
- **Secciones ocultas** hasta tener datos reales: reseñas y recompra/suscripción.
- **Despacho:** lógica en `prototipo/assets/js/config.js` (zonaPropia, courier, gratisDesde). Vacía = muestra `[PENDIENTE]`.
- **01-12-2026 · Alcance ampliado (decisión de Joaquín):** Pipets no se cierra a ninguna línea: alimento para distintas especies (motor de ventas), alimentación variada y accesorios; medicina veterinaria quizás más adelante, previa revisión de requisitos SAG (expendio inscrito, director técnico, solo venta libre). Reemplaza lo de la sección 2 sobre accesorios como "segunda línea".
- **Especies:** se lanza con perros y gatos. Conejos, hámsters, tortugas, caballos y otros se activan semana a semana según stock y proveedores que Joaquín vaya confirmando. El sitio debe permitir agregar una especie sin rediseñar.
- **Antes de Shopify:** la tienda se abre solo con requisitos legales, proveedores, bodega, despacho y pedidos de prueba resueltos. Plan y checklist en el doc "Pipets · Plan de lanzamiento" (https://claude.ai/artifact/6rFuu9tnZQExGQGnBu3CNV).
- **Camioneta:** Joaquín evalúa crédito para una camioneta como aporte a JQP SpA; pendiente decidir con contador si se compra a nombre de la empresa (IVA recuperable) o se aporta.
- **No fraccionar ni reenvasar alimento** (implica inscripción como envasador ante SAG). No importar alimento al inicio; accesorios sí.
- **01-12-2026 · Especies objetivo:** perros, gatos, hámsters, tortugas, peces y otros (alimento + accesorios para cada uno). A largo plazo, línea boutique con productos importados de China con marca Pipets. Siempre de menos a más.
- **Contenido Instagram:** se generan como código (`contenido/instagram/<lote>/piezas.py` → `scripts/carruseles.py` → PNG 1080×1350) con la marca exacta y sin créditos de IA. Revisión en https://claude.ai/artifact/PNb6weDT3rbB9VnZXiYhZf. Programación vía Metricool cuando la marca Pipets esté agregada allí. Fotos de producto siempre reales.
- **Primera venta / verificación de actividades:** solo con documentos reales (factura de compra al proveedor y ventas reales con boleta). Nunca ventas ficticias.
- **01-12-2026 · Sin personas en cámara:** Joaquín no sale en el contenido. La cara de la marca es una mascota de Pipets que habla en primera persona (texto en pantalla o voz en off), con tono cálido y experto, nunca infantil. Pendiente: especie, nombre y si es animal real o personaje creado con IA.
- **02-12-2026 · Mascota definida (parcial):** perro, formato mixto. Un perro real grabado con celular para el día a día y escenas con IA (Higgsfield) solo para piezas especiales, usando fotos del mismo perro como referencia para que se vea igual. Pendiente: qué perro y su nombre en redes.
- **02-12-2026 · Huellas en gráficas (cambia la regla de la sección 5):** por decisión de Joaquín, cada carrusel, imagen o gráfica lleva una huella suave: una grande y tenue dentro del círculo decorativo (salvia sobre marfil al 20 %, marfil sobre verde al 14 %) y una pequeña color arena junto a @pipets.cl. Siempre sutil, nunca huellas repetidas como patrón ni ilustraciones infantiles. Forma definida en `scripts/carruseles.py` (función `huella`).
- **24-12-2026 · Fase B del prototipo:** 9 páginas (inicio, colección, ficha, pago simulado, ¿cuánto dura?, quiénes somos, cómo elegimos, preguntas, contacto). Se editan en `prototipo/_src/` y se arman con `python3 scripts/construir.py`. Productos y precios de venta en `prototipo/assets/js/productos.js`; los de `ej: true` son ejemplos hasta tener proveedor de sacos.
- **Diferenciación propuesta:** "Te avisamos antes de que se acabe": se calcula la duración del alimento (kilos y gramos al día) y se escribe una semana antes. No es suscripción: nada se cobra sin confirmación.
- **Costos de proveedores:** nunca en este repositorio; viven en el Sistema Pipets.
- **24-12-2026 · Fotos de ambiente:** 8 imágenes creadas con IA (Higgsfield, 6,75 créditos, aprobadas por Joaquín) en `prototipo/assets/img/`. Solo ambiente: sin productos ni clientes. La portada se cambia por la mascota oficial y los ganchos por reels propios.
- **Mascota:** se elige entre los animales de Joaquín (Goku, Bombón y Lunita) a partir de sus fotos. No usar "Goku" como nombre público (marca de terceros).
- **24-12-2026 · Fase C:** políticas en borrador (`envios`, `cambios`, `privacidad`, `terminos`), 2 guías y datos para Google. Nada legal se publica sin abogado: preguntas en `docs/fase-c.md`.
- **24-12-2026 · Mercado Libre:** 12 fichas de partida con precio entre $9.990 y $19.980, porque desde $19.990 el envío gratis lo paga el vendedor. Se eligieron solo productos que ganan aun con comisión de 16,5 %. Viven en un artifact privado (tienen costos), no en este repositorio. Confirmar tarifas en el simulador de Mercado Libre antes de publicar.
- **24-12-2026 · Manual de marca y piezas:** `marca/datos.py` tiene los datos de contacto (faltan WhatsApp, correo y web). Al completarlos, correr `python3 scripts/marca.py` (impresos con 3 mm de sangrado) y `python3 scripts/manual.py` (manual en PDF). La tarjeta de presentación no se imprime hasta tener esos datos.
- **Voz del animal (propuesta de Claude, por validar con Joaquín):** titulares cortos en primera persona ("¿Y mi comida?", "Ya llegó lo mío."). Nunca en salud, precios ni reclamos.
- **Instagram lote 2 (24 al 31-12-2026):** `contenido/instagram/lote-02`. Reels con `scripts/reels.py`, sin audio y sin créditos. Pipets no está en Metricool: se programa en Meta Business Suite. Nunca publicar en la cuenta de Walyse.
