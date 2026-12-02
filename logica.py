# ============================================================
# M7: EL DESAFÍO DEL EQUIPO - REGLAS DEL JUEGO (versión 6.0)
# Puntos, cuenta bancaria emocional (confianza con cada
# compañero), estrellas por hábito, madurez, imprevistos,
# mini-retos, roles, insignias, calificación final y récords.
# No dibuja nada.
# Autor: Jesús Jacinto Fabián
# ============================================================

import json
import os
import random
from datetime import datetime

import contenido as C


def nuevo_jugador(nombre, color):
    return {
        "nombre": nombre, "color": color,
        "puntos": 0,
        "confianza": {p: C.CONFIANZA_INICIAL for p in C.EQUIPO},   # cuenta bancaria emocional
        "racha": 0, "mejor_racha": 0,
        "estrellas": [0] * len(C.MISIONES),     # decisiones efectivas por hábito (0 a 3)
        "efectivas": 0,
        "marcas": [],                            # ventajas que dejan algunas decisiones
        "insignias": [],
    }


# ------------------------------------------------------------
# Banco de situaciones
# ------------------------------------------------------------

def elegir_situaciones(rng=random):
    """Para cada hábito: las situaciones fijas y el resto al azar hasta
    completar 3, en el orden en que están escritas."""
    seleccion = []
    for m in C.MISIONES:
        sits = m["situaciones"]
        fijas = [i for i, s in enumerate(sits) if s["fija"]]
        libres = [i for i, s in enumerate(sits) if not s["fija"]]
        elegidas = fijas + rng.sample(libres, C.SITUACIONES_POR_MISION - len(fijas))
        seleccion.append(sorted(elegidas))
    return seleccion


# ------------------------------------------------------------
# Utilidades
# ------------------------------------------------------------

def dar_insignia(j, nombre):
    if nombre in j["insignias"]:
        return False
    j["insignias"].append(nombre)
    return True


def confianza_promedio(j):
    return round(sum(j["confianza"].values()) / len(j["confianza"]))


def _cambiar_confianza(j, personas, valor):
    """Aplica un depósito (+) o retiro (-) y devuelve [(persona, cambio real)]."""
    cambios = []
    for p in personas:
        antes = j["confianza"][p]
        j["confianza"][p] = max(0, min(100, antes + valor))
        if j["confianza"][p] != antes:
            cambios.append((p, j["confianza"][p] - antes))
    return cambios


def _presentes(escena):
    ids = [p for p, _ in escena if p in C.EQUIPO]
    return ids or list(C.EQUIPO)


def _puntos(j, valor):
    antes = j["puntos"]
    j["puntos"] = max(0, j["puntos"] + valor)
    return j["puntos"] - antes


def _castigo(valor, config):
    return int(round(valor * config["castigo"])) if valor < 0 else valor


# ------------------------------------------------------------
# Situaciones de cada hábito
# ------------------------------------------------------------

def resolver_situacion(j, idx_mision, sit, opcion, config):
    """opcion = None significa que se agotó el tiempo."""
    calidad = "tiempo" if opcion is None else opcion["calidad"]
    r = {"calidad": calidad, "bono": 0, "insignias": [], "marca": None,
         "feedback": (opcion or {}).get("feedback", "La indecisión también es una decisión: el equipo perdió tiempo.")}
    if calidad == "optima":
        j["racha"] += 1
        j["mejor_racha"] = max(j["mejor_racha"], j["racha"])
        j["estrellas"][idx_mision] += 1
        j["efectivas"] += 1
        if j["racha"] >= 2:
            r["bono"] = min(6, 2 * (j["racha"] - 1))
        if j["racha"] == 5 and dar_insignia(j, "Racha Imparable"):
            r["insignias"].append("Racha Imparable")
        if sit.get("marca") and sit["marca"] not in j["marcas"]:
            j["marcas"].append(sit["marca"])
            r["marca"] = sit["marca"]
    else:
        j["racha"] = 0
    r["puntos"] = _puntos(j, int(round(C.PUNTOS[calidad] * config["mult"])) + r["bono"])
    r["confianza"] = _cambiar_confianza(j, _presentes(sit["escena"]), _castigo(C.CONFIANZA[calidad], config))
    return r


def cerrar_mision(j, idx_mision):
    """Al terminar las 3 situaciones de un hábito."""
    estrellas = j["estrellas"][idx_mision]
    dominado = estrellas >= 2
    nuevas = []
    if dominado and dar_insignia(j, C.INSIGNIA_HABITO[idx_mision]):
        nuevas.append(C.INSIGNIA_HABITO[idx_mision])
    victoria = None
    if idx_mision == 2 and madurez(j) >= 1:
        victoria = "Victoria Privada"
    elif idx_mision == 5 and madurez(j) >= 2:
        victoria = "Victoria Pública"
    if victoria and dar_insignia(j, victoria):
        nuevas.append(victoria)
    return {"estrellas": estrellas, "dominado": dominado, "insignias": nuevas, "victoria": victoria}


# ------------------------------------------------------------
# Imprevistos y mini-retos
# ------------------------------------------------------------

def consecuencia_evento(j, evento):
    """Aplica la consecuencia diferida (con o sin la ventaja). Devuelve un dict."""
    tiene = evento["marca"] in j["marcas"]
    clave = "con" if tiene else "sin"
    efecto = C.EFECTO_MARCA[clave]
    return {"tiene": tiene, "texto": evento[clave],
            "puntos": _puntos(j, efecto["puntos"]),
            "confianza": _cambiar_confianza(j, C.EQUIPO, efecto["confianza"])}


def resolver_evento(j, evento, opcion, config):
    calidad = "tiempo" if opcion is None else opcion["calidad"]
    return {"calidad": calidad, "bono": 0, "insignias": [], "marca": None,
            "feedback": (opcion or {}).get("feedback", "No responder también es una respuesta: el equipo esperó."),
            "puntos": _puntos(j, int(round(C.PUNTOS_EVENTO[calidad] * config["mult"]))),
            "confianza": _cambiar_confianza(j, _presentes(evento["escena"]),
                                            _castigo(C.CONFIANZA[calidad], config))}


def resolver_reto(j, reto, respuestas, config):
    """respuestas: índice elegido por elemento. Devuelve (aciertos, puntos)."""
    aciertos = sum(1 for (_, ok), r in zip(reto["items"], respuestas) if r == ok)
    puntos = _puntos(j, int(round(aciertos * C.PUNTOS_RETO * config["mult"])))
    return aciertos, puntos


# ------------------------------------------------------------
# Resultados
# ------------------------------------------------------------

def dominados(j):
    return sum(1 for e in j["estrellas"] if e >= 2)


def madurez(j):
    """0 = dependiente, 1 = independiente (domina 1-3), 2 = interdependiente (domina 1-6)."""
    priv = all(j["estrellas"][h] >= 2 for h in (0, 1, 2))
    pub = all(j["estrellas"][h] >= 2 for h in (3, 4, 5))
    return 2 if priv and pub else (1 if priv else 0)


def finalizar(j):
    nuevas = []
    if confianza_promedio(j) >= 80 and dar_insignia(j, "Equipo Unido"):
        nuevas.append("Equipo Unido")
    if j["efectivas"] == len(C.MISIONES) * C.SITUACIONES_POR_MISION and dar_insignia(j, "Maestro de los 7 Hábitos"):
        nuevas.append("Maestro de los 7 Hábitos")
    return nuevas


def evaluar(j):
    """Devuelve (título, color, misión cumplida, hábitos dominados)."""
    d = dominados(j)
    conf = confianza_promedio(j)
    for minimo, conf_min, titulo, color, cumplida in C.CALIFICACIONES:
        if d >= minimo and conf >= conf_min:
            return titulo, color, cumplida, d
    return C.CALIFICACIONES[-1][2], C.CALIFICACIONES[-1][3], False, d


def habito_mas_debil(j):
    return min(range(len(C.MISIONES)), key=lambda i: (j["estrellas"][i], i))


def habito_mas_fuerte(j):
    return max(range(len(C.MISIONES)), key=lambda i: (j["estrellas"][i], -i))


def puntajes_estilos(j):
    """Promedio de estrellas (0 a 3) en los hábitos de cada estilo de líder."""
    return {e["id"]: sum(j["estrellas"][h] for h in e["habitos"]) / len(e["habitos"])
            for e in C.ESTILOS_LIDER}


def estilo_lider(j):
    p = puntajes_estilos(j)
    return max(C.ESTILOS_LIDER, key=lambda e: p[e["id"]])


def roles_grupo(jugadores):
    """Con 3 o 4 jugadores reparte los roles según los resultados.
    Devuelve una lista de (rol, jugador, razón)."""
    if len(jugadores) < C.MIN_JUGADORES_GRUPO:
        return []
    orden = sorted(jugadores, key=clave_podio, reverse=True)
    lider, sub, resto = orden[0], orden[1], orden[2:]
    out = [("lider", lider, f"Dominó más hábitos ({dominados(lider)}/7) y logró {lider['puntos']} puntos."),
           ("sublider", sub, f"Segundo mejor resultado ({dominados(sub)}/7 hábitos): puede reemplazar al líder.")]
    if len(resto) == 1:
        j = resto[0]
        out.append(("coord_com", j, f"Asume dos funciones porque el grupo es de 3. Hábito 3: "
                                    f"{j['estrellas'][2]}/3 · hábito 5: {j['estrellas'][4]}/3 estrellas."))
        return out
    a, b = resto
    # se elige el reparto que mejor aprovecha el hábito 3 (coordinar) y el 5 (comunicar)
    if a["estrellas"][2] + b["estrellas"][4] >= b["estrellas"][2] + a["estrellas"][4]:
        coord, com = a, b
    else:
        coord, com = b, a
    out.append(("coordinador", coord, f"Del resto del grupo, es el mejor en «Poner primero lo primero» "
                                      f"({coord['estrellas'][2]}/3 estrellas)."))
    out.append(("comunicador", com, f"Del resto del grupo, es el mejor en «Buscar primero entender» "
                                    f"({com['estrellas'][4]}/3 estrellas)."))
    return out


def clave_podio(j):
    return (dominados(j), j["puntos"], confianza_promedio(j), len(j["insignias"]))


def ordenar_podio(jugadores):
    orden = sorted(jugadores, key=clave_podio, reverse=True)
    empatados = [j for j in orden if clave_podio(j) == clave_podio(orden[0])]
    return orden, empatados


# ============================================================
# RÉCORDS (10 mejores) Y ÁLBUM DE MEDALLAS
# ============================================================

def cargar_json(ruta, defecto):
    try:
        with open(ruta, encoding="utf-8") as f:
            datos = json.load(f)
        return datos if isinstance(datos, type(defecto)) else defecto
    except (OSError, ValueError):
        return defecto


def guardar_json(ruta, datos):
    try:
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        return True
    except OSError:
        return False


def cargar_records(ruta):
    return cargar_json(ruta, [])


def borrar_records(ruta):
    try:
        if os.path.exists(ruta):
            os.remove(ruta)
        return True
    except OSError:
        return False


def guardar_record(ruta, j, config):
    titulo, _, _, d = evaluar(j)
    records = cargar_records(ruta)
    records.append({"nombre": j["nombre"], "puntos": j["puntos"], "habitos": d,
                    "confianza": confianza_promedio(j),
                    "dificultad": config["nombre"], "rango": titulo,
                    "fecha": datetime.now().strftime("%d/%m/%Y")})
    records.sort(key=lambda r: (r.get("habitos", 0), r.get("puntos", 0)), reverse=True)
    guardar_json(ruta, records[:10])


def registrar_medallas(ruta, nombres):
    """Agrega medallas al álbum permanente. Devuelve la lista completa."""
    album = cargar_json(ruta, [])
    for n in nombres:
        if n not in album:
            album.append(n)
    guardar_json(ruta, album)
    return album
