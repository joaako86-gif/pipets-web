"""
Pipets · Lote 01 de Instagram (lanzamiento).
Contenido de cada carrusel. Lo lee scripts/carruseles.py para generar
las imágenes 1080x1350 (formato 4:5 de Instagram).

Tipos de lámina:
  portada  -> fondo salvia, título grande
  texto    -> fondo marfil, etiqueta + título + cuerpo
  filtro   -> fondo marfil, número de filtro grande
  cierre   -> fondo salvia, llamado a la acción
"""

CARRUSELES = [
    {
        "id": "01-presentacion",
        "titulo": "Hola, somos Pipets",
        "laminas": [
            {"tipo": "portada", "etiqueta": "Hola, somos Pipets", "titulo": "Cuidar mejor también es querer más."},
            {"tipo": "texto", "etiqueta": "Lo que creemos", "titulo": "Tu animal es familia.",
             "cuerpo": "Por eso elegimos con criterio lo mejor para su día a día, para que cuidar sea fácil."},
            {"tipo": "texto", "etiqueta": "Lo que hacemos", "titulo": "Alimento y accesorios, elegidos con calma.",
             "cuerpo": "Revisamos cada producto antes de ofrecerlo y te lo llevamos a la puerta."},
            {"tipo": "texto", "etiqueta": "Con quiénes partimos", "titulo": "Perros y gatos.",
             "cuerpo": "Muy pronto: hámsters, tortugas, peces y más."},
            {"tipo": "cierre", "titulo": "¿No sabes cuál elegir?",
             "cuerpo": "Escríbenos por mensaje directo y te ayudamos, sin presión."},
        ],
        "caption": (
            "Hola, somos Pipets 🌿\n\n"
            "Creemos que tu animal es familia. Por eso elegimos con criterio lo mejor para su día a día: "
            "alimento y accesorios revisados antes de llegar a tu casa.\n\n"
            "Partimos con perros y gatos. Muy pronto, hámsters, tortugas, peces y más.\n\n"
            "¿Tienes dudas sobre qué darle o qué necesita? Escríbenos por DM.\n\n"
            "Cuidar mejor también es querer más.\n\n"
            "#Pipets #MascotasChile #PerrosChile #GatosChile #Santiago"
        ),
    },
    {
        "id": "02-como-elegimos",
        "titulo": "Cómo elegimos",
        "laminas": [
            {"tipo": "portada", "etiqueta": "Cómo elegimos", "titulo": "Antes de llegar a tu casa, pasa por tres filtros."},
            {"tipo": "filtro", "numero": "1", "titulo": "Primero, la ficha técnica.",
             "cuerpo": "Revisamos ingredientes, materiales, medidas y origen según lo que declara el fabricante. Si la información no es clara, no entra."},
            {"tipo": "filtro", "numero": "2", "titulo": "Luego, la vida real.",
             "cuerpo": "Cada producto tiene que responder para qué animal es, qué resuelve, cómo se usa, cómo se limpia y cuáles son sus límites."},
            {"tipo": "filtro", "numero": "3", "titulo": "Al final, un catálogo corto.",
             "cuerpo": "Preferimos pocas opciones bien elegidas a muchas que solo compiten por precio. Así es más fácil decidir."},
            {"tipo": "cierre", "titulo": "No vendemos todo.",
             "cuerpo": "Vendemos lo que podemos explicar y recomendar."},
        ],
        "caption": (
            "¿Cómo decidimos qué vender? 🔍\n\n"
            "Cada producto pasa por tres filtros antes de llegar a Pipets:\n"
            "1. La ficha técnica: si la información no es clara, no entra.\n"
            "2. La vida real: para qué animal es, qué resuelve y cuáles son sus límites.\n"
            "3. Un catálogo corto: pocas opciones bien elegidas.\n\n"
            "No vendemos todo. Vendemos lo que podemos explicar y recomendar.\n\n"
            "Guarda este post y cuéntanos: ¿qué miras tú antes de comprarle algo a tu mascota?\n\n"
            "#Pipets #MascotasChile #TenenciaResponsable #PerrosChile #GatosChile"
        ),
    },
    {
        "id": "03-que-ofrecemos",
        "titulo": "Qué ofrecemos",
        "laminas": [
            {"tipo": "portada", "etiqueta": "Qué encontrarás", "titulo": "Lo que necesita, sin vueltas."},
            {"tipo": "texto", "etiqueta": "Alimento", "titulo": "Para cada etapa y tamaño.",
             "cuerpo": "Opciones premium e intermedias para perros y gatos: cachorros, adultos y senior."},
            {"tipo": "texto", "etiqueta": "Accesorios", "titulo": "Para el día a día.",
             "cuerpo": "Paseo, descanso y alimentación. Elegidos por su uso real, no solo por cómo se ven."},
            {"tipo": "texto", "etiqueta": "Despacho", "titulo": "Te lo llevamos.",
             "cuerpo": "Despacho propio en Santiago y courier a regiones. Te confirmamos el plazo antes de pagar."},
            {"tipo": "cierre", "titulo": "Pide por mensaje directo.",
             "cuerpo": "Muy pronto, nuestra tienda online."},
        ],
        "caption": (
            "Esto es lo que vas a encontrar en Pipets 🐶🐱\n\n"
            "• Alimento para perros y gatos, por etapa y tamaño.\n"
            "• Accesorios para el día a día: paseo, descanso y alimentación.\n"
            "• Despacho propio en Santiago y courier a regiones, con el plazo confirmado antes de pagar.\n\n"
            "Por ahora atendemos por mensaje directo. Muy pronto, tienda online.\n\n"
            "¿Qué te gustaría encontrar? Te leemos en comentarios.\n\n"
            "#Pipets #AlimentoParaPerros #AlimentoParaGatos #MascotasChile #Santiago"
        ),
    },
    {
        "id": "05-cambio-de-alimento",
        "titulo": "Antes de cambiar el alimento",
        "laminas": [
            {"tipo": "portada", "etiqueta": "Guía rápida", "titulo": "Antes de cambiar el alimento de tu perro."},
            {"tipo": "filtro", "numero": "1", "titulo": "Revisa que sea para su etapa.",
             "cuerpo": "La etiqueta indica si es para cachorro, adulto o senior, y para qué tamaño de raza."},
            {"tipo": "filtro", "numero": "2", "titulo": "Haz el cambio de a poco.",
             "cuerpo": "Mezcla el alimento nuevo con el anterior de forma gradual, siguiendo la guía de transición del fabricante."},
            {"tipo": "filtro", "numero": "3", "titulo": "Observa cómo lo recibe.",
             "cuerpo": "Fíjate en su apetito, su energía y sus deposiciones durante los primeros días."},
            {"tipo": "filtro", "numero": "4", "titulo": "Ante cualquier duda, su veterinario.",
             "cuerpo": "Si tiene alguna condición de salud o dieta especial, consulta antes de cambiar."},
            {"tipo": "cierre", "titulo": "Guarda esta guía.",
             "cuerpo": "Y si quieres ayuda para elegir, escríbenos."},
        ],
        "caption": (
            "¿Vas a cambiar el alimento de tu perro? Antes, revisa esto 👇\n\n"
            "1. Que sea para su etapa y tamaño.\n"
            "2. Haz el cambio de a poco, siguiendo la guía de transición del fabricante.\n"
            "3. Observa su apetito, energía y deposiciones los primeros días.\n"
            "4. Si tiene alguna condición de salud, consulta primero a su veterinario.\n\n"
            "Guarda este post para cuando lo necesites.\n\n"
            "#Pipets #AlimentoParaPerros #PerrosChile #ConsejosParaMascotas #MascotasChile"
        ),
    },
]

REEL = {
    "id": "04-reel-primera-compra",
    "titulo": "Reel · Detrás de escena: la primera compra",
    "duracion": "12 a 15 segundos, vertical 9:16, grabado con celular",
    "tomas": [
        ("0–3 s", "Plano de la camioneta o la bodega abriéndose. Texto en pantalla: \"Así empieza Pipets\""),
        ("3–7 s", "Llegan los primeros sacos y cajas; manos ordenándolos sobre pallets. Texto: \"Nuestra primera compra\""),
        ("7–11 s", "Primer plano de una etiqueta siendo revisada (fecha de vencimiento, etapa). Texto: \"Revisamos cada ficha\""),
        ("11–15 s", "Isotipo de Pipets sobre fondo salvia. Texto: \"Cuidar mejor también es querer más\""),
    ],
    "audio": "Música tranquila de la biblioteca de Instagram, sin voz.",
    "caption": (
        "Así empieza Pipets 📦🌿\n\n"
        "Llegó nuestra primera compra. Antes de ofrecer cada producto, revisamos su ficha, su fecha y para quién es.\n\n"
        "Pronto te mostramos todo lo que llegó. ¿Qué te gustaría ver primero?\n\n"
        "#Pipets #Emprendimiento #MascotasChile #DetrásDeEscena"
    ),
}
