Question 5 — on tape 850,5 pour le prix
Le programme s'arrête avec :
ValueError: invalid literal for int() with base 10: '850,5'
La virgule n'est pas acceptée par int() : il faut taper 850.
Question 6 — on enlève int(...) autour de la quantité et on tape 6
Le programme ne s'arrête pas tout de suite, car 850 * "6" est permis en Python : il répète le
texte 850 fois.
Il s'arrête à la ligne de la remise, avec :
1
 TypeError: unsupported operand type(s) for //: 'str' and 'int'
Après un input(), il faut convertir avec int(). J'ai remis int(...) ensuite.