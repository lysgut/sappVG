# -*- coding: utf-8 -*-
import pygame
import sys


pygame.init()

ANCHO, ALTO = 800, 600
VENTANA = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Ciudad Interactiva")

BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
GRIS = (180, 180, 180)
VERDE = (100, 200, 100)
AZUL = (100, 100, 200)
ROJO = (200, 50, 50)
AMARILLO = (250, 250, 100)

fuente = pygame.font.SysFont("Arial", 18)

jugador = pygame.Rect(100, 100, 30, 30)
velocidad = 4

edificios = [
    pygame.Rect(100, 100, 120, 120),
    pygame.Rect(300, 80, 140, 140),
    pygame.Rect(550, 100, 180, 120),
    pygame.Rect(200, 300, 150, 180),
    pygame.Rect(500, 350, 200, 200)
]

npcs = []
mensajes = [
    "Hola viajero!",
    "Buen dia, disfrute la ciudad",
    "Sabias que esta plaza es muy antigua?",
    "Me gusta caminar por aqui.",
    "La ciudad es tranquila hoy.",
    "Espero que no llueva!",
    "Trabajo en este edificio.",
    "Estoy esperando a un amigo.",
    "Que lindo dia para pasear!",
    "Me gusta el color de tu ropa.",
    "Ten cuidado al cruzar la calle.",
    "Bienvenido a nuestra ciudad!",
    "Yo vivo por aqui.",
    "Las calles estan tranquilas.",
    "El cafe de la esquina es muy rico."
]

msg_index = 0

for i, edificio in enumerate(edificios):
    for j in range(3):
        x = edificio.x + 20 + j * 30
        y = edificio.y + edificio.height - 40
        npcs.append({"rect": pygame.Rect(x, y, 20, 20), "mensaje": mensajes[msg_index % len(mensajes)]})
        msg_index += 1

npc_hablando = None
mostrar_texto = False

reloj = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e and npc_hablando:
                mostrar_texto = not mostrar_texto

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_w] or teclas[pygame.K_UP]:
        jugador.y -= velocidad
    if teclas[pygame.K_s] or teclas[pygame.K_DOWN]:
        jugador.y += velocidad
    if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
        jugador.x -= velocidad
    if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
        jugador.x += velocidad

    VENTANA.fill(GRIS)

    pygame.draw.rect(VENTANA, VERDE, (0, 250, 800, 100))

    for edificio in edificios:
        pygame.draw.rect(VENTANA, AZUL, edificio)

    npc_hablando = None
    for npc in npcs:
        pygame.draw.rect(VENTANA, ROJO, npc["rect"])
        if jugador.colliderect(npc["rect"]):
            npc_hablando = npc

    pygame.draw.rect(VENTANA, AMARILLO, jugador)

    if npc_hablando and mostrar_texto:
        texto = fuente.render(npc_hablando["mensaje"], True, NEGRO)
        pygame.draw.rect(VENTANA, BLANCO, (jugador.x - 10, jugador.y - 40, texto.get_width() + 20, 30))
        pygame.draw.rect(VENTANA, NEGRO, (jugador.x - 10, jugador.y - 40, texto.get_width() + 20, 30), 2)
        VENTANA.blit(texto, (jugador.x, jugador.y - 35))

    pygame.display.update()
    reloj.tick(60)
