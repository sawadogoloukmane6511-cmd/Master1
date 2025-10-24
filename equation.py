# -*- coding: utf-8 -*-
"""
Created on Mon Oct 13 10:00:04 2025

@author: LOUKMANE
"""

import numpy as np
a=float(input("donner la valeur de a:"))
b=float(input("donner la valeur de b:"))
c=float(input("donner la valeur de c:"))
delta=b**2-4*a*c
if(a==0):
   print("pas une equation du second degre:")
   if(b!=0):
      print("la solution est ",str(-c/b))
   elif c==0:
        print("a tous ces coefficients nul,tout nombre est solution ")
   else:
       print("écrit + str(c)+=0 et a pas de solution ")
elif delta==0:
        print("une equation du second degre de disciminant nul")
        print("sa seul solution est " +str(-b/(2*a)))
elif delta >0:
        r=np.sqrt(delta)
        print("est une solution du second degre de discriminantstrictements positifs")
        print("ses solution sont:" + str((-b-r)/(2*a)) + " et "+ str((-b+r)/(2*a)))
elif delta <0:
        r=np.sqrt(-delta)*1j
        print(" est une solution du second degre de discriminant striments negatifs ")
        print(" ses solution sont les complexes "+str((-b-r)/(2*a))+"et"+str((-b+r)/(2*a)))
        
        
        