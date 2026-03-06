# -*- coding: cp1252 -*-
#from __future__ import print_function, division 
from vpython import *
from random import random, uniform


manico = cylinder( size=vec(1.2, 0.15, 0.15), color=vec(0.72, 0.42, 0) )
testa = box( size=vec(.1, .3, .2), pos=vec(1.1, 0, 0), color=color.gray(.6) )

piramideSX = pyramid(pos=vec(1.1,0.15,0),size=vec(0.5,0.1,0.2),  color=color.gray(.6))
piramideSX.rotate(axis = vec(0,0,1), angle = pi/2)

piramideDX = pyramid(pos=vec(1.1,-0.15,0),size=vec(0.5,0.1,0.2), color=color.gray(.6))
piramideDX.rotate(axis = vec(0,0,1), angle = -pi/2)

testoCit= "\" La rena e' traditora [...] \n Mio padre la batteva sempre, \n [...] percio' lo chiamavano Bestia, \n e la rena se lo mangio' a tradimento, \n perche'era piu' forte di lui\""
citazione = label(pos=vec(0,1.5,0), text=testoCit, box=False, height=10, font="serif")
piccone = compound( [manico, testa, piramideSX, piramideDX] )
piccone.axis = vec(-80,100,0)
piccone.pos = vec(0,0,0)


rena = []
#Rena costante
renaRossa = cone(pos = vec(1,-0.5,0), size=vec(1,1,1), color=vec(1,0.6,0) )
renaRossa.axis=vec(0,1,0)
rena.append(renaRossa)

renaRossa = cone(pos = vec(0.5,-0.5,0.5), size=vec(0.7,0.5,0.6), color=vec(0.9,0.3,0) )
#axisY= uniform(0.3, 1.5)
renaRossa.axis=vec(0,0.4,0)
rena.append(renaRossa)

renaRossa = cone(pos = vec(0.5,-0.5,-0.5), size=vec(0.7,0.9,0.6), color=vec(1,0.1,0) )
#axisY= uniform(0.3, 1.5)
renaRossa.axis=vec(0,0.9,0)
rena.append(renaRossa)

renaRossa= cone(pos = vec(0.9,-0.5,0.3), size=vec(0.8,0.4,0.7), color=vec(0.9,0.1,0.4) )
#axisY= uniform(0.3, 1.5)
renaRossa.axis=vec(0,0.4,0)
rena.append(renaRossa)

num = 30

for x in range(0,num):
    #Variabili Rena
    posX = uniform(-1-(num/100), 1+(num/100))
    posY = uniform(-0.5, -0.5)
    posZ = uniform(-1-(num/100), 1+(num/100))
    if posX<1 and posX>-1 and posZ<0.5 and posZ>-0.5:
        posZ=posZ+uniform(-1, -0.5)

    sizeX = uniform(0.5,1.5)
    sizeY = uniform(0.3,1.5+(num/100))
    sizeZ = uniform(0.5,1)

    axisY= uniform(0.3, 1.5)

    colR = uniform(0.6, 1)
    colG = uniform(0,0.5)
    colB = uniform(0,0.5)

    renaRossa = cone(pos = vec(posX,posY,posZ), size=vec(sizeX,sizeY,sizeZ), 
                     color=vec(colR,colB,colG) )
    renaRossa.axis=vec(0,axisY,0)
    rena.append(renaRossa)


arenaria = compound(rena)

deltat = 0.001
t=0
scene.autoscale = False 
direzione = -1

while True:
    rate(1/deltat)
    piccone.rotate(axis=vec(0,0,1), angle=direzione*deltat)
    if piccone.axis.y <80:
        direzione*=-1
    print(piccone.axis.y )
    
        
    t = t+deltat