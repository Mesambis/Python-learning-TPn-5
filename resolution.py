#coding:utf-8
import math
a=float(input("Entrer un réel non-nul"))
if a==0:
    print("valeur inacceptable")
else:

    b=float(input("Entrer un nombre entier"))
    c=float(input("Entrer un autre nombre entier"))

    d=b**2-(4*a*c)
    if d<0:
        print("Pas de solution")
    elif d==0:
        x0=-b/2*a
        print("Il exixte une solution unique x0 telle x0=",x0)
    else:
        x1=(-b-math.sqrt(d))/2*a
        x2=(-b+math.sqrt(d))/2*a
        print("votre equation a deux solutions reéelles x1 et x2 dont les valeurs sont respectivement",x1,x2)