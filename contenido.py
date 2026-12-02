# ============================================================
# M7: EL DESAFÍO DEL EQUIPO - CONTENIDO DEL JUEGO (versión 6.0)
# Historia: el profesor Ramfis deja un proyecto a 30 días. El
# jugador lidera al equipo durante 7 misiones (una por hábito de
# Covey), con 3 situaciones cada una. Al terminar, el equipo queda
# un estilo de líder (1-2 jugadores) o un rol en el grupo (3-4).
# Para ampliar el juego basta con editar estas listas.
# Autor: Jesús Jacinto Fabián
# ============================================================

MAX_JUGADORES = 4
SITUACIONES_POR_MISION = 3
SITUACIONES_POR_HABITO = 5        # banco: el juego elige 3 de 5 en cada partida
CONFIANZA_INICIAL = 50

# Puntos según la calidad de la decisión
PUNTOS = {"optima": 10, "regular": 4, "mala": 0, "tiempo": 0}
# Cuenta bancaria emocional: depósito o retiro con cada compañero presente
CONFIANZA = {"optima": 6, "regular": 1, "mala": -6, "tiempo": -4}
PUNTOS_EVENTO = {"optima": 8, "regular": 3, "mala": 0, "tiempo": 0}
PUNTOS_RETO = 2                   # por cada respuesta correcta en un mini-reto
CALIDAD_TEXTO = {"optima": "Decisión efectiva", "regular": "Decisión a medias",
                 "mala": "Decisión poco efectiva", "tiempo": "Se acabó el tiempo"}

DIFICULTADES = [
    {"nombre": "Aprendiz", "mult": 1.0, "castigo": 0.5, "tiempo": None, "pistas": True,
     "detalles": ["Sin límite de tiempo", "Pistas en cada situación",
                  "Castigos a la mitad", "Puntos x1"]},
    {"nombre": "Líder", "mult": 1.5, "castigo": 1.0, "tiempo": 25, "pistas": False,
     "detalles": ["25 segundos por decisión", "Sin pistas",
                  "Castigos normales", "Puntos x1.5"]},
    {"nombre": "Líder Experto", "mult": 2.0, "castigo": 1.5, "tiempo": 15, "pistas": False,
     "detalles": ["15 segundos por decisión", "Sin pistas",
                  "Castigos x1.5", "Puntos x2"]},
]

# ============================================================
# PERSONAJES (dibujados con código en graficos.py)
# ============================================================

PERSONAJES = {
    "ramfis": {"nombre": "Prof. Ramfis", "piel": (214, 170, 136), "pelo": (74, 72, 76),
               "estilo": "raya", "ropa": (70, 72, 82), "tipo_ropa": "traje", "lentes": False,
               "canas": True, "rasgos": ["Mentor", "Profesor del curso"]},
    "carlos": {"nombre": "Carlos", "piel": (196, 142, 104), "pelo": (38, 30, 28),
               "estilo": "corto", "ropa": (46, 120, 190), "tipo_ropa": "camisa", "lentes": False,
               "rasgos": ["Programa muy bien", "Competitivo"]},
    "sofia": {"nombre": "Sofía", "piel": (242, 206, 178), "pelo": (122, 72, 42),
              "estilo": "largo", "ropa": (196, 78, 110), "tipo_ropa": "camiseta", "lentes": False,
              "rasgos": ["Creativa", "Diseño visual"]},
    "diego": {"nombre": "Diego", "piel": (150, 104, 76), "pelo": (28, 22, 22),
              "estilo": "rizado", "ropa": (60, 140, 96), "tipo_ropa": "sueter", "lentes": True,
              "rasgos": ["Investiga y analiza", "Reservado"]},
    "ana": {"nombre": "Ana", "piel": (214, 164, 124), "pelo": (52, 36, 32),
            "estilo": "mono", "ropa": (228, 146, 44), "tipo_ropa": "camiseta", "lentes": False,
            "rasgos": ["Organizada", "Responsable"]},
}
EQUIPO = ["carlos", "sofia", "diego", "ana"]

# ============================================================
# ESTILOS DE LÍDER (1 o 2 jugadores) Y ROLES DEL GRUPO (3 o 4)
# Los estilos agrupan los hábitos como lo hace Covey: hábitos 1-2
# (visión), 3 (autogestión), 4-5 (relaciones) y 6-7 (equipo y
# renovación). emblema = (dibujo, color)
# ============================================================

ESTILOS_LIDER = [
    {"id": "visionario", "nombre": "Líder Visionario", "habitos": [0, 1], "emblema": ("brujula", (52, 120, 246)),
     "desc": "Tomas la iniciativa y sabes hacia dónde va el equipo antes de empezar.",
     "base": "Hábitos 1 y 2: ser proactivo y comenzar con un fin en mente."},
    {"id": "organizador", "nombre": "Líder Organizador", "habitos": [2], "emblema": ("calendario", (124, 86, 214)),
     "desc": "Ordenas las prioridades y proteges el tiempo para lo importante.",
     "base": "Hábito 3: poner primero lo primero."},
    {"id": "conciliador", "nombre": "Líder Conciliador", "habitos": [3, 4], "emblema": ("puente", (22, 160, 190)),
     "desc": "Escuchas, comprendes y logras acuerdos en los que todos ganan.",
     "base": "Hábitos 4 y 5: pensar ganar/ganar y buscar primero entender."},
    {"id": "integrador", "nombre": "Líder Integrador", "habitos": [5, 6], "emblema": ("rompecabezas", (34, 160, 100)),
     "desc": "Unes las fortalezas del equipo y cuidas su energía.",
     "base": "Hábitos 6 y 7: sinergizar y afilar la sierra."},
]

ROLES_GRUPO = {
    "lider": {"nombre": "Líder", "emblema": ("bandera", (212, 160, 30)), "rango": 3,
              "desc": "Guía al grupo y toma las decisiones finales."},
    "sublider": {"nombre": "Sublíder", "emblema": ("escudo_check", (228, 120, 44)), "rango": 2,
                 "desc": "Reemplaza al líder cuando falta."},
    "coordinador": {"nombre": "Coordinador", "emblema": ("portapapeles", (124, 86, 214)), "rango": 1,
                    "desc": "Organiza las tareas y el cronograma."},
    "comunicador": {"nombre": "Comunicador", "emblema": ("megafono", (22, 160, 190)), "rango": 1,
                    "desc": "Escucha al grupo y comunica los acuerdos."},
}
MIN_JUGADORES_GRUPO = 3

# ============================================================
# LAS 7 MISIONES: 3 situaciones por hábito
# Cada opción: (texto, calidad, retroalimentación)
# escena: [(personaje, expresión), ...]; hablante = índice de quien habla
# ============================================================

def S(narracion, escena, hablante, dialogo, pista, opciones, lugar="sala"):
    return {"narracion": narracion, "escena": escena, "hablante": hablante,
            "dialogo": dialogo, "pista": pista, "lugar": lugar, "fija": False, "marca": None,
            "opciones": [{"texto": t, "calidad": c, "feedback": f} for t, c, f in opciones]}


MISIONES = [
    {
        "habito": "Hábito 1: Ser proactivo", "corto": "Tomar la iniciativa en lugar de esperar.",
        "dias": (1, 2),
        "intro": "El profesor Ramfis entrega el proyecto final. Como líder, tu primera tarea es poner al equipo en marcha.",
        "situaciones": [
            S("Primer día. El profesor Ramfis acaba de entregar el proyecto final.",
              [("carlos", "neutral"), ("ramfis", "neutral"), ("sofia", "neutral")], 1,
              "Tienen 30 días para entregar el proyecto final. El tiempo empieza a correr desde hoy.",
              "Una persona proactiva actúa sin esperar a que otros decidan.",
              [("Convoco hoy mismo una reunión para organizar el trabajo.", "optima",
                "Tomar la iniciativa desde el primer día marca el ritmo de todo el equipo."),
               ("Espero a ver si alguien más propone algo.", "regular",
                "Esperar es una actitud reactiva: el tiempo corre igual aunque nadie actúe."),
               ("Lo dejo para la próxima semana; hay mucho tiempo.", "mala",
                "Postergar desde el día 1 es el error más común de los equipos.")]),
            S("Carlos no puede avanzar con su parte.",
              [("carlos", "preocupado")], 0,
              "No pude instalar el programa que necesitamos... no sé qué hacer.",
              "Concéntrate en lo que sí puedes controlar.",
              [("Buscamos juntos una solución y le comparto un tutorial.", "optima",
                "Actuaste dentro de tu círculo de influencia: resolver en vez de lamentar."),
               ("Le digo que le pregunte al profesor.", "regular",
                "No está mal pedir ayuda, pero como líder podías actuar primero."),
               ("Me quejo de que el laboratorio siempre falla.", "mala",
                "Culpar a las circunstancias es lenguaje reactivo y no resuelve nada.")]),
            S("Llueve fuerte y la reunión presencial se cancela.",
              [("sofia", "preocupado"), ("ana", "neutral")], 0,
              "Se canceló la reunión presencial por la lluvia. ¿Qué hacemos?",
              "Un imprevisto no tiene por qué detener al equipo.",
              [("Propongo hacer la reunión en línea a la misma hora.", "optima",
                "Elegiste tu respuesta ante el imprevisto en lugar de dejar que él decida por ti."),
               ("Movemos la reunión para cuando se pueda.", "regular",
                "Se pierde tiempo esperando una situación ideal."),
               ("Cancelamos; sin reunión no se puede avanzar.", "mala",
                "El clima no decide el avance del equipo: las personas sí.")]),
        ],
        "leccion": "Ser proactivo es hacerte responsable de tus acciones y actuar dentro de tu círculo de influencia, en lugar de esperar a que las circunstancias decidan por ti.",
        "dato": "Covey distingue el círculo de influencia (lo que puedes cambiar) del círculo de preocupación (lo que no depende de ti). Las personas proactivas invierten su energía en el primero.",
    },
    {
        "habito": "Hábito 2: Comenzar con un fin en mente", "corto": "Tener claro el objetivo antes de avanzar.",
        "dias": (3, 5),
        "intro": "El equipo ya trabaja, pero falta definir hacia dónde va y quién te reemplaza si faltas.",
        "situaciones": [
            S("Sofía lleva días diseñando sin un objetivo claro.",
              [("carlos", "neutral"), ("sofia", "preocupado")], 1,
              "Ya hice tres pantallas del diseño... pero, ¿qué es exactamente lo que vamos a entregar?",
              "Antes de avanzar, todos deben saber a dónde van.",
              [("Escribimos juntos en una frase el objetivo y lo que entregaremos.", "optima",
                "Con un objetivo compartido, cada esfuerzo apunta a la misma meta."),
               ("Le explico rápido lo que yo entiendo del proyecto.", "regular",
                "Ayuda, pero el objetivo debe construirse y acordarse con todo el equipo."),
               ("Que siga diseñando; ya veremos al final.", "mala",
                "Sin un fin en mente se trabaja mucho y se avanza poco.")]),
            S("Diego quiere saber cómo se evaluará el trabajo.",
              [("diego", "neutral")], 0,
              "¿Cómo sabremos si el proyecto quedó bien?",
              "Imagina primero cómo se ve el resultado final.",
              [("Revisamos la rúbrica del profesor y definimos cómo será el resultado.", "optima",
                "Visualizar el resultado antes de empezar es la esencia de este hábito."),
               ("Si lo entregamos a tiempo, está bien.", "regular",
                "Entregar a tiempo importa, pero no garantiza un buen resultado."),
               ("No importa; lo importante es entregar algo.", "mala",
                "Sin criterios claros, el equipo no sabe qué es un trabajo bien hecho.")]),
            S("Ana piensa en qué pasaría si el líder falta.",
              [("ana", "preocupado")], 0,
              "Si un día no puedes venir, ¿quién toma las decisiones?",
              "Un buen plan define quién hace qué desde el inicio.",
              [("Definimos desde hoy los roles y quién me reemplaza si falto.", "optima",
                "Tener roles claros desde el inicio evita confusiones más adelante."),
               ("Lo vemos cuando pase.", "regular",
                "Improvisar cuando ocurra el problema suele costar tiempo y conflictos."),
               ("Nadie; esperen a que yo vuelva.", "mala",
                "Un equipo que depende de una sola persona se detiene cuando esta falta.")]),
        ],
        "leccion": "Comenzar con un fin en mente significa visualizar el resultado esperado antes de empezar, para que cada esfuerzo del equipo apunte a la misma meta.",
        "dato": "Según Covey, todas las cosas se crean dos veces: primero en la mente (el plan) y después en la realidad (el trabajo).",
    },
    {
        "habito": "Hábito 3: Poner primero lo primero", "corto": "Priorizar lo importante sobre lo urgente.",
        "dias": (6, 10),
        "intro": "Hay muchas tareas y poco tiempo. Te toca decidir qué va primero.",
        "situaciones": [
            S("La lista de pendientes no deja de crecer.",
              [("diego", "preocupado"), ("ana", "neutral")], 0,
              "Tenemos veinte tareas en la lista y todo parece urgente.",
              "Lo importante va antes que lo fácil o lo urgente.",
              [("Ordenamos las tareas por importancia y empezamos por las clave.", "optima",
                "Priorizar por importancia es la base de una buena gestión del tiempo."),
               ("Hacemos primero las más fáciles para avanzar rápido.", "regular",
                "Se siente productivo, pero lo importante sigue pendiente."),
               ("Que cada uno haga lo que le guste.", "mala",
                "Sin prioridades, el equipo puede terminar con las tareas clave sin hacer.")]),
            S("Carlos tiene un plan para el fin de semana de la entrega parcial.",
              [("carlos", "feliz")], 0,
              "Me invitaron a un torneo de videojuegos justo el fin de semana de la entrega parcial.",
              "Planificar permite cumplir y también disfrutar.",
              [("Le propongo planificar: primero la entrega y luego el torneo.", "optima",
                "Poner primero lo primero no es renunciar a todo, es ordenar."),
               ("Le digo que vaya y que trabaje de noche.", "regular",
                "Podría funcionar, pero arriesga la calidad y su descanso."),
               ("Le digo que no se preocupe por la entrega.", "mala",
                "Descuidar lo importante por lo agradable afecta a todo el equipo.")]),
            S("El chat del grupo interrumpe el trabajo todo el día.",
              [("ana", "molesto")], 0,
              "El chat del grupo nos interrumpe con memes todo el día y no avanzamos.",
              "Protege el tiempo de trabajo importante.",
              [("Acordamos horarios de trabajo y un canal solo para el proyecto.", "optima",
                "Organizar los espacios protege el tiempo para lo importante."),
               ("Silencio el chat sin avisarle a nadie.", "regular",
                "Te ayuda a ti, pero el resto del equipo sigue con el mismo problema."),
               ("Sigo respondiendo todo al momento.", "mala",
                "Lo urgente pero poco importante consume el tiempo del proyecto.")]),
        ],
        "leccion": "Poner primero lo primero es organizar el tiempo según la importancia y no solo la urgencia: lo importante y no urgente es donde se construyen los buenos resultados.",
        "dato": "La matriz del tiempo de Covey tiene cuatro cuadrantes. El cuadrante II (importante y no urgente: planificar, prevenir, aprender) es el de las personas efectivas.",
    },
    {
        "habito": "Hábito 4: Pensar ganar/ganar", "corto": "Buscar acuerdos donde todos se beneficien.",
        "dias": (11, 14),
        "intro": "Aparecen los primeros conflictos. Es momento de buscar acuerdos en los que nadie pierda.",
        "situaciones": [
            S("Carlos y Ana quieren liderar la misma parte del proyecto.",
              [("carlos", "molesto"), ("ana", "molesto")], 0,
              "¡Yo debería encargarme del módulo principal! Mi idea es mejor que la de Ana.",
              "Busca una salida en la que nadie tenga que perder.",
              [("Busco una solución donde ambos aporten lo mejor de cada uno.", "optima",
                "Un acuerdo ganar/ganar convierte un conflicto en colaboración."),
               ("Echamos una moneda para decidir.", "regular",
                "Es rápido, pero alguien queda perdiendo y el conflicto puede volver."),
               ("Elijo a Carlos y que Ana lo acepte.", "mala",
                "Cuando uno gana y el otro pierde, a la larga pierde todo el equipo.")]),
            S("Diego siente que trabaja más que los demás.",
              [("diego", "molesto")], 0,
              "Hice el doble de trabajo que otros y nadie lo nota.",
              "Lo justo para todos fortalece al equipo.",
              [("Reconozco su esfuerzo y equilibramos la carga de trabajo.", "optima",
                "Reconocer y repartir con justicia hace que todos ganen."),
               ("Le digo que así son los trabajos en grupo.", "regular",
                "Normalizar la injusticia desmotiva a quien más aporta."),
               ("Le digo que entonces trabaje menos.", "mala",
                "Bajar el esfuerzo de todos no resuelve el problema: lo empeora.")]),
            S("Sofía arma la diapositiva de créditos.",
              [("sofia", "neutral")], 0,
              "¿Ponemos en la presentación solo los nombres de quienes trabajaron más?",
              "El reconocimiento compartido suma, no resta.",
              [("Aparecen todos y cada uno presenta la parte que hizo.", "optima",
                "Dar visibilidad a todos refuerza el compromiso del equipo."),
               ("Solo aparecen los que más hablaron en las reuniones.", "regular",
                "Hablar más no siempre significa aportar más."),
               ("Que aparezca solo el líder.", "mala",
                "Quedarse con el mérito de todos rompe la confianza.")]),
        ],
        "leccion": "Pensar ganar/ganar es buscar acuerdos donde todas las partes se beneficien; en un equipo, si uno pierde, a la larga pierden todos.",
        "dato": "Covey explica que el ganar/ganar nace de una mentalidad de abundancia: creer que hay suficiente éxito y reconocimiento para todos.",
    },
    {
        "habito": "Hábito 5: Buscar primero entender", "corto": "Escuchar con empatía antes de responder.",
        "dias": (15, 19),
        "intro": "Algunos compañeros no se sienten escuchados. Antes de hablar, toca entender.",
        "situaciones": [
            S("Diego está molesto en la reunión.",
              [("diego", "molesto")], 0,
              "Siento que nadie escucha mis ideas en este equipo. ¿Para qué sigo proponiendo cosas?",
              "Antes de hablar, escucha.",
              [("Lo escucho con atención y le repito lo que entendí antes de opinar.", "optima",
                "La escucha empática hace que el otro se sienta comprendido."),
               ("Le digo que luego lo hablamos.", "regular",
                "Postergar la conversación hace que se sienta aún menos escuchado."),
               ("Le digo que deje de quejarse.", "mala",
                "Responder sin escuchar rompe la comunicación del equipo.")]),
            S("Ana no está de acuerdo con tu plan.",
              [("ana", "preocupado")], 0,
              "Tu plan no me convence...",
              "Pregunta antes de defenderte.",
              [("Le pregunto qué parte no le convence y por qué.", "optima",
                "Entender su punto de vista puede mejorar el plan de todos."),
               ("Le explico otra vez mi plan, más despacio.", "regular",
                "Repetir tu idea no es lo mismo que entender la suya."),
               ("Le recuerdo que el líder soy yo.", "mala",
                "Imponer la autoridad cierra la puerta a mejores ideas.")]),
            S("Sofía llega con cara triste.",
              [("sofia", "preocupado")], 0,
              "Tuve una semana difícil y no pude avanzar con mi parte.",
              "Entender a la persona va antes que la tarea.",
              [("Le pregunto cómo está y cómo podemos ayudarla.", "optima",
                "Comprender a la persona genera confianza y compromiso."),
               ("Le doy otra fecha sin preguntar nada más.", "regular",
                "Resuelve la tarea, pero no a la persona."),
               ("Le recuerdo que todos estamos ocupados.", "mala",
                "Sin empatía, el equipo se debilita.")]),
        ],
        "leccion": "Busca primero entender, luego ser entendido: escuchar con empatía genera confianza y evita malentendidos.",
        "dato": "Covey describe cinco niveles de escucha: ignorar, fingir, escuchar selectivamente, escuchar con atención y escuchar con empatía. Solo el último busca comprender de verdad.",
    },
    {
        "habito": "Hábito 6: Sinergizar", "corto": "Combinar las fortalezas de todos.",
        "dias": (20, 24),
        "intro": "Llega la etapa de integrar el trabajo. Cada uno aporta algo distinto: júntalo.",
        "situaciones": [
            S("Hay que integrar las partes del proyecto.",
              [("carlos", "neutral"), ("sofia", "neutral"), ("diego", "neutral")], 1,
              "Cada uno sabe hacer algo distinto. ¿Cómo nos organizamos para integrar todo?",
              "El todo puede ser mayor que la suma de las partes.",
              [("Cada uno toma la parte donde es más fuerte y unimos el trabajo.", "optima",
                "Aprovechar las diferencias es la base de la sinergia."),
               ("Todos hacemos un poco de todo.", "regular",
                "Se desaprovechan los talentos de cada integrante."),
               ("Lo hago yo solo para que salga bien.", "mala",
                "El líder que hace todo agota y desaprovecha a su equipo.")]),
            S("Carlos y Sofía tienen ideas de diseño opuestas.",
              [("carlos", "molesto"), ("sofia", "molesto")], 0,
              "Sofía y yo pensamos diseños totalmente distintos.",
              "Combinar ideas puede crear una mejor.",
              [("Combinamos lo mejor de ambas ideas en una tercera opción.", "optima",
                "La sinergia crea soluciones que nadie habría encontrado por separado."),
               ("Votamos y gana la mayoría.", "regular",
                "Es democrático, pero se pierde lo valioso de la otra idea."),
               ("Escojo la mía porque soy el líder.", "mala",
                "Imponer tu idea desperdicia la creatividad del equipo.")]),
            S("Diego encuentra un error grave a dos días del ensayo.",
              [("diego", "sorprendido"), ("carlos", "preocupado")], 0,
              "¡Encontré un error grave en el programa y faltan dos días para el ensayo!",
              "Los problemas grandes se resuelven mejor juntos.",
              [("Nos reunimos todos para resolverlo juntos.", "optima",
                "Varias perspectivas juntas resuelven más rápido y mejor."),
               ("Que lo arregle Carlos, que es el programador.", "regular",
                "Tiene sentido, pero cargarlo solo a él aumenta el riesgo."),
               ("Lo ignoramos; quizá nadie lo note.", "mala",
                "Ocultar un problema solo lo hace más grande.")]),
        ],
        "leccion": "Sinergizar es combinar las diferencias del equipo para lograr resultados que nadie conseguiría por separado.",
        "dato": "Para Covey, la sinergia es el fruto de los hábitos 4 y 5: cuando se busca ganar/ganar y se escucha con empatía, aparecen terceras alternativas mejores que las ideas originales.",
    },
    {
        "habito": "Hábito 7: Afilar la sierra", "corto": "Renovarse para rendir a largo plazo.",
        "dias": (25, 29),
        "intro": "Recta final. El equipo está cansado: cuidar la energía también es parte del trabajo.",
        "situaciones": [
            S("El equipo lleva días trabajando sin descanso.",
              [("carlos", "cansado"), ("sofia", "cansado"), ("diego", "cansado")], 0,
              "Llevamos cinco días sin parar... ya no rindo igual y estoy cometiendo errores.",
              "Un equipo agotado rinde menos.",
              [("Organizo una pausa y luego revisamos el progreso.", "optima",
                "Descansar a tiempo recupera la energía y la calidad del trabajo."),
               ("Que cada uno descanse si quiere.", "regular",
                "Sin un acuerdo de equipo, unos descansan y otros se agotan."),
               ("Seguimos sin parar hasta terminar.", "mala",
                "El agotamiento multiplica los errores.")]),
            S("La primera versión del proyecto está lista.",
              [("ana", "feliz")], 0,
              "¡Terminamos la primera versión! ¿Qué sigue?",
              "Mejorar también es renovarse.",
              [("Revisamos qué aprendimos y qué podemos mejorar.", "optima",
                "Aprender de lo hecho es afilar la sierra del equipo."),
               ("La entregamos así; ya fue suficiente.", "regular",
                "Se pierde la oportunidad de mejorar antes de la entrega."),
               ("No revisamos nada para no perder tiempo.", "mala",
                "Sin revisión, los errores llegan a la entrega final.")]),
            S("Es la víspera del ensayo final.",
              [("ramfis", "neutral")], 0,
              "Mañana es el ensayo final. ¿Cómo va a llegar el equipo?",
              "Llegar descansado es parte de la preparación.",
              [("Dormimos bien hoy y ensayamos una vez mañana temprano.", "optima",
                "El descanso y la práctica justa preparan mejor que una noche en vela."),
               ("Ensayamos toda la noche.", "regular",
                "Practicar es bueno, pero el cansancio afectará la presentación."),
               ("No ensayamos; ya sabemos todo.", "mala",
                "Confiarse sin practicar suele salir caro.")]),
        ],
        "leccion": "Afilar la sierra es renovarse en lo físico, lo mental, lo social/emocional y lo espiritual para mantener el rendimiento a largo plazo.",
        "dato": "Covey compara a quien no descansa con un leñador que no se detiene a afilar su sierra: trabaja más, pero corta menos.",
    },
]

# ============================================================
# INSIGNIAS (cada una con su medalla propia)
# ============================================================

INSIGNIAS = [
    ("Líder Proactivo", "Dominaste el hábito 1"),
    ("Visión Compartida", "Dominaste el hábito 2"),
    ("Maestro de Prioridades", "Dominaste el hábito 3"),
    ("Mediador", "Dominaste el hábito 4"),
    ("Escucha Activa", "Dominaste el hábito 5"),
    ("Equipo Sinérgico", "Dominaste el hábito 6"),
    ("Equipo Equilibrado", "Dominaste el hábito 7"),
    ("Racha Imparable", "5 decisiones efectivas seguidas"),
    ("Equipo Unido", "Confianza promedio del equipo de 80 o más"),
    ("Maestro de los 7 Hábitos", "Las 21 decisiones efectivas"),
    ("Victoria Privada", "Dominaste los hábitos 1, 2 y 3"),
    ("Victoria Pública", "Dominaste también los hábitos 4, 5 y 6"),
]
INSIGNIA_HABITO = [n for n, _ in INSIGNIAS[:7]]

# (dibujo del centro, color, forma)
ESTILO_INSIGNIA = {
    "Líder Proactivo": ("cohete", (236, 112, 40), "circulo"),
    "Visión Compartida": ("objetivo", (52, 120, 246), "circulo"),
    "Maestro de Prioridades": ("reloj", (124, 86, 214), "circulo"),
    "Mediador": ("balanza", (34, 160, 100), "circulo"),
    "Escucha Activa": ("oreja", (22, 160, 190), "circulo"),
    "Equipo Sinérgico": ("engranajes", (70, 90, 200), "circulo"),
    "Equipo Equilibrado": ("bateria", (120, 170, 40), "circulo"),
    "Racha Imparable": ("fuego", (222, 66, 66), "escudo"),
    "Equipo Unido": ("usuarios", (228, 146, 44), "hexagono"),
    "Maestro de los 7 Hábitos": ("liderazgo", (212, 160, 30), "estrella"),
    "Victoria Privada": ("llave", (40, 110, 200), "escudo"),
    "Victoria Pública": ("anillos", (150, 70, 190), "hexagono"),
}

# Calificación final del equipo según los hábitos dominados
CALIFICACIONES = [
    # (mínimo de hábitos dominados, confianza mínima, título, color, ¿misión cumplida?)
    (7, 75, "Equipo de Alto Rendimiento", (212, 160, 30), True),
    (5, 0, "Equipo Efectivo", (34, 160, 100), True),
    (3, 0, "Equipo en Formación", (52, 120, 246), False),
    (0, 0, "Equipo en Riesgo", (220, 66, 66), False),
]
HABITOS_PARA_CUMPLIR = 5

CONSEJO_HABITO = [
    "Toma la iniciativa: actúa sobre lo que sí puedes controlar.",
    "Antes de empezar, define con el equipo el objetivo y cómo se verá el resultado.",
    "Ordena las tareas por importancia y protege el tiempo para lo clave.",
    "Busca acuerdos en los que todos ganen y reconoce el aporte de cada uno.",
    "Escucha para comprender antes de responder.",
    "Combina las fortalezas de cada persona en lugar de hacerlo todo tú.",
    "Cuida la energía del equipo: descansar y revisar también es avanzar.",
]


# ============================================================
# VERSIÓN 6.0: BANCO DE SITUACIONES
# Cada hábito tiene 5 situaciones. En cada partida el juego usa
# las "fijas" y completa hasta 3 con otras elegidas al azar.
# "marca": si el jugador elige la decisión efectiva, el equipo
# gana una ventaja que aparece más adelante (consecuencia diferida).
# ============================================================

NUEVAS_SITUACIONES = [
    [   # Hábito 1
        S("Diego pregunta dónde guardarán los archivos.",
          [("diego", "neutral"), ("ana", "neutral")], 0,
          "¿Dónde vamos a guardar los archivos del proyecto? Cada uno los tiene en su computadora.",
          "Prevenir un problema es mejor que lamentarlo después.",
          [("Propongo crear hoy una carpeta compartida en la nube, con respaldo.", "optima",
            "Anticiparte a un problema antes de que ocurra es proactividad pura."),
           ("Que cada uno guarde lo suyo como prefiera.", "regular",
            "Funciona mientras nada falle; la proactividad se adelanta a los imprevistos."),
           ("No hace falta pensar en eso ahora.", "mala",
            "Ignorar un riesgo no lo hace desaparecer: solo lo pospone.")], "biblioteca"),
        S("Ana nota que nadie ha leído las instrucciones del proyecto.",
          [("ana", "preocupado")], 0,
          "Ya pasó un día y creo que nadie ha leído las instrucciones completas.",
          "Da el primer paso aunque nadie te lo pida.",
          [("Las leo hoy y comparto un resumen con el equipo.", "optima",
            "No esperaste a que alguien más lo hiciera: tomaste la iniciativa."),
           ("Le pido a Ana que las lea ella, ya que lo notó.", "regular",
            "Delegar puede ayudar, pero aquí la iniciativa te tocaba a ti como líder."),
           ("Si nadie las lee, no es mi culpa.", "mala",
            "Es lenguaje reactivo: echar la responsabilidad a otros.")], "aula"),
    ],
    [   # Hábito 2
        S("Carlos ya quiere empezar a programar.",
          [("carlos", "feliz")], 0,
          "¡Empecemos ya a programar! Luego vemos qué hacemos con eso.",
          "Primero el plan, después el trabajo.",
          [("Primero dibujamos juntos cómo debe quedar el proyecto final.", "optima",
            "Todo se crea dos veces: primero en la mente y luego en la realidad."),
           ("Que empiece; el resto lo definimos sobre la marcha.", "regular",
            "Avanzar sin un destino claro suele obligar a rehacer trabajo."),
           ("Que cada uno empiece por donde quiera.", "mala",
            "Sin un fin común, cada esfuerzo apunta a un lugar distinto.")], "laboratorio"),
        S("Sofía propone un cronograma con metas.",
          [("sofia", "neutral"), ("diego", "neutral")], 0,
          "¿Y si ponemos fechas a cada parte, de atrás hacia adelante desde la entrega?",
          "Planificar desde el final ayuda a llegar a tiempo.",
          [("Me parece bien: armamos el cronograma desde el día 30 hacia hoy.", "optima",
            "Planificar desde el resultado final es comenzar con un fin en mente."),
           ("Mejor ponemos solo la fecha de entrega y ya.", "regular",
            "Una sola fecha no muestra el camino para llegar a ella."),
           ("Los cronogramas nunca se cumplen, no perdamos tiempo.", "mala",
            "Sin metas intermedias, el atraso se descubre cuando ya es tarde.")], "videollamada"),
    ],
    [   # Hábito 3
        S("Diego tiene que elegir qué hacer esta tarde.",
          [("diego", "preocupado")], 0,
          "Puedo investigar para el informe, que se entrega en dos semanas, o retocar los colores del logo.",
          "Lo importante no siempre es lo más urgente ni lo más divertido.",
          [("Investiga para el informe: es importante aunque no sea urgente.", "optima",
            "Es el cuadrante II: importante y no urgente, donde nacen los buenos resultados."),
           ("Que haga un poco de cada cosa.", "regular",
            "Repartirse no está mal, pero lo importante avanza a medias."),
           ("Que retoque el logo; es rápido y se nota el avance.", "mala",
            "Lo fácil da sensación de avance, pero deja lo importante para después.")], "biblioteca"),
        S("Carlos te pide ayuda con un trabajo de otro curso.",
          [("carlos", "neutral")], 0,
          "Oye, ¿me ayudas hoy con el trabajo de otro curso? Es rapidito.",
          "Decir no a lo secundario es decir sí a lo importante.",
          [("Le explico que hoy termino mi parte del proyecto y le ofrezco ayuda mañana.", "optima",
            "Supiste decir que no con amabilidad para proteger lo importante."),
           ("Le ayudo un rato y luego sigo con lo mío.", "regular",
            "Ayudar es valioso, pero pone en riesgo tu tarea más importante del día."),
           ("Le ayudo toda la tarde y dejo mi parte para la noche.", "mala",
            "Lo urgente de otros desplazó lo importante tuyo.")], "cafeteria"),
    ],
    [   # Hábito 4
        S("Ana y Diego quieren reunirse en horarios distintos.",
          [("ana", "molesto"), ("diego", "molesto")], 0,
          "Yo solo puedo en la mañana y Diego solo en la noche. Alguien tiene que ceder.",
          "Busca una tercera opción en la que ambos ganen.",
          [("Buscamos juntos un horario que les sirva a ambos, aunque sea más corto.", "optima",
            "Una solución ganar/ganar no exige que alguien pierda."),
           ("Una semana en la mañana y otra en la noche.", "regular",
            "Es justo, pero cada semana alguien queda incómodo: es un acuerdo, no una solución."),
           ("Decido yo el horario y quien no pueda, que se adapte.", "mala",
            "Imponer crea ganadores y perdedores, y el que pierde se desmotiva.")], "videollamada"),
        S("Carlos propone algo sobre la coevaluación.",
          [("carlos", "neutral")], 0,
          "En la coevaluación, ¿nos ponemos todos la nota máxima y ya?",
          "Ganar/ganar también es honestidad.",
          [("Propongo evaluarnos con criterios claros y conversar las diferencias.", "optima",
            "Un acuerdo justo y honesto es ganar/ganar: nadie se aprovecha de nadie."),
           ("Pongamos todos la misma nota para evitar problemas.", "regular",
            "Evita el conflicto, pero no reconoce el esfuerzo real de cada uno."),
           ("Yo me pongo la máxima y a los demás según me parezca.", "mala",
            "Ganar a costa de los demás rompe la confianza del equipo.")], "cafeteria"),
    ],
    [   # Hábito 5
        S("Carlos llega tarde por tercera vez.",
          [("carlos", "preocupado")], 0,
          "Perdón, otra vez llegué tarde...",
          "Antes de juzgar, pregunta.",
          [("Le pregunto en privado qué está pasando y lo escucho.", "optima",
            "Buscar primero entender te muestra la causa real antes de juzgar."),
           ("Le recuerdo frente a todos que debe ser puntual.", "regular",
            "El recordatorio es válido, pero en público y sin escuchar duele más."),
           ("Le digo que si sigue así lo saco del equipo.", "mala",
            "Amenazar sin entender cierra la comunicación.")], "aula"),
        S("Diego explica una idea técnica que no entiendes.",
          [("diego", "neutral")], 0,
          "La idea es usar una base de datos para guardar el avance de cada jugador.",
          "Para entender, a veces hay que repetirlo con tus palabras.",
          [("Le repito con mis palabras lo que entendí y le pregunto si es así.", "optima",
            "Parafrasear demuestra escucha empática y evita malentendidos."),
           ("Asiento con la cabeza aunque no entendí bien.", "regular",
            "Fingir que escuchas es uno de los niveles de escucha que Covey critica."),
           ("Le digo que es muy complicado y pasamos a otro tema.", "mala",
            "Descartar sin entender desperdicia una buena idea.")], "laboratorio"),
    ],
    [   # Hábito 6
        S("Ana propone una lluvia de ideas para el nombre del proyecto.",
          [("ana", "feliz"), ("sofia", "neutral"), ("carlos", "neutral")], 0,
          "¿Y si cada uno propone ideas para el nombre y las combinamos?",
          "Muchas ideas juntas suelen dar una mejor.",
          [("Hacemos la lluvia de ideas y combinamos lo mejor de cada propuesta.", "optima",
            "La sinergia nace de valorar las diferencias y combinarlas."),
           ("Votamos entre los nombres que ya tenemos.", "regular",
            "Votar es rápido, pero no crea nada nuevo."),
           ("Mejor pongo yo el nombre para no perder tiempo.", "mala",
            "Decidir solo deja fuera la creatividad de los demás.")], "sala"),
        S("Sofía y Diego trabajan cada uno por su lado.",
          [("sofia", "neutral"), ("diego", "neutral")], 0,
          "Yo hago el diseño y Diego el informe. Cada uno en lo suyo, ¿no?",
          "Las partes encajan mejor si se construyen juntas.",
          [("Les propongo revisar juntos cómo se conecta el diseño con el informe.", "optima",
            "Cuando las partes se integran desde el inicio, el todo es mayor que la suma."),
           ("Está bien, al final juntamos todo.", "regular",
            "Juntar al final suele mostrar que las piezas no encajan."),
           ("Que cada uno haga lo suyo y yo lo uno la última noche.", "mala",
            "Integrar solo y a última hora es lo contrario de la sinergia.")], "biblioteca"),
    ],
    [   # Hábito 7
        S("Ana no ha dormido bien en toda la semana.",
          [("ana", "cansado")], 0,
          "Son las dos de la mañana y sigo trabajando... y mañana tengo examen.",
          "Cuidar la salud también es parte del proyecto.",
          [("Le digo que descanse; mañana reorganizamos su parte entre todos.", "optima",
            "Cuidar la energía de cada persona sostiene el rendimiento del equipo."),
           ("Le digo que termine rápido y luego duerma.", "regular",
            "Termina la tarea, pero el cansancio le pasará factura mañana."),
           ("Le pido que siga; la entrega es lo primero.", "mala",
            "Sacrificar la salud por la tarea rinde menos a largo plazo.")], "casa_noche"),
        S("El equipo termina una semana intensa.",
          [("carlos", "feliz"), ("sofia", "feliz"), ("diego", "feliz"), ("ana", "feliz")], 0,
          "¡Sobrevivimos a la semana más dura! ¿Hacemos algo juntos?",
          "Renovarse también es compartir.",
          [("Celebramos juntos un rato y reconocemos lo que cada uno logró.", "optima",
            "La renovación social y emocional fortalece al equipo para el cierre."),
           ("Cada uno descansa por su cuenta.", "regular",
            "Descansar está bien, pero se pierde la oportunidad de unir al equipo."),
           ("No hay tiempo: seguimos trabajando el fin de semana.", "mala",
            "Sin pausas para renovarse, el equipo llega agotado al final.")], "cafeteria"),
    ],
]

# Lugar de cada una de las 3 situaciones originales de cada hábito
_LUGARES = [
    ["aula", "laboratorio", "videollamada"],
    ["sala", "biblioteca", "cafeteria"],
    ["sala", "cafeteria", "laboratorio"],
    ["sala", "biblioteca", "laboratorio"],
    ["sala", "cafeteria", "biblioteca"],
    ["laboratorio", "sala", "laboratorio"],
    ["laboratorio", "sala", "aula"],
]
for _m, _nuevas in zip(MISIONES, NUEVAS_SITUACIONES):
    for _s, _l in zip(_m["situaciones"], _LUGARES[MISIONES.index(_m)]):
        _s["lugar"] = _l
    _m["situaciones"].extend(_nuevas)

# Situaciones que siempre aparecen (y las ventajas que dejan)
MISIONES[0]["situaciones"][0]["fija"] = True                 # el profesor entrega el proyecto
MISIONES[0]["situaciones"][3]["fija"] = True                 # dónde guardar los archivos
MISIONES[0]["situaciones"][3]["marca"] = "respaldo"
MISIONES[1]["situaciones"][2]["fija"] = True                 # quién decide si el líder falta
MISIONES[1]["situaciones"][2]["marca"] = "sublider"
MISIONES[2]["situaciones"][0]["fija"] = True                 # priorizar la lista de pendientes
MISIONES[2]["situaciones"][0]["marca"] = "plan"

MARCAS_TEXTO = {
    "respaldo": "El equipo guarda todo en la nube con respaldo.",
    "sublider": "Ana quedó como sublíder: decide si tú faltas.",
    "plan": "Las tareas están priorizadas en un cronograma.",
}

# ============================================================
# IMPREVISTOS (reemplazan a las cartas al azar)
# Ocurren al terminar ciertas misiones. Primero se ve la
# consecuencia de lo que el equipo decidió antes; luego el
# jugador elige cómo responder: el "espacio entre el estímulo y
# la respuesta" del hábito 1.
# ============================================================

EVENTOS = {
    2: {"titulo": "Imprevisto: se dañó una computadora", "dia": 10, "lugar": "laboratorio",
        "narracion": "Día 10. Sofía llega con malas noticias.",
        "escena": [("sofia", "preocupado"), ("carlos", "sorprendido")], "hablante": 0,
        "dialogo": "¡Mi computadora no enciende! Ahí tenía todo el diseño...",
        "marca": "respaldo",
        "con": "Como el día 1 acordaron guardar todo en la nube, solo se pierde el trabajo de hoy.",
        "sin": "Nunca acordaron dónde guardar los archivos: se perdió una semana de diseño.",
        "pista": "No elegiste lo que pasó, pero sí eliges cómo responder.",
        "opciones": [
            ("Reorganizamos las tareas y todos ayudamos a Sofía a recuperar su parte.", "optima",
             "Respondiste al problema con acción y apoyo: eso es ser proactivo."),
            ("Que Sofía rehaga su parte como pueda.", "regular",
             "No culpaste a nadie, pero dejaste sola a Sofía ante el problema."),
            ("Me quejo de la mala suerte y de que Sofía no tuvo cuidado.", "mala",
             "Culpar a la suerte o a otros es una respuesta reactiva.")]},
    4: {"titulo": "Imprevisto: te enfermas tres días", "dia": 19, "lugar": "casa_noche",
        "narracion": "Día 19. Amaneces con fiebre y el médico te pide reposo.",
        "escena": [("ana", "preocupado")], "hablante": 0,
        "dialogo": "¡Supe que estás enfermo! ¿Qué hacemos con la reunión de mañana?",
        "marca": "sublider",
        "con": "Ana, la sublíder que definieron el día 5, dirige la reunión y el equipo sigue avanzando.",
        "sin": "Nunca definieron quién decide si faltas: el equipo se detiene tres días.",
        "pista": "Cuidarte también es parte de liderar.",
        "opciones": [
            ("Le paso a Ana lo pendiente, confío en el equipo y descanso para recuperarme.", "optima",
             "Delegar y descansar a tiempo es liderar y afilar la sierra a la vez."),
            ("Sigo trabajando enfermo para no fallarle al equipo.", "regular",
             "Tu compromiso es valioso, pero sin salud rendirás menos y tardarás más en recuperarte."),
            ("Desaparezco sin avisar hasta que me recupere.", "mala",
             "Sin comunicación, el equipo no sabe qué hacer y se pierde la confianza.")]},
    5: {"titulo": "Imprevisto: el ensayo se adelanta", "dia": 24, "lugar": "aula",
        "narracion": "Día 24. El profesor Ramfis hace un anuncio en clase.",
        "escena": [("ramfis", "neutral"), ("carlos", "sorprendido"), ("sofia", "sorprendido")], "hablante": 0,
        "dialogo": "Por un cambio en el calendario, el ensayo general se adelanta dos días.",
        "marca": "plan",
        "con": "Como priorizaron desde el día 6, lo más importante ya está listo.",
        "sin": "Sin prioridades claras, lo más importante del proyecto todavía está a medias.",
        "pista": "Ante un cambio, enfócate en lo que sí puedes hacer.",
        "opciones": [
            ("Reúno al equipo, ajustamos el plan y nos enfocamos en lo esencial.", "optima",
             "Elegiste tu respuesta ante el cambio y actuaste dentro de tu círculo de influencia."),
            ("Le pido al profesor que, por favor, mantenga la fecha original.", "regular",
             "Pedirlo es válido, pero no depende de ti: mejor prepárate por si no cambia."),
            ("Me quejo con el equipo de que no es justo.", "mala",
             "Quejarse de lo que no controlas gasta la energía que necesitas para actuar.")]},
}

# Efecto de la consecuencia diferida en la confianza de todo el equipo
EFECTO_MARCA = {"con": {"puntos": 5, "confianza": 2}, "sin": {"puntos": 0, "confianza": -5}}

# ============================================================
# MINI-RETOS (al final de las misiones 1 y 3)
# Cada elemento: (texto, índice de la respuesta correcta)
# ============================================================

RETOS = {
    0: {"titulo": "Reto: el círculo de influencia",
        "instruccion": "Clasifica cada situación: ¿puedes influir en ella o no depende de ti?",
        "columnas": ["Puedo influir", "No depende de mí"],
        "items": [("Cómo organizo mi tiempo", 0), ("Si llueve el día de la reunión", 1),
                  ("Mi actitud ante los problemas", 0), ("La fecha que fija el profesor", 1),
                  ("Pedir ayuda cuando la necesito", 0), ("Que falle el internet de la universidad", 1)],
        "explicacion": "Las personas proactivas invierten su energía en lo que pueden influir y "
                       "aceptan con calma lo que no depende de ellas."},
    2: {"titulo": "Reto: los cuatro cuadrantes",
        "instruccion": "Ubica cada tarea en su cuadrante de la matriz del tiempo de Covey.",
        "columnas": ["I. Urgente e importante", "II. Importante, no urgente",
                     "III. Urgente, no importante", "IV. Ni urgente ni importante"],
        "items": [("Corregir un error grave una hora antes de la entrega", 0),
                  ("Planificar el cronograma del proyecto", 1),
                  ("Contestar mensajes del chat que no son del proyecto", 2),
                  ("Ver videos sin relación con el proyecto", 3)],
        "explicacion": "El cuadrante II (planificar, prevenir, aprender) es el de las personas "
                       "efectivas: si lo cuidas, el cuadrante I se vuelve más pequeño."},
}

# ============================================================
# CONTINUO DE MADUREZ DE COVEY (reemplaza a los niveles)
# ============================================================

MADUREZ = [
    ("Dependiente", "Esperas que otros resuelvan por ti."),
    ("Independiente", "Victoria privada: te haces cargo de ti mismo (hábitos 1 a 3)."),
    ("Interdependiente", "Victoria pública: logras más con los demás (hábitos 4 a 6)."),
]

GRUPOS_HABITOS = [("Victoria privada", [0, 1, 2]), ("Victoria pública", [3, 4, 5]), ("Renovación", [6])]

# ============================================================
# LUGARES (fondos de cada situación, dibujados en graficos.py)
# ============================================================

LUGARES = {"aula": "Aula", "biblioteca": "Biblioteca", "laboratorio": "Laboratorio",
           "cafeteria": "Cafetería", "videollamada": "Videollamada", "sala": "Sala de reuniones",
           "casa_noche": "En casa, de noche"}

# Roles: con 3 jugadores, el tercero combina coordinador y comunicador
ROLES_GRUPO["coord_com"] = {"nombre": "Coordinador y Comunicador", "emblema": ("portapapeles", (96, 120, 214)),
                            "rango": 1, "desc": "Organiza las tareas y comunica los acuerdos del grupo."}
