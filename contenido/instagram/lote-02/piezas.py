"""Pipets · Lote 02 · semana del 24 al 31 de diciembre de 2026. Fotos de ambiente creadas con IA."""
IA = "\n\nFoto de ambiente creada con IA."
f = lambda foto, titulo, etiqueta="", cuerpo="", pos="50% 50%", alto=1350: dict(tipo="foto", foto=foto, titulo=titulo, etiqueta=etiqueta, cuerpo=cuerpo, pos=pos, alto=alto)
n = lambda i, t, c: dict(tipo="filtro", numero=str(i), titulo=t, cuerpo=c)
c = lambda t, x: dict(tipo="cierre", titulo=t, cuerpo=x)
CARRUSELES = [
 dict(id="01-no-va-en-su-plato", titulo="Lo que no va en su plato en las fiestas", laminas=[
  f("plato.jpg", "Te va a mirar así toda la cena.", "Fiestas de fin de año", "Lo que no va en su plato, aunque insista."),
  n(1, "Chocolate.", "Tampoco pan de pascua ni queques con cacao. El más amargo es el más riesgoso."),
  n(2, "Uvas y pasas.", "Revisa el pan de pascua y la ensalada. No hay una cantidad que se considere segura."),
  n(3, "Cebolla y ajo.", "Crudos o cocidos. Ojo con el pavo, los adobos y las salsas."),
  n(4, "Huesos cocidos y alcohol.", "Bota los huesos en una bolsa cerrada y deja los vasos fuera de su alcance."),
  n(5, "Dulces sin azúcar.", "Algunos llevan xilitol, un endulzante peligroso para los perros. Revisa la etiqueta."),
  c("¿Comió algo de esto?", "Llama a su veterinario y dile qué comió, cuánto y a qué hora. No esperes a ver síntomas.")],
  caption="En las cenas de estos días te va a mirar así. Resiste 👀\n\nLo que no va en su plato:\n• Chocolate\n• Uvas y pasas, también las del pan de pascua\n• Cebolla y ajo, crudos o cocidos\n• Huesos cocidos y alcohol\n• Dulces sin azúcar con xilitol\n\nSi comió algo de la lista, llama a su veterinario sin esperar síntomas.\n\nMándaselo a quien siempre le da comida por debajo de la mesa." + IA + "\n\n#Pipets #PerrosChile #GatosChile #FinDeAño #MascotasChile"),
 dict(id="02-navidad", titulo="Navidad", laminas=[f("juntos.jpg", "El mejor regalo ya vive contigo.", "Feliz Navidad", pos="38% 50%")],
  caption="Hoy no hay nada que comprar. Hay siesta 🎄\n\nFeliz Navidad de parte de Pipets.\n\n¿Con quién estás pasando el día? Muéstranos su foto en comentarios." + IA + "\n\n#Pipets #FelizNavidad #PerrosChile #GatosChile"),
 dict(id="05-leer-la-etiqueta", titulo="Cómo leer la etiqueta", laminas=[
  dict(tipo="portada", etiqueta="Guía rápida", titulo="El frente del saco vende. Lo útil está atrás."),
  n(1, "Para quién es.", "Especie, etapa y tamaño de raza. Si no calza con tu perro, no sigas leyendo."),
  n(2, "Los primeros cinco ingredientes.", "Suelen ir de mayor a menor cantidad. Un nombre específico dice más que uno general."),
  n(3, "El análisis garantizado.", "Proteína, grasa, fibra y humedad. Compara seco con seco y húmedo con húmedo."),
  n(4, "La porción diaria.", "Con esos gramos sabes cuánto dura el saco y cuánto cuesta al día."),
  n(5, "Vencimiento y lote.", "Que alcances a terminarlo antes. Y guarda el envase por si hay un problema."),
  c("Guárdalo para tu próxima compra.", "¿Dudas con una etiqueta? Mándanos la foto por mensaje.")],
  caption="La próxima vez que compres alimento, da vuelta el saco 🔎\n\n1. Para quién es\n2. Los primeros cinco ingredientes\n3. El análisis garantizado\n4. La porción diaria\n5. Vencimiento y lote\n\nGuárdalo y mándanos la foto de la etiqueta si te quedan dudas. Si tu animal tiene una dieta indicada, decide su veterinario.\n\n#Pipets #AlimentoParaPerros #PerrosChile #MascotasChile"),
 dict(id="07-ano-nuevo-ruidos", titulo="Año Nuevo sin tanto susto", laminas=[
  f("gato-puerta.jpg", "Mañana a las 12 le va a dar susto.", "Año Nuevo", "Prepáralo hoy.", "50% 40%"),
  n(1, "Paseo temprano.", "Sal de día y siempre con correa. En la noche, mejor en casa."),
  n(2, "Puertas y ventanas cerradas.", "Hazlo antes de los primeros ruidos. Con el susto pueden escapar."),
  n(3, "Un refugio.", "Su cama o una caja con una manta, en la pieza más silenciosa y con poca luz."),
  n(4, "Placa al día.", "Revisa que su collar tenga tu teléfono actual y que el chip esté registrado."),
  n(5, "Ruido conocido.", "Música suave o la tele. Quédate cerca y no lo saques a la fuerza de su refugio."),
  c("¿Lo pasa muy mal?", "Habla hoy con su veterinario. No le des remedios por tu cuenta.")],
  caption="Los ruidos de Año Nuevo se preparan el día antes 🎆\n\n• Paseo temprano y con correa\n• Puertas y ventanas cerradas\n• Un refugio tranquilo\n• Placa con tu teléfono actual\n• Música suave y compañía\n\nSi lo pasa muy mal, habla hoy con su veterinario. No le des remedios por tu cuenta.\n\nCompártelo: puede evitar que alguien pierda a su compañero." + IA + "\n\n#Pipets #AñoNuevo #PerrosChile #GatosChile #MascotasChile"),
 dict(id="08-chao-2026", titulo="Chao 2026", laminas=[f("perros.jpg", "Que el 2027 nos pille paseando.", "Feliz Año Nuevo", pos="46% 50%")],
  caption="Menos apuro, más vueltas a la plaza 🌿\n\nGracias por acompañarnos en el comienzo de Pipets. Nos vemos en 2027.\n\n¿Cuál fue el mejor momento que pasaste con tu animal este año?" + IA + "\n\n#Pipets #FelizAñoNuevo #PerrosChile #GatosChile"),
 dict(id="historias", titulo="Historias", laminas=[
  f("juntos.jpg", "¿Quién manda en tu casa?", cuerpo="Vota aquí abajo.", pos="38% 50%", alto=1920),
  f("perro-sofa.jpg", "¿De quién es el sofá?", cuerpo="Muéstranos la prueba.", alto=1920),
  f("perro-juguete.jpg", "¿Cuánto duró el último juguete?", cuerpo="Cuéntanos la verdad.", alto=1920)],
  caption="Historia 1: agrega la encuesta \"Perro / Gato\".\nHistoria 2: agrega el sticker de preguntas o \"Agrega la tuya\".\nHistoria 3: agrega el sticker de preguntas.\nPon el sticker en el espacio libre bajo el texto."),
]
