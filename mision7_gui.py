#!/usr/bin/env python3
# ============================================================
# M7: EL DESAFÍO DEL EQUIPO
# VERSIÓN 6.0 - CUENTA BANCARIA EMOCIONAL, IMPREVISTOS, MINI-RETOS,
# MADUREZ DE COVEY Y NUEVA INTERFAZ
#
# Juego serio para aprender Los 7 Hábitos de la Gente
# Altamente Efectiva (Stephen Covey).
#
# Universidad Tecnológica de Panamá
# Curso: Sistemas Colaborativos - Dr. Ramfis Miguelena
# Autor: Jesús Jacinto Fabián
#
# Ejecutar:  python3 mision7_gui.py
# ============================================================

import math
import os
import random

import pygame

import contenido as C
import graficos as G
import logica as L
from audio import Audio
from graficos import ANCHO, ALTO, Boton, Navegador

CARPETA = os.path.dirname(os.path.abspath(__file__))
RUTA_RECORDS = os.path.join(CARPETA, "records_mision7.json")
RUTA_MEDALLAS = os.path.join(CARPETA, "medallas_m7.json")
RUTA_OPCIONES = os.path.join(CARPETA, "opciones_m7.json")
CARPETA_VOZ = os.path.join(CARPETA, "voz")
COLORES_JUGADOR = [(52, 120, 246), (226, 80, 110), (34, 160, 100), (240, 160, 30)]
VERSION = "6.0"

REACCION = {"optima": "feliz", "regular": "neutral", "mala": "preocupado", "tiempo": "sorprendido"}
COLOR_CALIDAD = {"optima": G.EXITO, "regular": G.ADVERTENCIA, "mala": G.PELIGRO, "tiempo": G.PELIGRO}
ICONO_CALIDAD = {"optima": "check", "regular": "regular", "mala": "x", "tiempo": "reloj"}
MARCA_CALIDAD = {"regular": "regular", "mala": "incorrecta"}

# Posición fija de cada personaje en la escena (no saltan de lugar)
POS_X = {"ramfis": 190, "carlos": 390, "sofia": 590, "diego": 790, "ana": 990}
ESCENA = pygame.Rect(20, 74, 1240, 362)
PANEL_OPCIONES = pygame.Rect(20, 446, 1240, 200)
BURBUJA = pygame.Rect(140, 134, 870, 90)
ZONA_CONFIANZA = pygame.Rect(300, 402, 790, 30)
ZONA_HABITOS = pygame.Rect(486, 652, 568, 60)

VELOCIDADES = [("Lenta", 28), ("Normal", 48), ("Rápida", 95)]
OPCIONES_DEFECTO = {"velocidad": 1, "subtitulos": True, "tutorial": True,
                    "musica": 7, "efectos": 7, "voz": 10}

VOZ_TEXTOS = {
    "mision_1": "Misión uno: Ser proactivo. Tomar la iniciativa en lugar de esperar a que otros decidan por ti.",
    "mision_2": "Misión dos: Comenzar con un fin en mente. Tener claro el objetivo antes de avanzar.",
    "mision_3": "Misión tres: Poner primero lo primero. Priorizar lo importante sobre lo urgente o lo fácil.",
    "mision_4": "Misión cuatro: Pensar ganar/ganar. Buscar acuerdos donde todos se beneficien.",
    "mision_5": "Misión cinco: Buscar primero entender. Escuchar con empatía antes de responder.",
    "mision_6": "Misión seis: Sinergizar. Combinar las fortalezas de todos para lograr más.",
    "mision_7": "Misión siete: Afilar la sierra. Renovarse para rendir a largo plazo.",
}


class Ev:
    """Evento simplificado (posición ya convertida a la pantalla base)."""

    def __init__(self, tipo, pos=None, tecla=None, texto=""):
        self.tipo = tipo
        self.pos = pos
        self.tecla = tecla
        self.texto = texto


def es_tecla(ev, *teclas):
    return ev.tipo == "tecla" and ev.tecla in teclas


def es_avanzar(ev):
    return ev.tipo == "clic" or es_tecla(ev, pygame.K_RETURN, pygame.K_SPACE, pygame.K_KP_ENTER)


def limpiar_texto(s):
    """Quita emojis (por ejemplo de récords de versiones anteriores)."""
    return "".join(ch for ch in str(s) if ord(ch) < 0x2190 or 0x2190 <= ord(ch) <= 0x21FF).strip()


# ============================================================
# ELEMENTOS COMUNES DE PANTALLA
# ============================================================

def barra_superior(s, titulo, subtitulo=None, progreso=None, jugador=None):
    pygame.draw.rect(s, (12, 20, 38), (0, 0, ANCHO, 64))
    pygame.draw.line(s, (58, 78, 118), (0, 64), (ANCHO, 64))
    G.texto(s, titulo, (24, 9), 15, G.ACENTO, True)
    if subtitulo:
        G.texto(s, subtitulo, (24, 30), 21, G.BLANCO, True)
    if progreso is not None:
        x0 = 600
        for i in range(7):
            x = x0 + i * 42
            if i < 6:
                col = G.EXITO if i < progreso else (60, 76, 108)
                pygame.draw.line(s, col, (x + 12, 32), (x + 30, 32), 3)
            if i < progreso:
                pygame.draw.circle(s, G.EXITO, (x, 32), 12)
                G.icono(s, "check", (x, 32), 12, G.BLANCO)
            elif i == progreso:
                pygame.draw.circle(s, G.ACENTO, (x, 32), 14)
                G.texto(s, str(i + 1), (x, 32), 15, G.TEXTO, True, "center")
            else:
                pygame.draw.circle(s, (60, 76, 108), (x, 32), 12)
                G.texto(s, str(i + 1), (x, 32), 14, G.TEXTO_CLARO, True, "center")
    if jugador:
        nombre = G.render(jugador["nombre"], 17, G.BLANCO, True)
        x_fin = 1118
        pts = G.render(f"{jugador['puntos']} pts", 15, G.ACENTO, True)
        ancho = max(nombre.get_width(), pts.get_width()) + 56
        r = pygame.Rect(x_fin - ancho, 11, ancho, 44)
        pygame.draw.rect(s, (28, 42, 70), r, border_radius=22)
        pygame.draw.circle(s, jugador["color"], (r.x + 22, r.centery), 16)
        G.texto(s, jugador["nombre"][0].upper(), (r.x + 22, r.centery), 16, G.BLANCO, True, "center")
        s.blit(nombre, (r.x + 45, r.y + 3))
        s.blit(pts, (r.x + 45, r.y + 23))


def ayuda(s, txt, y=700):
    G.texto(s, txt, (ANCHO // 2, y), 16, G.TEXTO_CLARO, False, "midbottom")


def boton_voz(s, juego, centro, nombre, t):
    """Altavoz de una grabación: con ondas animadas si está sonando."""
    if not juego.audio.hay_voz(nombre):
        return None
    activo = juego.audio.hablando(nombre)
    r = pygame.Rect(0, 0, 40, 40)
    r.center = centro
    sobre = r.collidepoint(juego.mouse)
    color = G.PRIMARIO if (activo or sobre) else G.TEXTO_SUAVE
    pygame.draw.circle(s, G.aclarar(color, 0.85), r.center, 20)
    tipo = "altavoz_on" if activo and int(t * 3) % 2 == 0 else "altavoz"
    G.icono(s, tipo, r.center, 22, color)
    return r


def dia_actual(idx_mision, k):
    ini, fin = C.MISIONES[idx_mision]["dias"]
    return min(fin, ini + k * max(1, (fin - ini) // 2))


def estrellas_grandes(s, centro, n, total=3, tam=40, t=None, t0=0.0):
    cx, cy = centro
    for k in range(total):
        x = cx + (k - (total - 1) / 2) * tam * 2.3
        escala = 1.0
        if t is not None:
            dt = t - (t0 + 0.25 * k)
            escala = 0 if dt < 0 else min(1.0, 0.4 + dt * 3) if k < n else 1.0
        G.estrella(s, (x, cy), tam * 1.06, (205, 210, 222))
        if k < n and escala > 0:
            G.estrella(s, (x, cy), tam * escala, G.ACENTO)


def color_confianza(v):
    return G.EXITO if v >= 65 else (G.ADVERTENCIA if v >= 40 else G.PELIGRO)


def hud(s, j, valores=None):
    """Barra inferior: puntos, madurez, los 7 hábitos agrupados como Covey y la confianza."""
    v = valores or {"puntos": j["puntos"]}
    G.panel(s, (20, 652, 1240, 62), G.PANEL, 14, sombra=False)
    pygame.draw.circle(s, j["color"], (52, 683), 19)
    G.texto(s, j["nombre"][0].upper(), (52, 683), 18, G.BLANCO, True, "center")
    G.texto(s, "Puntos", (80, 659), 14, G.TEXTO_SUAVE, True)
    G.texto(s, f"{int(v['puntos'])}", (80, 677), 21, G.TEXTO, True)
    if j["racha"] >= 2:
        G.icono(s, "fuego", (176, 684), 22, G.ADVERTENCIA)
        G.texto(s, f"x{j['racha']}", (190, 674), 16, G.ADVERTENCIA, True)
    # madurez de Covey
    m = L.madurez(j)
    G.texto(s, "Madurez", (238, 659), 14, G.TEXTO_SUAVE, True)
    G.texto(s, C.MADUREZ[m][0], (238, 677), 18, G.MORADO, True)
    for k in range(3):
        pygame.draw.circle(s, G.MORADO if k <= m else (214, 218, 230), (420 + k * 18, 687), 6)
    # hábitos agrupados
    x = 486
    for nombre, habitos in C.GRUPOS_HABITOS:
        G.texto(s, nombre, (x, 657), 13, G.TEXTO_SUAVE, True)
        for h in habitos:
            e = j["estrellas"][h]
            colr = {0: (215, 220, 230), 1: (250, 214, 140), 2: G.EXITO, 3: G.ACENTO}[min(3, e)]
            pygame.draw.circle(s, colr, (x + 12, 692), 12)
            G.texto(s, str(h + 1), (x + 12, 692), 13, G.BLANCO if e >= 2 else G.TEXTO, True, "center")
            for q in range(3):
                G.estrella(s, (x + 32 + q * 9, 692), 4.5, G.ACENTO if q < e else (205, 210, 222))
            x += 66
        x += 14
    # confianza promedio del equipo
    c = L.confianza_promedio(j)
    G.icono(s, "corazon", (1080, 684), 20, color_confianza(c))
    G.texto(s, "Confianza del equipo", (1096, 659), 13, G.TEXTO_SUAVE, True)
    G.texto(s, str(c), (1246, 676), 16, G.TEXTO, True, "topright")
    G.barra(s, (1096, 680, 118, 10), c, color_confianza(c))


def etiqueta_confianza(s, pid, valor, x, y, presente, cambio=None, t_cambio=0.0):
    """Etiqueta bajo cada compañero: nombre y su cuenta de confianza."""
    r = pygame.Rect(0, 0, 168, 28)
    r.midtop = (x, y)
    pygame.draw.rect(s, (255, 255, 255) if presente else (236, 240, 247), r, border_radius=14)
    pygame.draw.rect(s, G.oscurecer(C.PERSONAJES[pid]["ropa"], 0.05) if presente else G.LINEA, r, 2, border_radius=14)
    G.icono(s, "corazon", (r.x + 16, r.centery), 14, color_confianza(valor))
    G.texto(s, C.PERSONAJES[pid]["nombre"], (r.x + 30, r.centery), 14, G.TEXTO if presente else G.TEXTO_SUAVE,
            True, "midleft")
    G.barra(s, (r.x + 96, r.centery - 4, 40, 8), valor, color_confianza(valor))
    G.texto(s, str(int(valor)), (r.right - 8, r.centery), 13, G.TEXTO, True, "midright")
    if cambio and 0 <= t_cambio < 2.4:
        sube = min(1.0, t_cambio / 0.4)
        col = G.EXITO if cambio > 0 else G.PELIGRO
        G.pastilla(s, f"{cambio:+d}", (x, y - 30 - int(16 * sube)), col, 16, ancla="midtop")


def dibujar_lugar_situacion(s, sit, t, j, exprs=None, chars=None, hablando=False, cambios=None, t_cambio=0.0,
                            dia=None):
    """Escenario completo: fondo del lugar, equipo, globo de diálogo y confianza."""
    G.lugar(s, ESCENA, sit.get("lugar", "sala"))
    presentes = [p for p, _ in sit["escena"]]
    expr_de = {p: e for p, e in sit["escena"]}
    if exprs:
        expr_de.update(exprs)
    hablante = presentes[sit["hablante"]]
    cambios = dict(cambios or [])
    # compañeros que no participan: más atrás y más pequeños
    orden = [p for p in C.EQUIPO if p not in presentes] + [p for p in ["ramfis"] + C.EQUIPO if p in presentes]
    for pid in orden:
        delante = pid in presentes
        esc, base = (0.80, 400) if delante else (0.62, 366)
        G.personaje(s, POS_X[pid], base, esc, C.PERSONAJES[pid], expr_de.get(pid, "neutral"), t,
                    hablando=(hablando and pid == hablante))
    for pid in C.EQUIPO:
        etiqueta_confianza(s, pid, j["confianza"][pid], POS_X[pid], 404, pid in presentes,
                           cambios.get(pid), t_cambio)
    # narración y día
    if dia is not None:
        G.calendario(s, (36, 88, 88, 96), dia)
    narr = G.render(sit["narracion"], 17, G.BLANCO, True)
    caja = pygame.Rect(140, 84, min(870, narr.get_width() + 30), 30)
    s.blit(G.capa((14, 22, 40, 190), caja.size), caja.topleft)
    s.blit(narr, narr.get_rect(midleft=(caja.x + 15, caja.centery)))
    # globo de diálogo con cola hacia quien habla
    quien = C.PERSONAJES[hablante]
    G.globo(s, BURBUJA, POS_X[hablante], quien["nombre"], G.oscurecer(quien["ropa"], 0.05))
    G.parrafo(s, sit["dialogo"], (BURBUJA.x + 24, BURBUJA.y + 20), BURBUJA.w - 48, 21, G.TEXTO, max_chars=chars)
    if chars is not None and chars < len(sit["dialogo"]):
        G.texto(s, "Clic o ESPACIO para leer rápido", (BURBUJA.right - 16, BURBUJA.bottom - 8), 14,
                G.TEXTO_SUAVE, False, "bottomright")


def dibujar_reloj(s, restante, total, t, leido, encabezado, calidad=None):
    """Tarjeta superior derecha con el reloj de arena (o solo la situación)."""
    r = pygame.Rect(1030, 86, 214, 132)
    G.panel(s, r, (250, 251, 254), 16)
    G.texto(s, encabezado, (r.centerx, r.y + 10), 14, G.PRIMARIO, True, "midtop")
    if calidad:
        col = COLOR_CALIDAD[calidad]
        pygame.draw.circle(s, col, (r.centerx, r.y + 62), 24)
        G.icono(s, ICONO_CALIDAD[calidad], (r.centerx, r.y + 62), 22, G.BLANCO)
        G.texto(s, "¡Se acabó el tiempo!" if calidad == "tiempo" else "Respondido", (r.centerx, r.y + 96), 15,
                col, True, "midtop")
    elif total:
        urgente = restante <= 5
        pulso = 1 + (0.06 * math.sin(t * 12) if urgente else 0)
        G.reloj_arena(s, (r.right - 52, r.y + 76), int(84 * pulso), restante / total, t, urgente)
        G.texto(s, str(max(0, math.ceil(restante))), (r.x + 66, r.y + 66), int(50 * pulso),
                G.PELIGRO if urgente else G.TEXTO, True, "center")
        G.texto(s, "segundos" if leido else "espera a leer", (r.x + 66, r.y + 100), 14, G.TEXTO_SUAVE, True, "center")
    else:
        G.icono(s, "reloj", (r.centerx, r.y + 64), 40, G.GRIS)
        G.texto(s, "Sin límite de tiempo", (r.centerx, r.y + 98), 14, G.TEXTO_SUAVE, True, "midtop")


class Tutorial:
    """Señales paso a paso para aprender jugando (primera situación)."""

    PASOS_ANTES = [
        (BURBUJA, "Así empieza cada situación: lee qué pasa y qué te dicen. Haz clic o pulsa ESPACIO "
                  "para leer más rápido."),
        (ZONA_CONFIANZA, "Esta es la cuenta bancaria emocional de Covey: tu confianza con cada compañero. "
                         "Las buenas decisiones son depósitos; las malas, retiros."),
        (PANEL_OPCIONES, "Elige lo que vas a responder: clic, flechas ↑ ↓ y ENTER, o teclas 1 a 3. "
                         "El reloj espera mientras aprendes."),
    ]
    PASOS_DESPUES = [
        (PANEL_OPCIONES, "Aquí ves si tu decisión fue efectiva y por qué. Mira también cómo cambió la "
                         "confianza de tus compañeros."),
        (ZONA_HABITOS, "Cada decisión efectiva es una estrella del hábito. Con 2 de 3 estrellas lo dominas "
                       "y ganas su medalla."),
    ]

    def __init__(self):
        self.pasos = []
        self.i = 0
        self.t0 = 0.0

    @property
    def activo(self):
        return self.i < len(self.pasos)

    def iniciar(self, pasos, t):
        self.pasos = list(pasos)
        self.i = 0
        self.t0 = t

    def avanzar(self):
        self.i += 1

    def dibujar(self, s, t):
        if not self.activo:
            return
        rect, txt = self.pasos[self.i]
        r = rect.inflate(14, 14)
        sombra = (8, 12, 24, 165)
        for zona in [(0, 0, ANCHO, r.y), (0, r.bottom, ANCHO, ALTO - r.bottom),
                     (0, r.y, r.x, r.h), (r.right, r.y, ANCHO - r.right, r.h)]:
            if zona[2] > 0 and zona[3] > 0:
                s.blit(G.capa(sombra, (int(zona[2]), int(zona[3]))), (zona[0], zona[1]))
        G.resaltar(s, rect, t)
        caja = pygame.Rect(0, 0, 560, 0)
        alto = G.alto_parrafo(txt, 520, 18) + 66
        caja.size = (560, alto)
        if r.bottom + alto + 20 < ALTO:
            caja.midtop = (max(300, min(980, r.centerx)), r.bottom + 16)
        else:
            caja.midbottom = (max(300, min(980, r.centerx)), r.y - 16)
        G.panel(s, caja, G.BLANCO, 16, borde=G.ACENTO, grosor=3)
        G.texto(s, f"APRENDE A JUGAR  ·  {self.i + 1}/{len(self.pasos)}", (caja.x + 20, caja.y + 12), 13,
                G.ACENTO, True)
        G.parrafo(s, txt, (caja.x + 20, caja.y + 34), 520, 18, G.TEXTO)
        G.texto(s, "Clic o ENTER para seguir", (caja.right - 20, caja.bottom - 10), 14, G.PRIMARIO, True,
                "bottomright")


# ============================================================
# ESCENAS
# ============================================================

class Escena:
    pausable = False

    def __init__(self, juego):
        self.juego = juego
        self.t = 0.0
        self.botones = []

    def evento(self, ev):
        pass

    def actualizar(self, dt):
        self.t += dt
        for b in self.botones:
            b.actualizar(dt, self.juego.mouse)

    def dibujar(self, s):
        pass

    def dibujar_botones(self, s):
        for b in self.botones:
            b.dibujar(s, self.t)


# ------------------------------------------------------------
# Menú principal
# ------------------------------------------------------------

class EscenaMenu(Escena):
    def __init__(self, juego):
        super().__init__(juego)
        x, w = 70, 420
        self.b_jugar = Boton((x, 300, w, 66), "Jugar", flecha="der", pulso=True, tam=28)
        datos = [("Cómo jugar", "libro"), ("Mapa", "mapa"), ("Medallas", "medalla"), ("Récords", "trofeo"),
                 ("Opciones", "engrane_opciones"), ("Créditos", "info")]
        self.botones = [self.b_jugar]
        for i, (txt, ic) in enumerate(datos):
            fila, col = divmod(i, 2)
            self.botones.append(Boton((x + col * 214, 384 + fila * 64, 206, 54), txt, G.PRIMARIO, "claro",
                                      icono=ic, tam=20))
        self.botones.append(Boton((x, 584, w, 48), "Salir", G.PELIGRO, "claro", icono="salir", tam=19))
        self.nav = Navegador(self.botones, numeros=False)
        self.nav.poner(0)

    def evento(self, ev):
        b = self.nav.evento(ev)
        if not b:
            return
        self.juego.audio.play("clic")
        j = self.juego
        destinos = {"Jugar": EscenaJugadores, "Cómo jugar": EscenaComoJugar, "Mapa": EscenaMapa,
                    "Medallas": EscenaMedallas, "Récords": EscenaRecords, "Opciones": EscenaOpciones,
                    "Créditos": EscenaCreditos}
        if b.txt == "Salir":
            j.corriendo = False
        else:
            j.cambiar(destinos[b.txt](j))

    def dibujar(self, s):
        G.lugar(s, (0, 0, ANCHO, ALTO), "aula", 0)
        orden = [("carlos", 640, 0.92), ("sofia", 770, 0.92), ("ramfis", 905, 1.08),
                 ("diego", 1040, 0.92), ("ana", 1170, 0.92)]
        for pid, x, esc in orden:
            G.personaje(s, x, 650, esc, C.PERSONAJES[pid], "feliz", self.t)
        s.blit(G.capa((12, 20, 40, 225), (540, ALTO)), (0, 0))
        if self.juego.logo:
            s.blit(self.juego.logo_menu, (62, 50))
        G.texto(s, "M7", (214, 46), 96, G.BLANCO, True)
        G.texto(s, "El Desafío del Equipo", (218, 160), 30, G.ACENTO, True)
        G.parrafo(s, "Lidera a tu equipo durante 30 días y descubre si de verdad tienes Los 7 Hábitos "
                     "de la Gente Altamente Efectiva.", (72, 214), 430, 17, G.TEXTO_CLARO)
        self.dibujar_botones(s)
        G.texto(s, "↑ ↓ moverte  ·  ENTER elegir  ·  F11 pantalla completa", (270, 704), 14,
                G.TEXTO_CLARO, False, "midbottom")


# ------------------------------------------------------------
# Configuración: jugadores y dificultad
# ------------------------------------------------------------

class EscenaJugadores(Escena):
    def __init__(self, juego):
        super().__init__(juego)
        self.cantidad = 1
        self.nombres = ["", "", "", ""]
        self.campo = 0
        self.b_menos = Boton((496, 182, 66, 66), "", estilo="claro", flecha="izq")
        self.b_mas = Boton((718, 182, 66, 66), "", estilo="claro", flecha="der")
        self.b_volver = Boton((270, 566, 200, 54), "Volver", estilo="claro", flecha="izq")
        self.b_sig = Boton((810, 566, 200, 54), "Siguiente", flecha="der", pulso=True)
        self.botones = [self.b_menos, self.b_mas, self.b_volver, self.b_sig]

    def rect_campo(self, i):
        return pygame.Rect(420, 330 + i * 56, 440, 46)

    def cambiar_cantidad(self, d):
        nueva = max(1, min(C.MAX_JUGADORES, self.cantidad + d))
        if nueva != self.cantidad:
            self.cantidad = nueva
            self.campo = min(self.campo, nueva - 1)
            self.juego.audio.play("clic")

    def siguiente(self):
        self.juego.audio.play("clic")
        jugadores = []
        for i in range(self.cantidad):
            nombre = self.nombres[i].strip() or f"Jugador {i + 1}"
            jugadores.append(L.nuevo_jugador(nombre, COLORES_JUGADOR[i]))
        self.juego.cambiar(EscenaDificultad(self.juego, jugadores))

    def evento(self, ev):
        if ev.tipo == "clic":
            if self.b_menos.clic(ev.pos):
                self.cambiar_cantidad(-1)
            elif self.b_mas.clic(ev.pos):
                self.cambiar_cantidad(1)
            elif self.b_volver.clic(ev.pos):
                self.juego.audio.play("clic")
                self.juego.cambiar(EscenaMenu(self.juego))
            elif self.b_sig.clic(ev.pos):
                self.siguiente()
            for i in range(self.cantidad):
                if self.rect_campo(i).collidepoint(ev.pos):
                    self.campo = i
        elif ev.tipo == "tecla":
            if ev.tecla == pygame.K_ESCAPE:
                self.juego.cambiar(EscenaMenu(self.juego))
            elif ev.tecla == pygame.K_LEFT:
                self.cambiar_cantidad(-1)
            elif ev.tecla == pygame.K_RIGHT:
                self.cambiar_cantidad(1)
            elif ev.tecla in (pygame.K_DOWN, pygame.K_TAB):
                self.campo = (self.campo + 1) % self.cantidad
            elif ev.tecla == pygame.K_UP:
                self.campo = (self.campo - 1) % self.cantidad
            elif ev.tecla == pygame.K_BACKSPACE:
                self.nombres[self.campo] = self.nombres[self.campo][:-1]
            elif ev.tecla in (pygame.K_RETURN, pygame.K_KP_ENTER):
                if self.campo < self.cantidad - 1:
                    self.campo += 1
                else:
                    self.siguiente()
        elif ev.tipo == "texto":
            actual = self.nombres[self.campo]
            limpio = "".join(ch for ch in ev.texto if ch.isprintable())
            self.nombres[self.campo] = (actual + limpio)[:14]

    def dibujar(self, s):
        G.fondo(s)
        G.panel(s, (240, 84, 800, 556))
        G.texto(s, "¿Cuántos jugadores?", (640, 106), 30, G.TEXTO, True, "midtop")
        G.texto(s, "Solo, o de 2 a 4 por turnos en la misma computadora. Con 3 o 4 se forma el grupo con roles.",
                (640, 148), 16, G.TEXTO_SUAVE, False, "midtop")
        G.texto(s, str(self.cantidad), (640, 214), 56, G.PRIMARIO, True, "center")
        G.texto(s, "← → para cambiar", (640, 264), 14, G.TEXTO_SUAVE, False, "midtop")
        G.texto(s, "Escribe los nombres (opcional):", (420, 298), 17, G.TEXTO, True)
        for i in range(self.cantidad):
            r = self.rect_campo(i)
            color = COLORES_JUGADOR[i]
            pygame.draw.circle(s, color, (r.x - 30, r.centery), 17)
            G.texto(s, str(i + 1), (r.x - 30, r.centery), 16, G.BLANCO, True, "center")
            activo = (i == self.campo)
            pygame.draw.rect(s, G.BLANCO, r, border_radius=10)
            pygame.draw.rect(s, G.PRIMARIO if activo else G.LINEA, r, 3 if activo else 2, border_radius=10)
            if self.nombres[i]:
                tr = G.texto(s, self.nombres[i], (r.x + 16, r.centery), 20, G.TEXTO, False, "midleft")
                x_cursor = tr.right + 3
            else:
                G.texto(s, f"Jugador {i + 1}", (r.x + 16, r.centery), 20, (170, 176, 190), False, "midleft")
                x_cursor = r.x + 16
            if activo and int(self.t * 2) % 2 == 0:
                pygame.draw.line(s, G.PRIMARIO, (x_cursor, r.y + 11), (x_cursor, r.bottom - 11), 2)
            if activo:
                G.flecha(s, (r.x - 66, r.centery), 22, G.ACENTO, "der")
        self.dibujar_botones(s)
        ayuda(s, "TAB o ↑ ↓ cambiar de casilla   ·   ENTER continuar   ·   ESC volver")


class EscenaDificultad(Escena):
    def __init__(self, juego, jugadores):
        super().__init__(juego)
        self.jugadores = jugadores
        self.sel = 0
        self.tarjetas = [Boton((80 + i * 380, 146, 360, 390), "", G.PRIMARIO, "claro", dato=i, radio=20)
                         for i in range(3)]
        self.b_volver = Boton((80, 574, 200, 54), "Volver", estilo="claro", flecha="izq")
        self.b_ok = Boton((1000, 574, 200, 54), "Comenzar", flecha="der", pulso=True)
        self.botones = self.tarjetas + [self.b_volver, self.b_ok]
        self.nav = Navegador(self.tarjetas, horizontal=True)
        self.nav.poner(0)

    def comenzar(self):
        self.juego.audio.play("inicio")
        self.juego.iniciar_partida(self.jugadores, C.DIFICULTADES[self.sel])

    def evento(self, ev):
        if es_tecla(ev, pygame.K_ESCAPE) or (ev.tipo == "clic" and self.b_volver.clic(ev.pos)):
            self.juego.cambiar(EscenaJugadores(self.juego))
            return
        if ev.tipo == "clic" and self.b_ok.clic(ev.pos):
            self.comenzar()
            return
        if es_tecla(ev, pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
            self.sel = max(0, self.nav.i)
            self.comenzar()
            return
        b = self.nav.evento(ev)
        if b:
            self.sel = b.dato
            self.juego.audio.play("clic")
        elif ev.tipo == "tecla" and self.nav.i >= 0:
            self.sel = self.nav.i

    def dibujar(self, s):
        G.fondo(s)
        G.texto(s, "Elige la dificultad", (640, 76), 34, G.BLANCO, True, "midtop")
        G.texto(s, "Si es tu primera vez, empieza como Aprendiz: tendrás pistas y sin límite de tiempo.",
                (640, 116), 17, G.TEXTO_CLARO, False, "midtop")
        for b in self.tarjetas:
            b.dibujar(s, self.t)
            d = C.DIFICULTADES[b.dato]
            r = b.rect.move(0, -int(2 * b.hover))
            if b.dato == self.sel:
                pygame.draw.rect(s, G.EXITO, r, 4, border_radius=20)
                G.pastilla(s, "Seleccionada", (r.centerx, r.y - 14), G.EXITO, 15, ancla="midtop")
            G.logo_dificultad(s, (r.centerx, r.y + 84), 96, b.dato)
            G.texto(s, d["nombre"], (r.centerx, r.y + 136), 30, G.TEXTO, True, "midtop")
            for k, det in enumerate(d["detalles"]):
                y = r.y + 196 + k * 40
                G.icono(s, "check", (r.x + 48, y + 11), 16, G.EXITO)
                G.texto(s, det, (r.x + 68, y), 19, G.TEXTO)
            G.texto(s, f"Tecla {b.dato + 1}", (r.centerx, r.bottom - 26), 14, G.TEXTO_SUAVE, True, "center")
        self.b_volver.dibujar(s, self.t)
        self.b_ok.dibujar(s, self.t)
        ayuda(s, "← → elegir   ·   ENTER comenzar   ·   ESC volver")


# ------------------------------------------------------------
# Historia
# ------------------------------------------------------------

class EscenaHistoria(Escena):
    def __init__(self, juego):
        super().__init__(juego)
        nombres = [j["nombre"] for j in juego.partida.jugadores]
        plural = len(nombres) > 1
        quien = nombres[0] if not plural else ", ".join(nombres[:-1]) + " y " + nombres[-1]
        grupo = len(nombres) >= C.MIN_JUGADORES_GRUPO
        self.paginas = [
            f"¡Bienvenido{'s' if plural else ''}, {quien}! Soy el profesor Ramfis. Les dejo el proyecto "
            "final del curso: el equipo tiene 30 días para entregarlo.",
            f"{'Cada uno de ustedes liderará' if plural else 'Tú serás el líder de'} un equipo con Carlos, "
            "Sofía, Diego y Ana. Son muy talentosos... pero también muy diferentes.",
            "Habrá 7 misiones, una por cada hábito de Covey, con 3 situaciones cada una. Cuiden la confianza "
            "de cada compañero: cada decisión es un depósito o un retiro.",
            "También habrá imprevistos. Lo que decidan al inicio puede ayudarlos o complicarlos después. "
            "Recuerden: no eligen lo que pasa, pero sí cómo responden.",
            ("El día 30 evaluaré la entrega y, como son 3 o más, formaremos el grupo: líder, sublíder, "
             "coordinador" + (" y comunicador" if len(nombres) >= 4 else " y comunicador en una sola persona")
             + ". ¡Adelante!")
            if grupo else
            (f"El día 30 evaluaré la entrega y {'conocerán su' if plural else 'conocerás tu'} estilo de líder: "
             "visionario, organizador, conciliador o integrador. ¡Adelante!"),
        ]
        self.pag = 0
        self.chars = 0.0
        self.b_saltar = Boton((60, 600, 220, 52), "Saltar historia", estilo="claro")
        self.b_sig = Boton((1020, 600, 200, 52), "Siguiente", flecha="der", pulso=True)
        self.botones = [self.b_saltar, self.b_sig]

    def avanzar(self):
        txt = self.paginas[self.pag]
        if self.chars < len(txt):
            self.chars = len(txt)
            return
        self.juego.audio.play("clic")
        if self.pag < len(self.paginas) - 1:
            self.pag += 1
            self.chars = 0
        else:
            self.juego.siguiente_turno()

    def evento(self, ev):
        if ev.tipo == "clic" and self.b_saltar.clic(ev.pos):
            self.juego.audio.play("clic")
            self.juego.siguiente_turno()
        elif ev.tipo == "clic" or es_tecla(ev, pygame.K_RETURN, pygame.K_SPACE, pygame.K_RIGHT, pygame.K_KP_ENTER):
            self.avanzar()
        elif es_tecla(ev, pygame.K_ESCAPE):
            self.juego.cambiar(EscenaMenu(self.juego))

    def actualizar(self, dt):
        super().actualizar(dt)
        self.chars = min(len(self.paginas[self.pag]), self.chars + dt * self.juego.velocidad_texto)
        self.b_sig.txt = "¡Comenzar!" if self.pag == len(self.paginas) - 1 else "Siguiente"

    def dibujar(self, s):
        G.lugar(s, (0, 0, ANCHO, ALTO), "aula", 0)
        txt = self.paginas[self.pag]
        G.personaje(s, 230, 640, 1.35, C.PERSONAJES["ramfis"], "feliz", self.t, self.chars < len(txt))
        if self.pag >= 1:
            for k, pid in enumerate(C.EQUIPO):
                x = 560 + k * 175
                G.personaje(s, x, 600, 1.0, C.PERSONAJES[pid], "neutral" if self.pag == 1 else "feliz", self.t)
                r = pygame.Rect(0, 0, 150, 46)
                r.midtop = (x, 604)
                pygame.draw.rect(s, (255, 255, 255), r, border_radius=12)
                G.texto(s, C.PERSONAJES[pid]["nombre"], (x, r.y + 4), 17, G.TEXTO, True, "midtop")
                G.texto(s, C.PERSONAJES[pid]["rasgos"][0], (x, r.y + 25), 13, G.TEXTO_SUAVE, False, "midtop")
        G.globo(s, (60, 90, 1160, 176), 230, "Prof. Ramfis", C.PERSONAJES["ramfis"]["ropa"])
        G.parrafo(s, txt, (92, 120), 1100, 27, G.TEXTO, max_chars=int(self.chars))
        pygame.draw.rect(s, (12, 20, 38), (0, 0, ANCHO, 52))
        G.texto(s, "LA HISTORIA", (640, 16), 18, G.ACENTO, True, "midtop")
        for i in range(len(self.paginas)):
            col = G.ACENTO if i == self.pag else (150, 160, 180)
            pygame.draw.circle(s, col, (640 - 48 + i * 24, 690), 7 if i == self.pag else 5)
        self.dibujar_botones(s)


# ------------------------------------------------------------
# Situación (o imprevisto): escenario arriba, respuestas abajo
# ------------------------------------------------------------

class EscenaMision(Escena):
    pausable = True

    def __init__(self, juego, k=0, evento=None):
        super().__init__(juego)
        p = juego.partida
        self.j = p.jugador()
        self.idx = p.mision_idx
        self.m = C.MISIONES[self.idx]
        self.config = p.config
        self.k = k
        self.imprevisto = evento
        if evento:
            self.sit = evento
            self.dia = evento["dia"]
            opciones = [{"texto": t, "calidad": c, "feedback": f} for t, c, f in evento["opciones"]]
            self.consecuencia = L.consecuencia_evento(self.j, evento)
            self.fase = "consecuencia"
        else:
            self.sit = self.m["situaciones"][p.seleccion[self.idx][k]]
            self.dia = dia_actual(self.idx, k)
            opciones = self.sit["opciones"]
            self.consecuencia = None
            self.fase = "decidir"
        self.opciones = random.sample(opciones, len(opciones))
        self.botones = [Boton((236, 482 + i * 54, 1000, 48), o["texto"], self.j["color"], "dialogo",
                              numero=i + 1, tam=19, dato=o, radio=12) for i, o in enumerate(self.opciones)]
        self.nav = Navegador(self.botones)
        self.b_cont = Boton((1016, 586, 220, 50), "Continuar", flecha="der", pulso=True)
        self.b_resp = Boton((936, 586, 300, 50), "¿Cómo respondes?", flecha="der", pulso=True)
        self.chars = 0.0
        self.total = len(self.sit["dialogo"])
        self.tiempo = self.config["tiempo"]
        self.restante = float(self.tiempo or 0)
        self.ultimo_tic = None
        self.r = None
        self.valores = None
        self.t_r = 0.0
        self.cambios = self.consecuencia["confianza"] if self.consecuencia else []
        self.t_cambio = 0.0 if self.consecuencia else -10.0
        self.tuto = Tutorial()
        self.con_tutorial = (not evento and k == 0 and self.idx == 0 and p.jugador_idx == 0
                             and p.tutorial_pendiente)
        if self.con_tutorial:
            p.tutorial_pendiente = False

    @property
    def leido(self):
        return self.chars >= self.total

    # -- entrada --
    def evento(self, ev):
        if self.tuto.activo:
            if es_avanzar(ev):
                self.juego.audio.play("clic")
                self.tuto.avanzar()
            return
        if self.fase == "consecuencia":
            if (ev.tipo == "clic" and self.b_resp.clic(ev.pos)) or es_tecla(ev, pygame.K_RETURN, pygame.K_KP_ENTER):
                self.juego.audio.play("clic")
                self.fase = "decidir"
                self.chars = self.total
            elif ev.tipo == "clic" or es_tecla(ev, pygame.K_SPACE):
                self.chars = self.total
            return
        if self.r is not None:
            if (ev.tipo == "clic" and self.b_cont.clic(ev.pos)) or es_tecla(ev, pygame.K_RETURN, pygame.K_SPACE,
                                                                            pygame.K_KP_ENTER):
                self.juego.audio.play("clic")
                self.siguiente()
            return
        if not self.leido:
            if (ev.tipo == "clic" and ESCENA.collidepoint(ev.pos)) or es_tecla(ev, pygame.K_SPACE):
                self.chars = self.total
                return
        b = self.nav.evento(ev)
        if b:
            self.resolver(b)

    def resolver(self, b):
        self.chars = self.total
        antes = self.j["puntos"]
        opcion = b.dato if b else None
        if self.imprevisto:
            self.r = L.resolver_evento(self.j, self.imprevisto, opcion, self.config)
        else:
            self.r = L.resolver_situacion(self.j, self.idx, self.sit, opcion, self.config)
        self.antes = {"puntos": antes}
        self.despues = {"puntos": self.j["puntos"]}
        self.valores = dict(self.antes)
        self.t_r = self.t
        self.cambios = self.r["confianza"]
        self.t_cambio = 0.0
        self.elegida = b.dato if b else None
        self.mejor = next(o for o in self.opciones if o["calidad"] == "optima")
        snd = {"optima": "acierto", "regular": "error", "mala": "error", "tiempo": "tiempo"}
        self.juego.audio.play(snd[self.r["calidad"]])
        for ins in self.r["insignias"]:
            self.juego.medalla(ins)
        if self.r.get("marca"):
            self.juego.toast("Ventaja para el equipo", C.MARCAS_TEXTO[self.r["marca"]], "check", G.EXITO, "nivel")
        self.b_cont.txt = "Continuar" if (self.imprevisto or self.k < C.SITUACIONES_POR_MISION - 1) else "Ver resultado"
        if self.con_tutorial:
            self.tuto.iniciar(Tutorial.PASOS_DESPUES, self.t)

    def siguiente(self):
        if self.imprevisto:
            self.juego.turno_terminado()
        elif self.k < C.SITUACIONES_POR_MISION - 1:
            self.juego.cambiar(EscenaMision(self.juego, self.k + 1))
        elif self.idx in C.RETOS:
            self.juego.cambiar(EscenaReto(self.juego))
        else:
            self.juego.cambiar(EscenaFinMision(self.juego))

    # -- tiempo --
    def actualizar(self, dt):
        super().actualizar(dt)
        for b in (self.b_cont, self.b_resp):
            b.actualizar(dt, self.juego.mouse)
        self.t_cambio += dt
        self.chars = min(self.total, self.chars + dt * self.juego.velocidad_texto)
        if self.con_tutorial and self.leido and self.r is None and not self.tuto.pasos:
            self.tuto.iniciar(Tutorial.PASOS_ANTES, self.t)
        if self.r is not None:
            k = max(0.0, min(1.0, (self.t - self.t_r - 0.2) / 0.7))
            k = 1 - (1 - k) ** 3
            self.valores["puntos"] = self.antes["puntos"] + (self.despues["puntos"] - self.antes["puntos"]) * k
            return
        if (self.tiempo and self.leido and self.fase == "decidir" and not self.tuto.activo and not self.con_tutorial
                and self.juego.medalla_actual is None):
            self.restante -= dt
            seg = math.ceil(self.restante)
            if seg <= 5 and seg != self.ultimo_tic and self.restante > 0:
                self.ultimo_tic = seg
                self.juego.audio.play("tic")
            if self.restante <= 0:
                self.resolver(None)

    # -- dibujo --
    def dibujar(self, s):
        G.fondo(s)
        if self.imprevisto:
            barra_superior(s, f"IMPREVISTO  ·  DÍA {self.dia} DE 30", self.imprevisto["titulo"], self.idx + 1, self.j)
        else:
            barra_superior(s, f"MISIÓN {self.idx + 1} DE 7  ·  {C.LUGARES[self.sit['lugar']].upper()}",
                           self.m["habito"], self.idx, self.j)
        exprs = None
        if self.r is not None:
            exprs = {p: REACCION[self.r["calidad"]] for p, _ in self.sit["escena"]}
        dibujar_lugar_situacion(s, self.sit, self.t, self.j, exprs, int(self.chars), not self.leido,
                                self.cambios, self.t_cambio, self.dia)
        encabezado = "IMPREVISTO" if self.imprevisto else f"SITUACIÓN {self.k + 1} DE {C.SITUACIONES_POR_MISION}"
        dibujar_reloj(s, self.restante, self.tiempo if self.fase == "decidir" else None,
                      self.t, self.leido, encabezado, self.r["calidad"] if self.r else None)
        G.panel(s, PANEL_OPCIONES)
        if self.fase == "consecuencia":
            self.dibujar_consecuencia(s)
        elif self.r is None:
            self.dibujar_opciones(s)
        else:
            self.dibujar_resultado(s)
        hud(s, self.j, self.valores)
        self.tuto.dibujar(s, self.t)

    def columna_jugador(self, s):
        pygame.draw.circle(s, self.j["color"], (110, 506), 34)
        G.texto(s, self.j["nombre"][0].upper(), (110, 506), 32, G.BLANCO, True, "center")
        G.texto(s, "Tú", (110, 546), 17, G.TEXTO, True, "midtop")

    def dibujar_opciones(self, s):
        self.columna_jugador(s)
        G.texto(s, "¿Qué respondes?", (236, 454), 21, G.TEXTO, True)
        G.texto(s, "Clic, ↑ ↓ y ENTER, o teclas 1 a 3", (1236, 458), 15, G.TEXTO_SUAVE, False, "topright")
        if self.config["pistas"]:
            G.icono(s, "bombilla", (52, 590), 20, G.ACENTO)
            G.parrafo(s, self.sit["pista"], (66, 576), 160, 14, (120, 86, 20), True, interlineado=1.1)
        for b in self.botones:
            b.dibujar(s, self.t)

    def dibujar_consecuencia(self, s):
        c = self.consecuencia
        col = G.EXITO if c["tiene"] else G.PELIGRO
        pygame.draw.circle(s, col, (110, 520), 34)
        G.icono(s, "check" if c["tiene"] else "x", (110, 520), 30, G.BLANCO)
        G.texto(s, "Consecuencia de lo que decidieron antes", (236, 456), 15, col, True)
        G.parrafo(s, c["texto"], (236, 480), 980, 21, G.TEXTO, True)
        chips = []
        if c["puntos"]:
            chips.append((f"+{c['puntos']} pts", G.EXITO))
        if c["confianza"]:
            v = c["confianza"][0][1]
            chips.append((f"Confianza {v:+d} con todos", G.EXITO if v > 0 else G.PELIGRO))
        x = 236
        for txt, cc in chips:
            r = G.pastilla(s, txt, (x, 552), cc, 16)
            x = r.right + 10 if r else x + 160
        G.texto(s, self.imprevisto["pista"], (236, 600), 16, G.TEXTO_SUAVE, True)
        self.b_resp.dibujar(s, self.t)

    def dibujar_resultado(self, s):
        cal = self.r["calidad"]
        col = COLOR_CALIDAD[cal]
        pygame.draw.circle(s, col, (110, 520), 34)
        G.icono(s, ICONO_CALIDAD[cal], (110, 520), 30, G.BLANCO)
        G.texto(s, C.CALIDAD_TEXTO[cal], (236, 454), 23, col, True)
        chips = []
        if self.r["puntos"]:
            chips.append(f"+{self.r['puntos']} pts")
        if self.r["bono"]:
            chips.append(f"racha x{self.j['racha']}")
        x = 1236
        for txt in reversed(chips):
            sup = G.render(txt, 16, G.BLANCO, True)
            r = pygame.Rect(0, 0, sup.get_width() + 22, sup.get_height() + 8)
            r.topright = (x, 456)
            pygame.draw.rect(s, G.EXITO if "pts" in txt else G.ADVERTENCIA, r, border_radius=r.h // 2)
            s.blit(sup, sup.get_rect(center=r.center))
            x = r.x - 8
        if self.elegida:
            G.parrafo(s, f"Respondiste: «{self.elegida['texto']}»", (236, 488), 980, 16, G.TEXTO_SUAVE, True)
        G.parrafo(s, self.r["feedback"], (236, 516), 760, 19, G.TEXTO, interlineado=1.25)
        if cal != "optima":
            G.icono(s, "check", (246, 612), 16, G.EXITO)
            G.parrafo(s, f"Lo más efectivo: {self.mejor['texto']}", (262, 602), 730, 15, G.EXITO, True,
                      interlineado=1.1)
        self.b_cont.dibujar(s, self.t)


# ------------------------------------------------------------
# Mini-reto (al final de las misiones 1 y 3)
# ------------------------------------------------------------

class EscenaReto(Escena):
    pausable = True

    def __init__(self, juego):
        super().__init__(juego)
        p = juego.partida
        self.j = p.jugador()
        self.idx = p.mision_idx
        self.reto = C.RETOS[self.idx]
        self.config = p.config
        n = len(self.reto["columnas"])
        self.resp = [None] * len(self.reto["items"])
        self.fila = 0
        ancho = 640 // n - 8
        self.celdas = []
        for i in range(len(self.reto["items"])):
            fila = []
            for c in range(n):
                fila.append(pygame.Rect(580 + c * (ancho + 8), self.y_fila(i), ancho, 48))
            self.celdas.append(fila)
        self.b_ok = Boton((1000, 586, 230, 52), "Comprobar", flecha="der", pulso=True)
        self.b_ok.activo = False
        self.botones = [self.b_ok]
        self.resultado = None

    def y_fila(self, i):
        paso = 66 if len(self.reto["items"]) <= 4 else 54
        return 214 + i * paso

    def comprobar(self):
        aciertos, puntos = L.resolver_reto(self.j, self.reto, self.resp, self.config)
        self.resultado = (aciertos, puntos)
        self.juego.audio.play("acierto" if aciertos == len(self.resp) else "error")
        self.b_ok.txt = "Continuar"
        self.b_ok.activo = True

    def evento(self, ev):
        if self.resultado:
            if (ev.tipo == "clic" and self.b_ok.clic(ev.pos)) or es_tecla(ev, pygame.K_RETURN, pygame.K_KP_ENTER,
                                                                          pygame.K_SPACE):
                self.juego.audio.play("clic")
                self.juego.cambiar(EscenaFinMision(self.juego))
            return
        n = len(self.reto["columnas"])
        if ev.tipo == "clic":
            for i, fila in enumerate(self.celdas):
                for c, r in enumerate(fila):
                    if r.collidepoint(ev.pos):
                        self.resp[i] = c
                        self.fila = i
                        self.juego.audio.play("clic")
            if self.b_ok.clic(ev.pos):
                self.comprobar()
        elif ev.tipo == "tecla":
            if ev.tecla == pygame.K_DOWN:
                self.fila = (self.fila + 1) % len(self.resp)
            elif ev.tecla == pygame.K_UP:
                self.fila = (self.fila - 1) % len(self.resp)
            elif ev.tecla in (pygame.K_LEFT, pygame.K_RIGHT):
                d = 1 if ev.tecla == pygame.K_RIGHT else -1
                actual = self.resp[self.fila]
                self.resp[self.fila] = (0 if d > 0 else n - 1) if actual is None else (actual + d) % n
                self.juego.audio.play("clic")
            elif ev.texto and ev.texto.isdigit() and 1 <= int(ev.texto) <= n:
                self.resp[self.fila] = int(ev.texto) - 1
                self.fila = min(len(self.resp) - 1, self.fila + 1)
                self.juego.audio.play("clic")
            elif ev.tecla in (pygame.K_RETURN, pygame.K_KP_ENTER) and self.b_ok.activo:
                self.comprobar()
        self.b_ok.activo = all(r is not None for r in self.resp)

    def dibujar(self, s):
        G.fondo(s)
        barra_superior(s, f"MISIÓN {self.idx + 1} DE 7  ·  MINI-RETO", self.reto["titulo"], self.idx, self.j)
        G.panel(s, (20, 80, 1240, 564))
        G.icono(s, "objetivo", (58, 118), 34, G.MORADO)
        G.texto(s, self.reto["titulo"], (86, 100), 26, G.TEXTO, True)
        G.texto(s, self.reto["instruccion"], (86, 136), 18, G.TEXTO_SUAVE)
        n = len(self.reto["columnas"])
        for c, nombre in enumerate(self.reto["columnas"] if n > 2 else []):
            r = self.celdas[0][c]
            G.parrafo(s, nombre, (r.x, 172), r.w, 15 if n > 2 else 17, G.MORADO, True, interlineado=1.05,
                      centrado=True)
        for i, (txt, ok) in enumerate(self.reto["items"]):
            y = self.y_fila(i)
            fila = pygame.Rect(48, y - 6, 1184, 60)
            if i == self.fila and not self.resultado:
                pygame.draw.rect(s, (255, 248, 226), fila, border_radius=12)
                G.flecha(s, (62, y + 24), 18, G.ACENTO, "der")
            G.parrafo(s, txt, (84, y + 4 if len(txt) > 44 else y + 12), 470, 18, G.TEXTO, True, interlineado=1.1)
            for c, r in enumerate(self.celdas[i]):
                elegido = self.resp[i] == c
                if self.resultado:
                    if c == ok:
                        fondo_c, borde = G.aclarar(G.EXITO, 0.82), G.EXITO
                    elif elegido:
                        fondo_c, borde = G.aclarar(G.PELIGRO, 0.85), G.PELIGRO
                    else:
                        fondo_c, borde = G.PANEL_2, G.LINEA
                else:
                    sobre = r.collidepoint(self.juego.mouse)
                    fondo_c = G.aclarar(G.MORADO, 0.8) if elegido else (G.aclarar(G.MORADO, 0.93) if sobre else G.PANEL_2)
                    borde = G.MORADO if elegido else G.LINEA
                pygame.draw.rect(s, fondo_c, r, border_radius=10)
                pygame.draw.rect(s, borde, r, 3 if elegido or (self.resultado and c == ok) else 2, border_radius=10)
                etiqueta = ["I", "II", "III", "IV"][c] if n > 2 else self.reto["columnas"][c]
                G.texto(s, etiqueta, r.center, 18, G.TEXTO, True, "center")
                if self.resultado and c == ok:
                    G.icono(s, "check", (r.right - 18, r.centery), 16, G.EXITO)
                elif self.resultado and elegido:
                    G.icono(s, "x", (r.right - 18, r.centery), 14, G.PELIGRO)
        if self.resultado:
            aciertos, puntos = self.resultado
            caja = pygame.Rect(48, 548, 920, 84)
            pygame.draw.rect(s, (255, 246, 222), caja, border_radius=12)
            G.texto(s, f"{aciertos} de {len(self.resp)} correctas  ·  +{puntos} pts", (caja.x + 18, caja.y + 10), 18,
                    G.EXITO if aciertos == len(self.resp) else (150, 106, 20), True)
            G.parrafo(s, self.reto["explicacion"], (caja.x + 18, caja.y + 36), 880, 15, G.TEXTO, interlineado=1.15)
        else:
            G.texto(s, "Clic en una casilla, o ↑ ↓ para la fila y ← → (o 1 a %d) para elegir." % n, (48, 602), 16,
                    G.TEXTO_SUAVE)
        self.dibujar_botones(s)
        hud(s, self.j)


# ------------------------------------------------------------
# Fin de la misión: estrellas del hábito, lección y dato curioso
# ------------------------------------------------------------

class EscenaFinMision(Escena):
    pausable = True

    def __init__(self, juego):
        super().__init__(juego)
        p = juego.partida
        self.j = p.jugador()
        self.idx = p.mision_idx
        self.m = C.MISIONES[self.idx]
        self.res = L.cerrar_mision(self.j, self.idx)
        self.b = Boton((1000, 574, 240, 54), "Continuar", flecha="der", pulso=True)
        self.botones = [self.b]
        self.nav = Navegador(self.botones)
        self.nav.poner(0)
        juego.audio.play("nivel" if self.res["dominado"] else "error")
        for ins in self.res["insignias"]:
            juego.medalla(ins)

    def evento(self, ev):
        if self.nav.evento(ev):
            self.juego.audio.play("clic")
            if self.idx in C.EVENTOS:
                self.juego.cambiar(EscenaMision(self.juego, evento=C.EVENTOS[self.idx]))
            else:
                self.juego.turno_terminado()

    def dibujar(self, s):
        G.fondo(s)
        barra_superior(s, f"MISIÓN {self.idx + 1} DE 7 COMPLETADA  ·  DÍA {self.m['dias'][1]} DE 30",
                       self.m["habito"], self.idx + 1, self.j)
        G.panel(s, (20, 80, 600, 560))
        G.texto(s, "¿Tienes este hábito?", (320, 100), 26, G.TEXTO, True, "midtop")
        n = self.res["estrellas"]
        estrellas_grandes(s, (320, 190), n, tam=40, t=self.t, t0=0.3)
        G.texto(s, f"{n} de 3 decisiones efectivas", (320, 248), 18, G.TEXTO_SUAVE, True, "midtop")
        nombre = C.INSIGNIA_HABITO[self.idx]
        if self.res["dominado"]:
            G.pastilla(s, "¡HÁBITO DOMINADO!", (320, 282), G.EXITO, 18, ancla="midtop")
            G.medalla(s, (320, 396), 116, C.ESTILO_INSIGNIA[nombre])
            G.texto(s, f"Medalla: {nombre}", (320, 470), 18, G.TEXTO, True, "midtop")
        else:
            G.pastilla(s, "HÁBITO POR MEJORAR", (320, 282), G.ADVERTENCIA, 18, ancla="midtop")
            G.medalla(s, (320, 396), 116, C.ESTILO_INSIGNIA[nombre], bloqueada=True)
            G.texto(s, "Necesitas 2 de 3 para dominarlo", (320, 470), 17, G.TEXTO_SUAVE, True, "midtop")
        if self.res["victoria"]:
            G.pastilla(s, f"¡{self.res['victoria'].upper()}! Ahora eres {C.MADUREZ[L.madurez(self.j)][0]}",
                       (320, 506), G.MORADO, 16, ancla="midtop")
            G.parrafo(s, C.CONSEJO_HABITO[self.idx], (60, 548), 520, 16, G.TEXTO_SUAVE, centrado=True)
        else:
            G.parrafo(s, C.CONSEJO_HABITO[self.idx], (60, 512), 520, 17, G.TEXTO_SUAVE, centrado=True)
        G.panel(s, (640, 80, 620, 560))
        r = pygame.Rect(660, 100, 580, 210)
        pygame.draw.rect(s, G.PANEL_2, r, border_radius=14)
        G.icono(s, "libro", (690, r.y + 28), 26, G.MORADO)
        G.texto(s, "Lección del hábito", (714, r.y + 16), 20, G.MORADO, True)
        G.parrafo(s, self.m["leccion"], (684, r.y + 54), 535, 19, G.TEXTO, interlineado=1.3)
        r2 = pygame.Rect(660, 326, 580, 232)
        pygame.draw.rect(s, (255, 246, 222), r2, border_radius=14)
        G.icono(s, "bombilla", (690, r2.y + 28), 26, G.ACENTO)
        G.texto(s, "¿Sabías que...?", (714, r2.y + 16), 20, (150, 106, 20), True)
        G.parrafo(s, self.m["dato"], (684, r2.y + 54), 535, 19, G.TEXTO, interlineado=1.3)
        self.dibujar_botones(s)
        hud(s, self.j)


# ------------------------------------------------------------
# Día 30: entrega del proyecto y boleta de hábitos
# ------------------------------------------------------------

class EscenaEntrega(Escena):
    def __init__(self, juego, i, nuevas):
        super().__init__(juego)
        p = juego.partida
        self.i = i
        self.j = p.jugadores[i]
        self.titulo, self.color, self.cumplida, self.dom = L.evaluar(self.j)
        self.b = Boton((990, 580, 250, 54), "Ver mis logros", flecha="der", pulso=True)
        self.botones = [self.b]
        self.nav = Navegador(self.botones)
        self.nav.poner(0)
        self.confeti = G.Confeti()
        if self.cumplida:
            self.confeti.lanzar()
            juego.audio.play("victoria")
        else:
            juego.audio.play("derrota")
        for ins in nuevas:
            juego.medalla(ins)
        if self.cumplida:
            self.veredicto = (f"¡Felicidades, {self.j['nombre']}! El equipo entregó a tiempo y demostró "
                              f"{self.dom} de los 7 hábitos. Proyecto aprobado.")
        else:
            self.veredicto = (f"{self.j['nombre']}, el equipo entregó, pero solo demostró {self.dom} de los 7 "
                              f"hábitos. Necesitan al menos {C.HABITOS_PARA_CUMPLIR}. ¡Pueden mejorar!")

    def evento(self, ev):
        if self.nav.evento(ev):
            self.juego.audio.play("clic")
            self.juego.cambiar(EscenaPerfil(self.juego, self.i))

    def actualizar(self, dt):
        super().actualizar(dt)
        self.confeti.actualizar(dt)

    def dibujar(self, s):
        G.fondo(s)
        barra_superior(s, "DÍA 30 DE 30  ·  ENTREGA DEL PROYECTO", f"Resultado de {self.j['nombre']}", 7, self.j)
        G.lugar(s, (20, 80, 420, 560), "aula")
        G.globo(s, (40, 104, 380, 196), 230, "Prof. Ramfis", C.PERSONAJES["ramfis"]["ropa"])
        G.parrafo(s, self.veredicto, (62, 132), 336, 19, G.TEXTO)
        G.personaje(s, 230, 610, 1.2, C.PERSONAJES["ramfis"], "feliz" if self.cumplida else "preocupado", self.t)
        G.panel(s, (460, 80, 800, 560))
        G.pastilla(s, "¡MISIÓN CUMPLIDA!" if self.cumplida else "MISIÓN NO CUMPLIDA", (488, 98),
                   G.EXITO if self.cumplida else G.PELIGRO, 16)
        G.icono(s, "trofeo", (516, 166), 46, self.color)
        G.texto(s, self.titulo, (552, 140), 30, G.TEXTO, True)
        G.texto(s, f"Dificultad: {self.juego.partida.config['nombre']}", (554, 178), 15, G.TEXTO_SUAVE)
        datos = [("Hábitos", f"{self.dom}/7"), ("Puntos", self.j["puntos"]),
                 ("Confianza", L.confianza_promedio(self.j)), ("Madurez", C.MADUREZ[L.madurez(self.j)][0])]
        for k, (nom, val) in enumerate(datos):
            r = pygame.Rect(488 + k * 186, 208, 172, 62)
            pygame.draw.rect(s, G.PANEL_2, r, border_radius=12)
            G.texto(s, str(val), (r.centerx, r.y + 8), 24 if len(str(val)) < 10 else 17, G.TEXTO, True, "midtop")
            G.texto(s, nom, (r.centerx, r.y + 40), 14, G.TEXTO_SUAVE, True, "midtop")
        G.texto(s, "Boleta de hábitos", (488, 284), 19, G.TEXTO, True)
        for k, m in enumerate(C.MISIONES):
            y = 314 + k * 33
            e = self.j["estrellas"][k]
            if k % 2 == 0:
                pygame.draw.rect(s, G.PANEL_2, (484, y - 4, 752, 31), border_radius=8)
            G.texto(s, m["habito"], (498, y + 1), 17, G.TEXTO, e >= 2)
            for q in range(3):
                G.estrella(s, (1000 + q * 26, y + 11), 10, G.ACENTO if q < e else (205, 210, 222))
            G.pastilla(s, "Dominado" if e >= 2 else "Por mejorar", (1228, y - 2),
                       G.EXITO if e >= 2 else G.ADVERTENCIA, 13, ancla="topright")
        fuerte, debil = L.habito_mas_fuerte(self.j), L.habito_mas_debil(self.j)
        G.icono(s, "estrella", (498, 562), 18, G.ACENTO)
        G.texto(s, "Más fuerte: " + C.MISIONES[fuerte]["habito"].split(": ")[1], (514, 552), 15, G.TEXTO, True)
        G.icono(s, "bombilla", (498, 592), 18, G.ACENTO)
        G.parrafo(s, f"Para practicar: {C.CONSEJO_HABITO[debil]}", (514, 582), 456, 15, (120, 86, 20), True,
                  interlineado=1.1)
        self.dibujar_botones(s)
        self.confeti.dibujar(s)


# ------------------------------------------------------------
# Logros del jugador: estilo de líder, confianza y medallas
# ------------------------------------------------------------

class EscenaPerfil(Escena):
    def __init__(self, juego, i):
        super().__init__(juego)
        p = juego.partida
        self.i = i
        self.j = p.jugadores[i]
        self.estilo = L.estilo_lider(self.j)
        self.puntajes = L.puntajes_estilos(self.j)
        n = len(p.jugadores)
        if i + 1 < n:
            txt = "Siguiente jugador"
        elif n >= C.MIN_JUGADORES_GRUPO:
            txt = "Formar el grupo"
        elif n == 2:
            txt = "Ver podio"
        else:
            txt = "Menú principal"
        self.b = Boton((990, 584, 250, 54), txt, flecha="der", pulso=True)
        self.botones = [self.b]
        self.nav = Navegador(self.botones)
        self.nav.poner(0)
        juego.audio.play("insignia")

    def evento(self, ev):
        if self.nav.evento(ev):
            self.juego.audio.play("clic")
            self.juego.perfil_siguiente(self.i)

    def dibujar(self, s):
        G.fondo(s)
        barra_superior(s, "DÍA 30 DE 30  ·  TUS LOGROS", f"Estilo de líder de {self.j['nombre']}", 7, self.j)
        G.panel(s, (20, 80, 600, 560))
        G.texto(s, "TU ESTILO DE LÍDER", (320, 98), 17, G.PRIMARIO, True, "midtop")
        e = self.estilo
        G.emblema(s, (320, 200), 160, e["emblema"], "rombo")
        G.texto(s, e["nombre"], (320, 290), 32, G.TEXTO, True, "midtop")
        G.parrafo(s, e["desc"], (70, 334), 500, 18, G.TEXTO, centrado=True)
        G.texto(s, e["base"], (320, 386), 15, G.TEXTO_SUAVE, True, "midtop")
        G.texto(s, "Así te fue en cada estilo (promedio de estrellas):", (52, 424), 15, G.TEXTO_SUAVE, True)
        for k, est in enumerate(C.ESTILOS_LIDER):
            y = 452 + k * 42
            v = self.puntajes[est["id"]]
            G.emblema(s, (68, y + 12), 30, est["emblema"], "rombo")
            G.texto(s, est["nombre"], (92, y + 2), 17, G.TEXTO, est["id"] == e["id"])
            G.barra(s, (310, y + 7, 220, 12), v, est["emblema"][1], 3)
            G.texto(s, f"{v:.1f}/3", (590, y + 1), 16, G.TEXTO, True, "topright")
        G.panel(s, (640, 80, 620, 490))
        G.texto(s, "Cuenta bancaria emocional", (664, 96), 18, G.TEXTO, True)
        for k, pid in enumerate(C.EQUIPO):
            x = 664 + k * 146
            v = self.j["confianza"][pid]
            G.texto(s, C.PERSONAJES[pid]["nombre"], (x, 126), 15, G.TEXTO, True)
            G.icono(s, "corazon", (x + 10, 158), 16, color_confianza(v))
            G.barra(s, (x + 24, 152, 80, 12), v, color_confianza(v))
            G.texto(s, str(v), (x + 134, 148), 16, G.TEXTO, True, "topright")
        G.texto(s, f"Medallas de esta partida ({len(self.j['insignias'])}/{len(C.INSIGNIAS)})", (664, 186), 18,
                G.TEXTO, True)
        for k, (nom, desc) in enumerate(C.INSIGNIAS):
            col, fila = k % 3, k // 3
            x = 664 + col * 194
            y = 216 + fila * 86
            tiene = nom in self.j["insignias"]
            r = pygame.Rect(x, y, 186, 78)
            pygame.draw.rect(s, (255, 248, 226) if tiene else G.PANEL_2, r, border_radius=12)
            G.medalla(s, (x + 32, y + 38), 50, C.ESTILO_INSIGNIA[nom], bloqueada=not tiene)
            G.parrafo(s, nom, (x + 62, y + 14), 118, 14, G.TEXTO if tiene else G.GRIS, True, interlineado=1.05)
        self.dibujar_botones(s)


# ------------------------------------------------------------
# Acta de conformación del grupo (3 o 4 jugadores)
# ------------------------------------------------------------

class EscenaGrupo(Escena):
    def __init__(self, juego):
        super().__init__(juego)
        self.roles = L.roles_grupo(juego.partida.jugadores)
        self.b = Boton((990, 600, 250, 54), "Ver podio", flecha="der", pulso=True)
        self.botones = [self.b]
        self.nav = Navegador(self.botones)
        self.nav.poner(0)
        self.confeti = G.Confeti()
        self.confeti.lanzar(100)
        juego.audio.play("victoria")

    def evento(self, ev):
        if self.nav.evento(ev):
            self.juego.audio.play("clic")
            orden, empatados = L.ordenar_podio(self.juego.partida.jugadores)
            self.juego.mostrar_podio(orden, orden[0] if len(empatados) == 1 else None)

    def actualizar(self, dt):
        super().actualizar(dt)
        self.confeti.actualizar(dt)

    def tarjeta(self, s, r, rol, j, razon):
        info = C.ROLES_GRUPO[rol]
        color = info["emblema"][1]
        G.panel(s, r)
        pygame.draw.rect(s, color, (r.x, r.y, r.w, 8), border_top_left_radius=18, border_top_right_radius=18)
        G.emblema(s, (r.x + 80, r.centery + 4), 110, info["emblema"], "blason", info["rango"])
        G.texto(s, info["nombre"].upper(), (r.x + 150, r.y + 22), 15, color, True)
        pygame.draw.circle(s, j["color"], (r.x + 168, r.y + 70), 18)
        G.texto(s, j["nombre"][0].upper(), (r.x + 168, r.y + 70), 17, G.BLANCO, True, "center")
        G.texto(s, j["nombre"][:14], (r.x + 194, r.y + 56), 26, G.TEXTO, True)
        y = G.parrafo(s, info["desc"], (r.x + 150, r.y + 96), r.w - 166, 15, G.TEXTO_SUAVE, interlineado=1.1)
        G.parrafo(s, razon, (r.x + 150, y + 6), r.w - 166, 15, G.TEXTO, interlineado=1.15)

    def dibujar(self, s):
        G.fondo(s)
        G.texto(s, "ACTA DE CONFORMACIÓN DEL GRUPO", (640, 22), 30, G.BLANCO, True, "midtop")
        G.texto(s, "Día 30 · Los roles se asignan según lo que cada jugador demostró en las 7 misiones.",
                (640, 62), 17, G.TEXTO_CLARO, False, "midtop")
        n = len(self.roles)
        for k, (rol, j, razon) in enumerate(self.roles):
            if n == 3:
                pos = [(220, 100), (660, 100), (440, 336)][k]
            else:
                pos = [(220, 100), (660, 100), (220, 336), (660, 336)][k]
            self.tarjeta(s, pygame.Rect(pos[0], pos[1], 400, 220), rol, j, razon)
        G.texto(s, "Firmado: Prof. Ramfis", (110, 616), 17, G.TEXTO_CLARO, True)
        self.dibujar_botones(s)
        self.confeti.dibujar(s)


# ------------------------------------------------------------
# Cambio de turno (multijugador)
# ------------------------------------------------------------

class EscenaTurno(Escena):
    pausable = True

    def __init__(self, juego):
        super().__init__(juego)
        p = juego.partida
        self.j = p.jugador()
        self.m = C.MISIONES[p.mision_idx]
        self.num = p.mision_idx + 1
        self.b = Boton((540, 474, 200, 56), "¡Estoy listo!", flecha="der", pulso=True)
        self.botones = [self.b]

    def evento(self, ev):
        if (ev.tipo == "clic" and self.b.clic(ev.pos)) or es_tecla(ev, pygame.K_RETURN, pygame.K_SPACE, pygame.K_KP_ENTER):
            self.juego.audio.play("clic")
            self.juego.cambiar(EscenaMision(self.juego))

    def dibujar(self, s):
        G.fondo(s)
        G.panel(s, (340, 120, 600, 450))
        pygame.draw.circle(s, self.j["color"], (640, 212), 58)
        G.texto(s, self.j["nombre"][0].upper(), (640, 212), 56, G.BLANCO, True, "center")
        G.texto(s, f"Turno de {self.j['nombre']}", (640, 290), 36, G.TEXTO, True, "midtop")
        G.texto(s, f"Misión {self.num} de 7  ·  {self.m['habito']}", (640, 344), 19, G.TEXTO_SUAVE, False, "midtop")
        G.texto(s, f"Pasa la computadora a {self.j['nombre']}.", (640, 390), 19, G.PRIMARIO, True, "midtop")
        G.texto(s, f"{self.j['puntos']} puntos  ·  {C.MADUREZ[L.madurez(self.j)][0]}  ·  confianza "
                   f"{L.confianza_promedio(self.j)}", (640, 422), 17, G.TEXTO_SUAVE, False, "midtop")
        self.dibujar_botones(s)
        ayuda(s, "ENTER o clic para empezar   ·   ESC pausa")


class EscenaInfo(Escena):
    """Base con botón Volver y tecla ESC."""

    def __init__(self, juego):
        super().__init__(juego)
        self.b_volver = Boton((60, 640, 200, 54), "Volver", estilo="claro", flecha="izq")
        self.botones = [self.b_volver]

    def volver(self):
        self.juego.audio.play("clic")
        self.juego.cambiar(EscenaMenu(self.juego))

    def evento(self, ev):
        if es_tecla(ev, pygame.K_ESCAPE, pygame.K_BACKSPACE) or (ev.tipo == "clic" and self.b_volver.clic(ev.pos)):
            self.volver()


# ------------------------------------------------------------
# Podio final (multijugador)
# ------------------------------------------------------------

class EscenaPodio(Escena):
    def __init__(self, juego, orden, ganador):
        super().__init__(juego)
        self.orden = orden
        self.ganador = ganador
        self.b_menu = Boton((80, 610, 230, 54), "Menú principal", estilo="claro", flecha="izq")
        self.b_otra = Boton((970, 610, 230, 54), "Jugar otra vez", flecha="der", pulso=True)
        self.botones = [self.b_menu, self.b_otra]
        self.nav = Navegador(self.botones, horizontal=True)
        self.nav.poner(1)
        self.confeti = G.Confeti()
        self.confeti.lanzar(180)
        juego.audio.play("victoria")

    def evento(self, ev):
        b = self.nav.evento(ev)
        if b is self.b_menu or es_tecla(ev, pygame.K_ESCAPE):
            self.juego.cambiar(EscenaMenu(self.juego))
        elif b is self.b_otra:
            self.juego.cambiar(EscenaJugadores(self.juego))

    def actualizar(self, dt):
        super().actualizar(dt)
        self.confeti.actualizar(dt)
        if int(self.t) % 4 == 3 and len(self.confeti.p) < 30:
            self.confeti.lanzar(60)

    def dibujar(self, s):
        G.fondo(s)
        G.texto(s, "PODIO FINAL", (640, 66), 40, G.BLANCO, True, "midtop")
        if self.ganador:
            G.texto(s, f"¡{self.ganador['nombre']} es quien mejor lideró a su equipo!", (640, 118), 22,
                    G.ACENTO, True, "midtop")
        else:
            G.texto(s, "¡Empate! Lideraron igual de bien.", (640, 118), 22, G.ACENTO, True, "midtop")
        G.texto(s, "Gana quien domina más hábitos; si empatan, quien tiene más puntos.", (640, 152), 16,
                G.TEXTO_CLARO, False, "midtop")
        lugares = [(640, 190, G.ACENTO), (380, 130, (190, 196, 210)), (900, 95, (205, 140, 90))]
        for k, j in enumerate(self.orden[:3]):
            x, h, col = lugares[k]
            base = 580
            r = pygame.Rect(x - 110, base - h, 220, h)
            pygame.draw.rect(s, col, r, border_top_left_radius=14, border_top_right_radius=14)
            G.texto(s, str(k + 1), (x, r.y + 10), 44, G.BLANCO, True, "midtop")
            G.texto(s, f"{L.dominados(j)}/7 hábitos", (x, r.y + 62), 17, G.BLANCO, True, "midtop")
            G.texto(s, f"{j['puntos']} pts", (x, r.y + 84), 16, G.BLANCO, False, "midtop")
            cy = r.y - 96 + int(math.sin(self.t * 2 + k) * 4)
            pygame.draw.circle(s, G.BLANCO, (x, cy), 48)
            pygame.draw.circle(s, j["color"], (x, cy), 43)
            G.texto(s, j["nombre"][0].upper(), (x, cy), 44, G.BLANCO, True, "center")
            G.texto(s, j["nombre"], (x, cy + 54), 20, G.BLANCO, True, "midtop")
            if k == 0 and self.ganador:
                G.icono(s, "liderazgo", (x, cy - 70), 48, G.ACENTO)
        if len(self.orden) > 3:
            j = self.orden[3]
            G.texto(s, f"4.º lugar: {j['nombre']} ({L.dominados(j)}/7 hábitos, {j['puntos']} pts)", (640, 588), 18,
                    G.TEXTO_CLARO, True, "midtop")
        self.dibujar_botones(s)
        self.confeti.dibujar(s)


# ------------------------------------------------------------
# Cómo jugar (6 páginas de consulta, con voz opcional)
# ------------------------------------------------------------

class EscenaComoJugar(EscenaInfo):
    PAGINAS = [
        ("La historia", "El profesor Ramfis deja un proyecto final con 30 días de plazo. Tú eres el líder del "
                        "equipo de Carlos, Sofía, Diego y Ana. Tus decisiones mostrarán qué hábitos de Covey "
                        "dominas y qué tipo de líder eres."),
        ("Las situaciones", "Hay 7 misiones, una por hábito, con 3 situaciones cada una. En cada situación eliges "
                            "qué responder: con el ratón, con ↑ ↓ y ENTER, o con las teclas 1 a 3. Enseguida ves "
                            "si fue efectiva y por qué. Cada partida trae situaciones distintas."),
        ("Confianza del equipo", "Cada compañero tiene una cuenta bancaria emocional. Las decisiones efectivas "
                                 "son depósitos de confianza y las malas, retiros. Bajo cada personaje ves cómo va "
                                 "tu relación con él."),
        ("Imprevistos y retos", "Después de algunas misiones pasa algo inesperado. Lo que decidiste al inicio "
                                "puede ayudarte o complicarte. Luego eliges cómo responder. En las misiones 1 y 3 "
                                "hay un mini-reto para practicar el hábito."),
        ("Hábitos y madurez", "Cada decisión efectiva es una estrella. Con 2 de 3 dominas el hábito y ganas su "
                              "medalla. Si dominas los hábitos 1 a 3 logras la victoria privada (Independiente) y "
                              "con los hábitos 4 a 6, la victoria pública (Interdependiente)."),
        ("Cómo se gana", f"Cumples la misión si dominas al menos {C.HABITOS_PARA_CUMPLIR} de los 7 hábitos. Al "
                         "final descubres tu estilo de líder y, si juegan 3 o 4, se forma el grupo con roles: "
                         "líder, sublíder, coordinador y comunicador. En Líder y Líder Experto hay reloj de arena."),
    ]

    def __init__(self, juego):
        super().__init__(juego)
        self.pag = 0
        self.r_voz = None
        self.voz_iniciada = False
        self.b_ant = Boton((720, 640, 200, 54), "Anterior", estilo="claro", flecha="izq")
        self.b_sig = Boton((1000, 640, 220, 54), "Siguiente", flecha="der", pulso=True)
        self.botones += [self.b_ant, self.b_sig]

    def mover(self, d):
        nueva = self.pag + d
        if nueva >= len(self.PAGINAS):
            self.volver()
        elif nueva >= 0:
            self.pag = nueva
            self.juego.audio.play("clic")
            self.juego.audio.hablar(f"como_jugar_{self.pag + 1}")

    def evento(self, ev):
        if ev.tipo == "clic" and self.r_voz and self.r_voz.collidepoint(ev.pos):
            self.juego.audio.hablar(f"como_jugar_{self.pag + 1}")
            return
        if es_tecla(ev, pygame.K_r):
            self.juego.audio.hablar(f"como_jugar_{self.pag + 1}")
            return
        super().evento(ev)
        if (ev.tipo == "clic" and self.b_sig.clic(ev.pos)) or es_tecla(ev, pygame.K_RIGHT, pygame.K_RETURN, pygame.K_SPACE):
            self.mover(1)
        elif (ev.tipo == "clic" and self.b_ant.clic(ev.pos)) or es_tecla(ev, pygame.K_LEFT):
            self.mover(-1)

    def actualizar(self, dt):
        super().actualizar(dt)
        if not self.voz_iniciada and self.t > 0.3:
            self.voz_iniciada = True
            self.juego.audio.hablar("como_jugar_1")
        self.b_ant.activo = self.pag > 0
        self.b_sig.txt = "Entendido" if self.pag == len(self.PAGINAS) - 1 else "Siguiente"

    def ilustracion(self, s, r):
        cx, cy = r.center
        p = self.pag
        if p == 0:
            G.lugar(s, r, "aula", 16)
            G.personaje(s, r.x + 90, r.bottom - 30, 1.0, C.PERSONAJES["ramfis"], "feliz", self.t)
            for k, pid in enumerate(C.EQUIPO):
                G.personaje(s, r.x + 190 + k * 76, r.bottom - 24, 0.6, C.PERSONAJES[pid], "feliz", self.t)
            G.calendario(s, (r.right - 110, r.y + 20, 88, 96), 30)
        elif p == 1:
            for k in range(3):
                b = pygame.Rect(r.x + 50, r.y + 110 + k * 90, r.w - 80, 66)
                activo = k == int(self.t) % 3
                pygame.draw.polygon(s, G.BLANCO, [(b.x + 2, b.centery - 10), (b.x - 16, b.centery), (b.x + 2, b.centery + 10)])
                pygame.draw.rect(s, (230, 240, 255) if activo else G.BLANCO, b, border_radius=12)
                pygame.draw.rect(s, G.PRIMARIO if activo else G.LINEA, b, 3 if activo else 2, border_radius=12)
                pygame.draw.circle(s, G.PRIMARIO, (b.x + 32, b.centery), 17)
                G.texto(s, str(k + 1), (b.x + 32, b.centery), 16, G.BLANCO, True, "center")
                pygame.draw.rect(s, G.LINEA, (b.x + 64, b.centery - 6, b.w - 124, 12), border_radius=6)
            G.texto(s, "7 misiones × 3 situaciones", (cx, r.y + 50), 21, G.TEXTO, True, "midtop")
        elif p == 2:
            for k, pid in enumerate(C.EQUIPO):
                x = r.x + 70 + k * 106
                G.personaje(s, x, r.y + 250, 0.72, C.PERSONAJES[pid], "feliz" if k % 2 == 0 else "neutral", self.t)
                v = 50 + int(30 * math.sin(self.t + k))
                G.icono(s, "corazon", (x, r.y + 280), 26, color_confianza(v))
                G.barra(s, (x - 40, r.y + 302, 80, 10), v, color_confianza(v))
            G.pastilla(s, "+6 depósito", (r.x + 60, r.y + 360), G.EXITO, 17)
            G.pastilla(s, "-6 retiro", (r.x + 250, r.y + 360), G.PELIGRO, 17)
        elif p == 3:
            G.lugar(s, pygame.Rect(r.x + 20, r.y + 20, r.w - 40, 220), "laboratorio", 12)
            G.personaje(s, cx, r.y + 232, 0.8, C.PERSONAJES["sofia"], "preocupado", self.t)
            G.pastilla(s, "¡Imprevisto!", (cx, r.y + 30), G.PELIGRO, 17, ancla="midtop")
            G.texto(s, "Mini-reto: los cuatro cuadrantes", (cx, r.y + 262), 17, G.TEXTO, True, "midtop")
            for k in range(4):
                q = pygame.Rect(r.x + 80 + (k % 2) * 155, r.y + 292 + (k // 2) * 66, 145, 58)
                pygame.draw.rect(s, G.aclarar(G.MORADO, 0.8 if k == 1 else 0.92), q, border_radius=10)
                G.texto(s, ["I", "II", "III", "IV"][k], q.center, 22, G.MORADO, True, "center")
        elif p == 4:
            n = int(self.t * 1.5) % 4
            estrellas_grandes(s, (cx, r.y + 90), n, tam=34)
            G.medalla(s, (cx, r.y + 200), 110, C.ESTILO_INSIGNIA["Escucha Activa"], bloqueada=n < 2)
            for k, (nom, _) in enumerate(C.MADUREZ):
                y = r.y + 300 + k * 44
                pygame.draw.circle(s, G.MORADO, (r.x + 70, y + 12), 12)
                G.texto(s, str(k + 1), (r.x + 70, y + 12), 14, G.BLANCO, True, "center")
                G.texto(s, nom, (r.x + 94, y + 2), 19, G.TEXTO, True)
        else:
            G.icono(s, "trofeo", (cx, cy - 90), 110, G.ACENTO)
            G.texto(s, f"{C.HABITOS_PARA_CUMPLIR} de 7", (cx, cy + 0), 44, G.TEXTO, True, "midtop")
            G.texto(s, "hábitos dominados", (cx, cy + 54), 22, G.TEXTO_SUAVE, True, "midtop")
            for k, (rid, info) in enumerate(list(C.ROLES_GRUPO.items())[:4]):
                G.emblema(s, (r.x + 70 + k * 107, r.bottom - 60), 64, info["emblema"], "blason", info["rango"])

    def dibujar(self, s):
        G.fondo(s)
        G.texto(s, "CÓMO JUGAR", (640, 26), 18, G.ACENTO, True, "midtop")
        G.panel(s, (60, 64, 1160, 556))
        r = pygame.Rect(90, 94, 470, 496)
        pygame.draw.rect(s, G.PANEL_2, r, border_radius=16)
        self.ilustracion(s, r)
        titulo, cuerpo = self.PAGINAS[self.pag]
        G.texto(s, f"{self.pag + 1} / {len(self.PAGINAS)}", (600, 104), 16, G.TEXTO_SUAVE, True)
        self.r_voz = boton_voz(s, self.juego, (1170, 112), f"como_jugar_{self.pag + 1}", self.t)
        if self.r_voz:
            G.texto(s, "Escuchar (R)", (1144, 112), 14, G.TEXTO_SUAVE, True, "midright")
        G.texto(s, titulo, (600, 130), 36, G.TEXTO, True)
        G.parrafo(s, cuerpo, (600, 196), 590, 23, G.TEXTO, interlineado=1.45)
        for i in range(len(self.PAGINAS)):
            col = G.ACENTO if i == self.pag else (90, 106, 140)
            pygame.draw.circle(s, col, (520 + i * 24, 667), 7 if i == self.pag else 5)
        self.dibujar_botones(s)


# ------------------------------------------------------------
# Mapa: el camino de madurez de Covey (voz al pasar el cursor)
# ------------------------------------------------------------

class EscenaMapa(EscenaInfo):
    # orden del camino: etiqueta, misión 1-3, etiqueta, misión 4-6, etiqueta
    CAMINO = [("etq", 0), ("m", 0), ("m", 1), ("m", 2), ("etq", 1), ("m", 3), ("m", 4), ("m", 5), ("etq", 2)]

    def __init__(self, juego):
        super().__init__(juego)
        self.sobre = None
        self.rects = {}
        x = 26
        for k, (tipo, v) in enumerate(self.CAMINO):
            w = 124 if tipo == "m" else 140
            y = 500 - k * 30
            self.rects[(tipo, v)] = pygame.Rect(x, y, w, 128 if tipo == "m" else 96)
            x += w + 8
        self.rects[("m", 6)] = pygame.Rect(40, 92, 440, 112)
        self.con_voz = any(juego.audio.hay_voz(f"mision_{i + 1}") for i in range(7))

    def evento(self, ev):
        if ev.tipo in ("mover", "clic"):
            actual = next((v for (t, v), r in self.rects.items() if t == "m" and r.collidepoint(ev.pos)), None)
            if actual is not None and (actual != self.sobre or ev.tipo == "clic"):
                self.juego.audio.hablar(f"mision_{actual + 1}")
            self.sobre = actual
        super().evento(ev)

    def tarjeta_mision(self, s, i, r):
        m = C.MISIONES[i]
        G.panel(s, r)
        if i == self.sobre:
            pygame.draw.rect(s, G.ACENTO, r.inflate(8, 8), 4, border_radius=22)
        G.medalla(s, (r.centerx, r.y + 40), 52, C.ESTILO_INSIGNIA[C.INSIGNIA_HABITO[i]])
        pygame.draw.circle(s, G.PRIMARIO, (r.x + 20, r.y + 20), 14)
        G.texto(s, str(i + 1), (r.x + 20, r.y + 20), 15, G.BLANCO, True, "center")
        G.parrafo(s, m["habito"].split(": ", 1)[1], (r.x + 8, r.y + 74), r.w - 16, 14, G.TEXTO, True, 1.05,
                  centrado=True)
        if self.juego.audio.hay_voz(f"mision_{i + 1}"):
            activo = self.juego.audio.hablando(f"mision_{i + 1}")
            tipo = "altavoz_on" if activo and int(self.t * 3) % 2 == 0 else "altavoz"
            G.icono(s, tipo, (r.right - 18, r.y + 18), 16, G.PRIMARIO if activo else G.GRIS)

    def dibujar(self, s):
        G.fondo(s)
        G.texto(s, "EL CAMINO DEL LÍDER", (640, 18), 32, G.BLANCO, True, "midtop")
        G.texto(s, "El continuo de madurez de Covey: de depender de otros a lograr más con ellos", (640, 58), 17,
                G.TEXTO_CLARO, False, "midtop")
        # conectores
        pts = [self.rects[c].center for c in self.CAMINO]
        for a, b in zip(pts, pts[1:]):
            pygame.draw.line(s, (90, 112, 160), a, b, 6)
        for k, (tipo, v) in enumerate(self.CAMINO):
            r = self.rects[(tipo, v)]
            if tipo == "etq":
                col = [G.GRIS, G.PRIMARIO, G.MORADO][v]
                G.panel(s, r, col, 16)
                G.texto(s, C.MADUREZ[v][0], (r.centerx, r.y + 26), 15, G.BLANCO, True, "midtop")
                G.texto(s, ["Inicio", "Victoria privada", "Victoria pública"][v], (r.centerx, r.bottom - 26), 12,
                        G.aclarar(col, 0.75), True, "midtop")
            else:
                self.tarjeta_mision(s, v, r)
        for nombre, (a, b) in [("VICTORIA PRIVADA · hábitos 1-3", (1, 3)), ("VICTORIA PÚBLICA · hábitos 4-6", (5, 7))]:
            r1, r2 = self.rects[self.CAMINO[a]], self.rects[self.CAMINO[b]]
            G.texto(s, nombre, ((r1.centerx + r2.centerx) // 2, r2.y - 30), 15, G.ACENTO, True, "midtop")
        # misión 7: la renovación rodea todo el camino
        r7 = self.rects[("m", 6)]
        G.panel(s, r7, (240, 248, 232))
        if self.sobre == 6:
            pygame.draw.rect(s, G.ACENTO, r7.inflate(8, 8), 4, border_radius=22)
        G.medalla(s, (r7.x + 56, r7.centery), 70, C.ESTILO_INSIGNIA[C.INSIGNIA_HABITO[6]])
        G.texto(s, "7  ·  Afilar la sierra (Renovación)", (r7.x + 104, r7.y + 18), 18, G.TEXTO, True)
        G.parrafo(s, "Rodea todo el camino: sin renovarse, ningún hábito se sostiene.", (r7.x + 104, r7.y + 48),
                  320, 15, G.TEXTO_SUAVE)
        # detalle de la misión señalada
        info = pygame.Rect(560, 90, 690, 128)
        G.panel(s, info)
        if self.sobre is None:
            G.texto(s, "Pasa el cursor sobre una misión para ver" + (" y escuchar" if self.con_voz else "") +
                    " de qué trata.", (info.centerx, info.centery), 17, G.TEXTO_SUAVE, True, "center")
        else:
            m = C.MISIONES[self.sobre]
            G.texto(s, m["habito"], (info.x + 20, info.y + 14), 20, G.TEXTO, True)
            G.texto(s, f"Días {m['dias'][0]}–{m['dias'][1]}  ·  Medalla: {C.INSIGNIA_HABITO[self.sobre]}",
                    (info.x + 20, info.y + 44), 15, G.PRIMARIO, True)
            G.parrafo(s, m["leccion"], (info.x + 20, info.y + 66), 650, 14, G.TEXTO_SUAVE, interlineado=1.15)
        self.dibujar_botones(s)


# ------------------------------------------------------------
# Álbum de medallas (se guarda entre partidas)
# ------------------------------------------------------------

class EscenaMedallas(EscenaInfo):
    def __init__(self, juego):
        super().__init__(juego)
        self.album = L.cargar_json(RUTA_MEDALLAS, [])

    def dibujar(self, s):
        G.fondo(s)
        G.texto(s, "ÁLBUM DE MEDALLAS", (640, 18), 32, G.BLANCO, True, "midtop")
        tiene = sum(1 for n, _ in C.INSIGNIAS if n in self.album)
        G.texto(s, f"{tiene} de {len(C.INSIGNIAS)} desbloqueadas · se guardan entre partidas", (640, 58), 17,
                G.TEXTO_CLARO, False, "midtop")
        for k, (nom, desc) in enumerate(C.INSIGNIAS):
            col, fila = k % 4, k // 4
            r = pygame.Rect(60 + col * 294, 96 + fila * 178, 280, 166)
            ok = nom in self.album
            G.panel(s, r, G.PANEL if ok else (228, 232, 240))
            G.medalla(s, (r.centerx, r.y + 56), 86, C.ESTILO_INSIGNIA[nom], bloqueada=not ok)
            G.texto(s, nom, (r.centerx, r.y + 104), 17, G.TEXTO if ok else G.TEXTO_SUAVE, True, "midtop")
            G.parrafo(s, desc, (r.x + 14, r.y + 128), r.w - 28, 14, G.TEXTO_SUAVE, centrado=True)
        self.dibujar_botones(s)


# ------------------------------------------------------------
# Récords
# ------------------------------------------------------------

class EscenaRecords(EscenaInfo):
    def __init__(self, juego):
        super().__init__(juego)
        self.records = L.cargar_records(RUTA_RECORDS)
        self.b_limpiar = Boton((900, 640, 300, 54), "Limpiar registros", G.PELIGRO, "claro", icono="x")
        self.b_limpiar.activo = bool(self.records)
        self.b_no = Boton((450, 400, 170, 54), "Cancelar", estilo="claro", flecha="izq")
        self.b_si = Boton((660, 400, 170, 54), "Sí, borrar", G.PELIGRO)
        self.botones.append(self.b_limpiar)
        self.confirmando = False
        self.nav_conf = Navegador([self.b_no, self.b_si], horizontal=True)
        self.mensaje = None
        self.t_mensaje = 0.0

    def evento(self, ev):
        if self.confirmando:
            b = self.nav_conf.evento(ev)
            if b is self.b_si:
                ok = L.borrar_records(RUTA_RECORDS)
                self.records = [] if ok else self.records
                self.b_limpiar.activo = bool(self.records)
                self.mensaje = "Registros borrados." if ok else "No se pudo borrar el archivo."
                self.t_mensaje = self.t
                self.juego.audio.play("error" if not ok else "clic")
                self.confirmando = False
            elif b is self.b_no or es_tecla(ev, pygame.K_ESCAPE):
                self.juego.audio.play("clic")
                self.confirmando = False
            return
        if ev.tipo == "clic" and self.b_limpiar.clic(ev.pos) or es_tecla(ev, pygame.K_DELETE) and self.records:
            self.juego.audio.play("clic")
            self.confirmando = True
            self.nav_conf.poner(0)
            return
        super().evento(ev)

    def actualizar(self, dt):
        super().actualizar(dt)
        if self.confirmando:
            for b in (self.b_no, self.b_si):
                b.actualizar(dt, self.juego.mouse)

    def dibujar(self, s):
        G.fondo(s)
        G.texto(s, "TABLA DE RÉCORDS", (640, 22), 34, G.BLANCO, True, "midtop")
        G.panel(s, (140, 80, 1000, 530))
        cols = [(174, "#"), (210, "Jugador"), (390, "Hábitos"), (490, "Puntos"), (590, "Confianza"),
                (710, "Dificultad"), (850, "Resultado"), (1040, "Fecha")]
        for x, txt in cols:
            G.texto(s, txt, (x, 100), 16, G.TEXTO_SUAVE, True)
        pygame.draw.line(s, G.LINEA, (160, 128), (1120, 128), 2)
        if not self.records:
            G.texto(s, "Todavía no hay récords. ¡Juega una partida y sé el primero!", (640, 320), 20,
                    G.TEXTO_SUAVE, True, "center")
        for k, rec in enumerate(self.records[:10]):
            y = 140 + k * 46
            if k % 2 == 0:
                pygame.draw.rect(s, G.PANEL_2, (156, y - 6, 968, 42), border_radius=8)
            if k < 3:
                G.icono(s, "medalla", (180, y + 14), 24, [G.ACENTO, (180, 186, 200), (205, 140, 90)][k])
            else:
                G.texto(s, str(k + 1), (180, y + 4), 17, G.TEXTO, True, "midtop")
            G.texto(s, limpiar_texto(rec.get("nombre", ""))[:14], (210, y + 4), 18, G.TEXTO, True)
            G.texto(s, f"{rec['habitos']}/7" if "habitos" in rec else "—", (390, y + 4), 18, G.TEXTO, True)
            G.texto(s, str(rec.get("puntos", 0)), (490, y + 4), 18, G.TEXTO, True)
            G.texto(s, str(rec.get("confianza", "—")), (590, y + 4), 18, G.TEXTO, True)
            G.texto(s, limpiar_texto(rec.get("dificultad", "")), (710, y + 5), 16, G.TEXTO)
            rango = limpiar_texto(rec.get("rango", ""))
            if rango.isupper():
                rango = rango.capitalize()
            G.texto(s, rango.replace("Equipo ", "")[:22], (850, y + 5), 16, G.TEXTO)
            G.texto(s, rec.get("fecha", ""), (1040, y + 5), 15, G.TEXTO_SUAVE)
        self.dibujar_botones(s)
        if self.mensaje and self.t - self.t_mensaje < 2.5:
            G.pastilla(s, self.mensaje, (640, 652), G.EXITO if "borrados" in self.mensaje else G.PELIGRO,
                       16, ancla="midtop")
        if self.confirmando:
            s.blit(G.capa((8, 12, 24, 180)), (0, 0))
            G.panel(s, (400, 220, 480, 260))
            G.icono(s, "alerta", (640, 268), 44, G.PELIGRO)
            G.texto(s, "¿Borrar todos los récords?", (640, 300), 26, G.TEXTO, True, "midtop")
            G.texto(s, "Esta acción no se puede deshacer.", (640, 340), 17, G.TEXTO_SUAVE, False, "midtop")
            self.b_no.dibujar(s, self.t)
            self.b_si.dibujar(s, self.t)


# ------------------------------------------------------------
# Opciones
# ------------------------------------------------------------

class EscenaOpciones(EscenaInfo):
    FILAS = [("velocidad", "Velocidad del texto", "lista"), ("subtitulos", "Subtítulos de la voz", "si_no"),
             ("tutorial", "Tutorial en la primera situación", "si_no"), ("musica", "Volumen de la música", "nivel"),
             ("efectos", "Volumen de los efectos", "nivel"), ("voz", "Volumen de la voz", "nivel")]

    def __init__(self, juego):
        super().__init__(juego)
        self.fila = 0
        self.flechas = []
        for k in range(len(self.FILAS)):
            y = 150 + k * 70
            self.flechas.append((pygame.Rect(700, y, 52, 52), pygame.Rect(1000, y, 52, 52)))

    def valor_texto(self, clave, tipo):
        v = self.juego.opciones[clave]
        if tipo == "lista":
            return VELOCIDADES[v][0]
        if tipo == "si_no":
            return "Sí" if v else "No"
        return f"{v * 10} %"

    def cambiar(self, k, d):
        clave, _, tipo = self.FILAS[k]
        op = self.juego.opciones
        if tipo == "lista":
            op[clave] = max(0, min(len(VELOCIDADES) - 1, op[clave] + d))
        elif tipo == "si_no":
            op[clave] = not op[clave]
        else:
            op[clave] = max(0, min(10, op[clave] + d))
        self.juego.aplicar_opciones(guardar=True)
        self.juego.audio.play("clic")
        if clave == "voz":
            self.juego.audio.hablar("mision_1")

    def evento(self, ev):
        if ev.tipo == "clic":
            for k, (a, b) in enumerate(self.flechas):
                if a.collidepoint(ev.pos):
                    self.fila = k
                    self.cambiar(k, -1)
                elif b.collidepoint(ev.pos):
                    self.fila = k
                    self.cambiar(k, 1)
        elif ev.tipo == "mover":
            for k in range(len(self.FILAS)):
                if pygame.Rect(200, 146 + k * 70, 880, 60).collidepoint(ev.pos):
                    self.fila = k
        elif es_tecla(ev, pygame.K_DOWN):
            self.fila = (self.fila + 1) % len(self.FILAS)
        elif es_tecla(ev, pygame.K_UP):
            self.fila = (self.fila - 1) % len(self.FILAS)
        elif es_tecla(ev, pygame.K_LEFT):
            self.cambiar(self.fila, -1)
        elif es_tecla(ev, pygame.K_RIGHT, pygame.K_RETURN, pygame.K_SPACE):
            self.cambiar(self.fila, 1)
        super().evento(ev)

    def dibujar(self, s):
        G.fondo(s)
        G.texto(s, "OPCIONES", (640, 30), 34, G.BLANCO, True, "midtop")
        G.panel(s, (180, 110, 920, 480))
        for k, (clave, nombre, tipo) in enumerate(self.FILAS):
            y = 150 + k * 70
            fila = pygame.Rect(200, y - 4, 880, 60)
            if k == self.fila:
                pygame.draw.rect(s, (255, 248, 226), fila, border_radius=12)
                G.flecha(s, (224, y + 26), 18, G.ACENTO, "der")
            G.texto(s, nombre, (250, y + 14), 20, G.TEXTO, True)
            a, b = self.flechas[k]
            for r, d in ((a, "izq"), (b, "der")):
                sobre = r.collidepoint(self.juego.mouse)
                pygame.draw.rect(s, G.aclarar(G.PRIMARIO, 0.8 if sobre else 0.9), r, border_radius=12)
                G.flecha(s, r.center, 22, G.PRIMARIO, d)
            G.texto(s, self.valor_texto(clave, tipo), (876, y + 26), 20, G.TEXTO, True, "center")
            if tipo == "nivel":
                G.barra(s, (786, y + 42, 180, 8), self.juego.opciones[clave], G.PRIMARIO, 10)
        self.dibujar_botones(s)
        ayuda(s, "↑ ↓ elegir   ·   ← → cambiar   ·   ESC volver", 712)


class EscenaCreditos(EscenaInfo):
    LINEAS = [
        ("Diseño, programación, ilustraciones y audio", "Jesús Jacinto Fabián"),
        ("Curso", "Sistemas Colaborativos  ·  Dr. Ramfis Miguelena"),
        ("Institución", "Universidad Tecnológica de Panamá  ·  FISC  ·  Lic. en Ciberseguridad"),
        ("Contenido educativo", "Basado en «Los 7 hábitos de la gente altamente efectiva» de Stephen R. Covey"),
        ("Ilustraciones y escenarios", "Personajes, lugares, íconos y medallas dibujados con código (Pygame)"),
        ("Logotipo", "Ícono M7 proporcionado por el autor"),
        ("Música y efectos", "Compuestos y sintetizados con código en audio.py (obra original)"),
        ("Tecnologías", "Python 3  ·  Pygame (licencia LGPL)  ·  fuente DejaVu Sans (licencia libre)"),
        ("Versión", f"{VERSION}  ·  II Semestre 2026"),
    ]

    def dibujar(self, s):
        G.fondo(s)
        G.texto(s, "CRÉDITOS", (640, 22), 34, G.BLANCO, True, "midtop")
        G.panel(s, (160, 80, 960, 530))
        G.texto(s, "M7: EL DESAFÍO DEL EQUIPO", (640, 104), 26, G.PRIMARIO, True, "midtop")
        for k, (a, b) in enumerate(self.LINEAS):
            y = 152 + k * 49
            G.texto(s, a, (200, y), 15, G.TEXTO_SUAVE, True)
            G.texto(s, b, (200, y + 19), 19, G.TEXTO)
        self.dibujar_botones(s)


# ============================================================
# CONTROLADOR PRINCIPAL
# ============================================================

class Partida:
    def __init__(self, jugadores, config, tutorial=True):
        self.jugadores = jugadores
        self.config = config
        self.mision_idx = 0
        self.jugador_idx = 0
        self.seleccion = L.elegir_situaciones()     # las mismas situaciones para todos los jugadores
        self.tutorial_pendiente = tutorial

    def jugador(self):
        return self.jugadores[self.jugador_idx]


class Juego:
    def __init__(self):
        pygame.mixer.pre_init(44100, -16, 2, 512)
        pygame.init()
        pygame.display.set_caption("M7: El Desafío del Equipo")
        try:
            self.logo = pygame.image.load(os.path.join(CARPETA, "icono.png"))
        except (pygame.error, FileNotFoundError):
            self.logo = None
        if self.logo:
            pygame.display.set_icon(pygame.transform.smoothscale(self.logo, (64, 64)))
        self.ventana = pygame.display.set_mode((ANCHO, ALTO), pygame.RESIZABLE)
        if self.logo:
            self.logo = self.logo.convert_alpha()
            self.logo_menu = pygame.transform.smoothscale(self.logo, (140, 140))
        self.base = pygame.Surface((ANCHO, ALTO))
        self.velo = pygame.Surface((ANCHO, ALTO))
        self.velo.fill((10, 16, 30))
        self.reloj = pygame.time.Clock()
        self.audio = Audio(os.path.join(CARPETA, "sonidos"), CARPETA_VOZ)
        self.opciones = dict(OPCIONES_DEFECTO)
        self.opciones.update({k: v for k, v in L.cargar_json(RUTA_OPCIONES, {}).items() if k in OPCIONES_DEFECTO})
        self.aplicar_opciones()
        self.mouse = (0, 0)
        self.escala, self.offset = 1.0, (0, 0)
        self.corriendo = True
        self.pantalla_completa = False
        self.partida = None
        self.pausa = False
        self.toasts = []
        self.toast_actual = None
        self.medallas_cola = []
        self.medalla_actual = None
        self.fade = 1.0
        self.b_pausa_seguir = Boton((490, 330, 300, 56), "Continuar", flecha="der", pulso=True)
        self.b_pausa_menu = Boton((490, 404, 300, 56), "Salir al menú", G.PELIGRO, "claro", icono="salir")
        self.nav_pausa = Navegador([self.b_pausa_seguir, self.b_pausa_menu])
        self.globales = {"musica": pygame.Rect(1180, 14, 36, 36),
                         "pantalla": pygame.Rect(1228, 14, 36, 36),
                         "pausa": pygame.Rect(1180 - 48, 14, 36, 36)}
        self.escena = EscenaMenu(self)
        self.audio.iniciar_musica()

    # -- opciones --
    def aplicar_opciones(self, guardar=False):
        op = self.opciones
        self.velocidad_texto = VELOCIDADES[op["velocidad"]][1]
        self.audio.ajustar_volumenes(op["musica"], op["efectos"], op["voz"])
        if guardar:
            L.guardar_json(RUTA_OPCIONES, op)

    # -- navegación general --
    def cambiar(self, escena):
        self.audio.detener_voz()
        self.escena = escena
        self.fade = 1.0

    def toast(self, titulo, txt, icono="medalla", color=G.ACENTO, sonido="insignia"):
        self.toasts.append({"titulo": titulo, "txt": txt, "icono": icono, "color": color,
                            "sonido": sonido, "t": 0.0})

    def medalla(self, nombre):
        """Animación de medalla nueva; además queda guardada en el álbum."""
        self.medallas_cola.append({"nombre": nombre, "t": 0.0})
        L.registrar_medallas(RUTA_MEDALLAS, [nombre])

    # -- flujo de la partida --
    def iniciar_partida(self, jugadores, config):
        self.partida = Partida(jugadores, config, self.opciones["tutorial"])
        self.cambiar(EscenaHistoria(self))

    def siguiente_turno(self):
        p = self.partida
        if p.mision_idx >= len(C.MISIONES):
            self.fin_partida()
        elif len(p.jugadores) > 1:
            self.cambiar(EscenaTurno(self))
        else:
            self.cambiar(EscenaMision(self))

    def turno_terminado(self):
        p = self.partida
        p.jugador_idx += 1
        if p.jugador_idx >= len(p.jugadores):
            p.jugador_idx = 0
            p.mision_idx += 1
        self.siguiente_turno()

    def fin_partida(self):
        p = self.partida
        self.nuevas_finales = []
        for j in p.jugadores:
            self.nuevas_finales.append(L.finalizar(j))
            L.guardar_record(RUTA_RECORDS, j, p.config)
        self.cambiar(EscenaEntrega(self, 0, self.nuevas_finales[0]))

    def perfil_siguiente(self, i):
        p = self.partida
        n = len(p.jugadores)
        if i + 1 < n:
            self.cambiar(EscenaEntrega(self, i + 1, self.nuevas_finales[i + 1]))
        elif n >= C.MIN_JUGADORES_GRUPO:
            self.cambiar(EscenaGrupo(self))
        elif n == 2:
            orden, empatados = L.ordenar_podio(p.jugadores)
            self.mostrar_podio(orden, orden[0] if len(empatados) == 1 else None)
        else:
            self.cambiar(EscenaMenu(self))

    def mostrar_podio(self, orden, ganador):
        if ganador is not None:
            orden = [ganador] + [j for j in orden if j is not ganador]
        self.cambiar(EscenaPodio(self, orden, ganador))

    # -- ventana --
    def alternar_pantalla(self):
        self.pantalla_completa = not self.pantalla_completa
        if self.pantalla_completa:
            self.ventana = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        else:
            self.ventana = pygame.display.set_mode((ANCHO, ALTO), pygame.RESIZABLE)

    def a_base(self, pos):
        return ((pos[0] - self.offset[0]) / self.escala, (pos[1] - self.offset[1]) / self.escala)

    # -- bucle principal --
    def procesar(self, e):
        if e.type == pygame.QUIT:
            self.corriendo = False
            return
        ev = None
        if e.type == pygame.MOUSEMOTION:
            self.mouse = self.a_base(e.pos)
            ev = Ev("mover", self.mouse)
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            self.mouse = self.a_base(e.pos)
            if self.clic_global(self.mouse):
                return
            ev = Ev("clic", self.mouse)
        elif e.type == pygame.KEYDOWN:
            if e.key == pygame.K_F11:
                self.alternar_pantalla()
                return
            if e.key in (pygame.K_ESCAPE, pygame.K_p) and (self.pausa or self.escena.pausable):
                self.alternar_pausa()
                return
            ev = Ev("tecla", tecla=e.key, texto=e.unicode)
        elif e.type == pygame.TEXTINPUT:
            ev = Ev("texto", texto=e.text)
        if ev is None:
            return
        if self.pausa:
            b = self.nav_pausa.evento(ev)
            if b is self.b_pausa_seguir:
                self.alternar_pausa()
            elif b is self.b_pausa_menu:
                self.pausa = False
                self.partida = None
                self.audio.play("clic")
                self.cambiar(EscenaMenu(self))
        else:
            self.escena.evento(ev)

    def alternar_pausa(self):
        self.pausa = not self.pausa
        self.audio.play("clic")
        if self.pausa:
            self.nav_pausa.poner(0)

    def clic_global(self, pos):
        if self.globales["musica"].collidepoint(pos):
            self.audio.alternar_musica()
            return True
        if self.globales["pantalla"].collidepoint(pos):
            self.alternar_pantalla()
            return True
        if self.globales["pausa"].collidepoint(pos) and (self.escena.pausable or self.pausa):
            self.alternar_pausa()
            return True
        return False

    def actualizar(self, dt):
        if self.pausa:
            for b in (self.b_pausa_seguir, self.b_pausa_menu):
                b.actualizar(dt, self.mouse)
        else:
            self.escena.actualizar(dt)
        self.fade = max(0.0, self.fade - dt * 4)
        self.audio.actualizar()
        if self.medalla_actual is None and self.medallas_cola:
            self.medalla_actual = self.medallas_cola.pop(0)
            self.audio.play("insignia")
        if self.medalla_actual:
            self.medalla_actual["t"] += dt
            if self.medalla_actual["t"] > 2.3:
                self.medalla_actual = None
        if self.toast_actual is None and self.toasts and self.medalla_actual is None:
            self.toast_actual = self.toasts.pop(0)
            self.audio.play(self.toast_actual["sonido"])
        if self.toast_actual:
            self.toast_actual["t"] += dt
            if self.toast_actual["t"] > 2.8:
                self.toast_actual = None

    def dibujar_globales(self, s):
        items = [("musica", "Música"), ("pantalla", "Pantalla completa (F11)")]
        if self.escena.pausable or self.pausa:
            items.append(("pausa", "Pausa (ESC)"))
        for clave, ayuda_txt in items:
            r = self.globales[clave]
            sobre = r.collidepoint(self.mouse)
            pygame.draw.circle(s, (58, 80, 124) if sobre else (34, 50, 84), r.center, 18)
            G.icono(s, clave, r.center, 18, G.BLANCO)
            if clave == "musica" and not self.audio.musica_activa:
                pygame.draw.line(s, G.PELIGRO, (r.x + 6, r.bottom - 6), (r.right - 6, r.y + 6), 3)
            if sobre:
                G.pastilla(s, ayuda_txt, (r.right, r.bottom + 6), (20, 28, 46), 14, ancla="topright")

    def dibujar_toast(self, s):
        ta = self.toast_actual
        if not ta:
            return
        t = ta["t"]
        k = min(1.0, t / 0.3) if t < 2.4 else max(0.0, 1 - (t - 2.4) / 0.4)
        k = 1 - (1 - k) ** 3
        r = pygame.Rect(0, 0, 540, 60)
        r.midtop = (640, int(-66 + 70 * k))
        G.panel(s, r, G.BLANCO, 14, borde=ta["color"], grosor=3)
        pygame.draw.circle(s, G.aclarar(ta["color"], 0.85), (r.x + 32, r.centery), 22)
        G.icono(s, ta["icono"], (r.x + 32, r.centery), 26, ta["color"])
        G.texto(s, ta["titulo"], (r.x + 64, r.y + 8), 14, ta["color"], True)
        G.texto(s, ta["txt"], (r.x + 64, r.y + 28), 17, G.TEXTO, True)

    def dibujar_medalla(self, s):
        """Medalla nueva: aparece al centro, se muestra y vuela hacia arriba."""
        m = self.medalla_actual
        if not m:
            return
        t = m["t"]
        nombre = m["nombre"]
        if t < 1.7:
            k = min(1.0, t / 0.35)
            esc = 1 - (1 - k) ** 3
            alfa = int(150 * min(1.0, t / 0.25))
            s.blit(G.capa((8, 12, 24, alfa)), (0, 0))
            G.texto(s, "¡NUEVA MEDALLA!", (640, 210), 22, G.ACENTO, True, "midtop")
            G.medalla(s, (640, 340), int(170 * esc), C.ESTILO_INSIGNIA[nombre])
            if t > 0.3:
                G.pastilla(s, nombre, (640, 452), C.ESTILO_INSIGNIA[nombre][1], 24, ancla="midtop")
        else:
            k = min(1.0, (t - 1.7) / 0.6)
            x = 640 + (1150 - 640) * k
            y = 340 + (40 - 340) * k
            G.medalla(s, (x, y), max(8, int(170 * (1 - k * 0.85))), C.ESTILO_INSIGNIA[nombre])

    def dibujar_subtitulos(self, s):
        voz = self.audio.voz_actual
        if not (self.opciones["subtitulos"] and voz and voz in VOZ_TEXTOS and self.audio.hablando()):
            return
        lineas = G.envolver(VOZ_TEXTOS[voz], 19, 980)
        alto = len(lineas) * 26 + 16
        caja = pygame.Rect(0, 0, 1020, alto)
        caja.midbottom = (640, 632)
        s.blit(G.capa((10, 14, 26, 215), caja.size), caja.topleft)
        for k, linea in enumerate(lineas):
            G.texto(s, linea, (640, caja.y + 8 + k * 26), 19, G.BLANCO, True, "midtop")

    def dibujar_pausa(self, s):
        s.blit(G.capa((8, 12, 24, 180)), (0, 0))
        G.panel(s, (440, 200, 400, 300))
        G.icono(s, "pausa", (640, 248), 40, G.PRIMARIO)
        G.texto(s, "Juego en pausa", (640, 278), 28, G.TEXTO, True, "midtop")
        self.b_pausa_seguir.dibujar(s, 0)
        self.b_pausa_menu.dibujar(s, 0)
        G.texto(s, "Si sales al menú se pierde la partida.", (640, 470), 14, G.TEXTO_SUAVE, False, "midtop")

    def dibujar(self):
        s = self.base
        self.escena.dibujar(s)
        self.dibujar_globales(s)
        self.dibujar_subtitulos(s)
        if self.pausa:
            self.dibujar_pausa(s)
        self.dibujar_medalla(s)
        self.dibujar_toast(s)
        if self.fade > 0:
            self.velo.set_alpha(int(255 * self.fade))
            s.blit(self.velo, (0, 0))
        ventana = pygame.display.get_surface()
        tam = ventana.get_size()
        if tam == (ANCHO, ALTO):
            self.escala, self.offset = 1.0, (0, 0)
            ventana.blit(s, (0, 0))
        else:
            self.escala = min(tam[0] / ANCHO, tam[1] / ALTO)
            w, h = int(ANCHO * self.escala), int(ALTO * self.escala)
            self.offset = ((tam[0] - w) // 2, (tam[1] - h) // 2)
            ventana.fill((0, 0, 0))
            ventana.blit(pygame.transform.smoothscale(s, (w, h)), self.offset)
        pygame.display.flip()

    def ejecutar(self):
        while self.corriendo:
            dt = min(0.05, self.reloj.tick(60) / 1000)
            for e in pygame.event.get():
                self.procesar(e)
            self.actualizar(dt)
            if self.corriendo:
                self.dibujar()
        pygame.quit()


if __name__ == "__main__":
    Juego().ejecutar()
