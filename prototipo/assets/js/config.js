/* ==========================================================================
   PIPETS · CONFIGURACIÓN EDITABLE
   Aquí viven los datos de negocio que el sitio usa. Mientras sean null o
   estén vacíos, el sitio muestra [PENDIENTE] en vez de inventar.
   En Shopify (Fase D) esto pasa a: zonas de envío (Configuración > Envíos)
   y ajustes del tema.
   ========================================================================== */

window.PIPETS_CONFIG = {
  moneda: "CLP",          // precios con IVA incluido

  contacto: {
    whatsapp: null,       // [PENDIENTE] ej: "+56 9 1234 5678"
    correo: null,         // [PENDIENTE]
    instagram: "@pipets.cl",
    facebook: "Pipets"
  },

  despacho: {
    /* Zona de despacho propio en la RM, por comuna.
       Formato: "Ñuñoa": { precio: 2990, plazo: "24 a 48 h hábiles" }
       [PENDIENTE: comunas, precios y plazos definitivos] */
    zonaPropia: {},

    /* Courier para comunas fuera de la zona propia y regiones */
    courier: { precio: null, plazo: null },   // [PENDIENTE]

    /* Despacho gratis desde este monto (null = no hay) */
    gratisDesde: null                         // [PENDIENTE]
  },

  /* Las 52 comunas de la Región Metropolitana (dato público, no requiere validación) */
  comunasRM: [
    "Alhué", "Buin", "Calera de Tango", "Cerrillos", "Cerro Navia", "Colina",
    "Conchalí", "Curacaví", "El Bosque", "El Monte", "Estación Central",
    "Huechuraba", "Independencia", "Isla de Maipo", "La Cisterna", "La Florida",
    "La Granja", "La Pintana", "La Reina", "Lampa", "Las Condes", "Lo Barnechea",
    "Lo Espejo", "Lo Prado", "Macul", "Maipú", "María Pinto", "Melipilla",
    "Ñuñoa", "Padre Hurtado", "Paine", "Pedro Aguirre Cerda", "Peñaflor",
    "Peñalolén", "Pirque", "Providencia", "Pudahuel", "Puente Alto", "Quilicura",
    "Quinta Normal", "Recoleta", "Renca", "San Bernardo", "San Joaquín",
    "San José de Maipo", "San Miguel", "San Pedro", "San Ramón", "Santiago",
    "Talagante", "Tiltil", "Vitacura"
  ]
};
