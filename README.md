# Pipets · sitio web

Prototipo de la tienda online de Pipets (bienestar animal, Chile). La fuente de verdad del proyecto es [`CLAUDE.md`](CLAUDE.md).

## Ver el prototipo
- **Enlace privado de revisión:** https://claude.ai/artifact/SDSNgJu7DNoXf1pJjLeBxK (se actualiza en cada fase).
- **En tu computador:** abre `prototipo/index.html` en el navegador (doble clic). No necesita instalar nada.

## Estructura
```
logo/                     Logos originales (no editar)
prototipo/
  index.html              Página de inicio
  sistema.html            Sistema de diseño (colores, tipografía, componentes)
  assets/css/tokens.css   Colores, tipografía, medidas: la base de todo
  assets/css/base.css     Reglas generales
  assets/css/components.css  Botones, tarjetas, header, carrito, footer
  assets/css/sections.css    Secciones del inicio
  assets/js/config.js     Datos editables: despacho por comuna, contacto
  assets/js/main.js       Interacciones (menú, carrito, comuna)
scripts/build-artifact.py Arma la versión publicable del prototipo
docs/                     Notas por fase
```

Cada sección del HTML lleva un comentario con el nombre que tendrá en Shopify (`sections/hero.liquid`, etc.), para que la conversión de la Fase D sea directa.

## Fases
- [x] **A** · Sistema de diseño + inicio
- [ ] **B** · Colecciones, ficha de producto, carrito y checkout simulado, páginas de marca, FAQ
- [ ] **C** · Políticas (borradores), SEO, accesibilidad, rendimiento
- [ ] **D** · Tema Shopify, pagos y medición
