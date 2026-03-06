from __future__ import print_function, division 
from random import random, uniform 

def disegna_assi(l, k):
    asse_x = curve(pos=[(0,0,0), (l,0,0)])
    asse_y = curve(pos=[(0,0,0), (0,l,0)])
    asse_z = curve(pos=[(0,0,0), (0,0,l)])
    
    nome_asse_x = label(pos=(l*k,0,0), text="x", box=False, height=50, font="serif")
    nome_asse_y = label(pos=(0,l*k,0), text="y", box=False, font="monospace")
    nome_asse_z = label(pos=(0,0,l*k), text="z", box=False, height=50)


def cambia_col_oggetto(o):
    r=random() #numero pseudocasuale tra 0 e 1
    g=random()
    b=random()

    o.color=vector(r,g,b)
    try: 
        o.trail.visible=False
        o.trail=curve(color=o.color)
    except:
        #print("oggetto senza trail")
        pass #skip

try:
    o.trail.visible=False
    o.trail=curve(color=o.color)
except:
    pass

def urto_1(obj1, obj2):
    tmp = obj1.velocity
    obj1.velocity = obj2.velocity
    obj.velocity = tmp

def urto_el_v(obj1, obj2):
    v1=obj1.velocity
    v2=obj2.velocity
    vcm=(v1+v2)/2 #vel centro di massa (m1=m2)
    vrel=v1-v2 #vel relativa
    n=norm(vector(random(), random(), random()))
    phi=uniform(0, 2*pi) #angolo casuale
   
    obj1.velocity=vcm+vrel_u/2
    obj2.velocity=vcm-vrel_u/2

def perturba(v, ang_max):
    n=norm(vector(random(), random(), random()))
    phi=uniform(0, ang_max) #angolo casuale
    v_rot=v.rotate(axis=n, angle=phi) #vrel dopo urto

    return v_rot
    #3. >:( 