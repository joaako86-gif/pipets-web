/* ==========================================================================
   PIPETS · PRODUCTOS DEL PROTOTIPO
   Nombres y precios (con IVA) del catálogo mayorista 2026. En Shopify esto pasa a Productos.
   Campos: sku, nombre, marca, para (perro|gato|ambos), tipo, precio, un (unidades por envase),
   u (nombre de la unidad), packs, resumen, uso, ej (true = producto de ejemplo, aún sin proveedor)
   ========================================================================== */
window.PIPETS_TIPOS = {
  alimento: "Alimento", snack: "Snacks", arena: "Arena", higiene: "Higiene", juguete: "Juguetes", paseo: "Paseo", descanso: "Descanso"
};
window.PIPETS_PRODUCTOS = [
  { sku: "EJ-P18", nombre: "Alimento perro adulto 18 kg", marca: "Producto de ejemplo", para: "perro", tipo: "alimento", precio: 36990, kg: 18, gr: 300, ej: true, resumen: "Muestra cómo se verá la ficha de un saco. Se reemplaza cuando tengamos proveedor.", uso: "Sigue la tabla de porciones del envase según el peso de tu perro." },
  { sku: "EJ-P3", nombre: "Alimento cachorro 3 kg", marca: "Producto de ejemplo", para: "perro", tipo: "alimento", precio: 14990, kg: 3, gr: 120, ej: true, resumen: "Muestra cómo se verá la ficha de un formato chico. Se reemplaza cuando tengamos proveedor.", uso: "Sigue la tabla de porciones del envase según la edad y el peso." },
  { sku: "EJ-G8", nombre: "Alimento gato adulto 8 kg", marca: "Producto de ejemplo", para: "gato", tipo: "alimento", precio: 29990, kg: 8, gr: 60, ej: true, resumen: "Muestra cómo se verá la ficha de un saco para gatos. Se reemplaza cuando tengamos proveedor.", uso: "Sigue la tabla de porciones del envase según el peso de tu gato." },

  { sku: "USA601", nombre: "Churu atún, 4 tubitos", marca: "Inaba", para: "gato", tipo: "snack", precio: 2990, un: 4, u: "tubito", packs: [1, 3, 6], resumen: "Snack cremoso sabor atún en tubitos de 14 g.", uso: "Abre el tubito y ofrécelo directo o sobre su alimento." },
  { sku: "USA603", nombre: "Churu pollo, 4 tubitos", marca: "Inaba", para: "gato", tipo: "snack", precio: 2990, un: 4, u: "tubito", packs: [1, 3, 6], resumen: "Snack cremoso sabor pollo en tubitos de 14 g.", uso: "Abre el tubito y ofrécelo directo o sobre su alimento." },
  { sku: "USA606", nombre: "Churu atún con salmón, 4 tubitos", marca: "Inaba", para: "gato", tipo: "snack", precio: 2990, un: 4, u: "tubito", packs: [1, 3, 6], resumen: "Snack cremoso sabor atún y salmón en tubitos de 14 g.", uso: "Abre el tubito y ofrécelo directo o sobre su alimento." },
  { sku: "USA693", nombre: "Churu Senior atún, 4 tubitos", marca: "Inaba", para: "gato", tipo: "snack", precio: 2990, un: 4, u: "tubito", packs: [1, 3, 6], resumen: "Línea para gatos de 10 años o más, sabor atún.", uso: "Abre el tubito y ofrécelo directo o sobre su alimento." },
  { sku: "USA691", nombre: "Churu Kitten atún", marca: "Inaba", para: "gato", tipo: "snack", precio: 3090, packs: [1, 3, 6], resumen: "Línea para gatitos, sabor atún.", uso: "Abre el tubito y ofrécelo directo o sobre su alimento." },
  { sku: "USA621", nombre: "Churu variedades de atún, 20 tubitos", marca: "Inaba", para: "gato", tipo: "snack", precio: 13990, un: 20, u: "tubito", destacado: 1, resumen: "Sabores surtidos de atún en un solo envase.", uso: "Abre el tubito y ofrécelo directo o sobre su alimento." },
  { sku: "USA653", nombre: "Churu atún y pollo, 50 tubitos", marca: "Inaba", para: "gato", tipo: "snack", precio: 33990, un: 50, u: "tubito", resumen: "El formato grande, con el menor precio por tubito.", uso: "Abre el tubito y ofrécelo directo o sobre su alimento." },
  { sku: "USD601", nombre: "Churu perro pollo, 8 tubitos", marca: "Inaba", para: "perro", tipo: "snack", precio: 6990, un: 8, u: "tubito", packs: [1, 3], destacado: 1, resumen: "Snack cremoso para perros, sabor pollo.", uso: "Ofrécelo directo del tubito, como premio o sobre su alimento." },
  { sku: "USD603", nombre: "Churu perro pollo y salmón, 8 tubitos", marca: "Inaba", para: "perro", tipo: "snack", precio: 6990, un: 8, u: "tubito", packs: [1, 3], resumen: "Snack cremoso para perros, sabor pollo y salmón.", uso: "Ofrécelo directo del tubito, como premio o sobre su alimento." },
  { sku: "LKD650", nombre: "Churu perro variedades, 50 tubitos", marca: "Inaba", para: "perro", tipo: "snack", precio: 33990, un: 50, u: "tubito", resumen: "Variedades de pollo en formato grande.", uso: "Ofrécelo directo del tubito, como premio o sobre su alimento." },
  { sku: "NN9602", nombre: "Dental 2 en 1 erizo, sabor pollo", marca: "Natura Nourish", para: "perro", tipo: "snack", precio: 13990, resumen: "Masticable con forma de erizo, sabor pollo.", uso: "Entrégalo con supervisión y agua fresca a mano." },

  { sku: "ALQU07", nombre: "Arena Quick Clumping 7 kg", marca: "America Litter", para: "gato", tipo: "arena", precio: 9990, kgA: 7, resumen: "Arena sanitaria aglutinante.", uso: "Llena la bandeja, retira lo aglutinado a diario y repón lo que falte." },
  { sku: "ALUS07", nombre: "Arena Ultra Scooping 7 kg", marca: "America Litter", para: "gato", tipo: "arena", precio: 14990, kgA: 7, destacado: 1, resumen: "Arena sanitaria de la línea Ultra Scooping.", uso: "Llena la bandeja, retira lo aglutinado a diario y repón lo que falte." },
  { sku: "ALCR04", nombre: "Arena de maíz biodegradable 4,6 kg", marca: "America Litter", para: "gato", tipo: "arena", precio: 18990, kgA: 4.6, resumen: "Alternativa vegetal, a base de maíz.", uso: "Llena la bandeja, retira los residuos a diario y repón lo que falte." },
  { sku: "ALGT04", nombre: "Arena de tofu 4 kg", marca: "America Litter", para: "gato", tipo: "arena", precio: 16790, kgA: 4, resumen: "Arena vegetal en gránulos de tofu.", uso: "Llena la bandeja, retira los residuos a diario y repón lo que falte." },

  { sku: "ZP0695", nombre: "Zeropelo, removedor de pelo", marca: "Two Brothers", para: "ambos", tipo: "higiene", precio: 13990, destacado: 1, resumen: "Para sacar pelo de sillones, ropa y alfombras.", uso: "Pásalo sobre la tela y descarta el pelo que junta." },
  { sku: "TBHYPL01", nombre: "Toallitas hipoalergénicas, 40 unidades", marca: "Two Brothers", para: "ambos", tipo: "higiene", precio: 4990, un: 40, u: "toallita", resumen: "Con aloe, miel, avena, lavanda y coco.", uso: "Para limpiar patas y pelaje después del paseo. Evita ojos y heridas." },
  { sku: "TX23476", nombre: "Bolsas compostables, 10 rollos", marca: "Trixie", para: "perro", tipo: "higiene", precio: 12990, un: 100, u: "bolsa", resumen: "10 rollos de 10 bolsas cada uno.", uso: "Lleva un rollo en la correa y ten repuesto en casa." },

  { sku: "6499", nombre: "Duraspikes jabalí", marca: "GiGwi", para: "perro", tipo: "juguete", precio: 24990, destacado: 1, resumen: "Juguete de la línea extra durable.", uso: "Supervisa el juego y retíralo si se rompe. Ningún juguete es indestructible." },
  { sku: "8489", nombre: "Dispensador de premios M", marca: "GiGwi", para: "perro", tipo: "juguete", precio: 12990, resumen: "Juguete de goma para rellenar con premios.", uso: "Rellena con premios y deja que los saque jugando." },
  { sku: "7144", nombre: "Varilla con pluma y ratón", marca: "GiGwi", para: "gato", tipo: "juguete", precio: 7990, resumen: "Varilla con pluma natural para jugar juntos.", uso: "Juega con tu gato y guárdala al terminar: las plumas se pueden tragar." },
  { sku: "7017", nombre: "Abeja Melody Chaser", marca: "GiGwi", para: "gato", tipo: "juguete", precio: 7990, resumen: "Suena cuando tu gato la mueve.", uso: "Déjala en el suelo y dale un toque para activar el sonido." },

  { sku: "8336", nombre: "Arnés Classic Line M", marca: "GiGwi", para: "perro", tipo: "paseo", precio: 11990, resumen: "Arnés talla M de la línea Classic.", uso: "Ajústalo de modo que quepan dos dedos entre el arnés y el cuerpo." },
  { sku: "8272", nombre: "Correa roja L", marca: "GiGwi", para: "perro", tipo: "paseo", precio: 10990, resumen: "Correa talla L para el paseo diario.", uso: "Revisa el mosquetón antes de cada salida." },
  { sku: "8330", nombre: "Cama redonda M azul y gris", marca: "GiGwi", para: "ambos", tipo: "descanso", precio: 45990, resumen: "Cama redonda talla M.", uso: "Ubícala en un lugar tranquilo, lejos de corrientes de aire." }
];
