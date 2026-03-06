# -*- coding: cp1252 -*-
"""
    Programma compound
    06/05/2025
"""
from __future__ import print_function, division 
from vpython import *
from random import random, uniform #import selettivo
#Importa funzioni in un file nella stessa cartella
from Libreria import disegna_assi, cambia_col_oggetto,urto_1, urto_el_v, perturba


handle = cylinder( size=vec(1, .2, .2), color=vec(0.72, 0.42, 0) )
head = box( size=vec(.2, .6, .2), pos=vec(1.1, 0, 0), color=color.gray(.6) )
hammer = compound( [handle, head] )
hammer.axis = vec(1,1,0)

deltat = 0.01
t=0
scene.autoscale = False #Evita che la telecamera si sposti da solo
#scene.center = ball2.pos

while True:
    rate(1/deltat)
    t = t+deltat