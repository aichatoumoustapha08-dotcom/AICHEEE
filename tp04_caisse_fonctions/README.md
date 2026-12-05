Question 11 — essai de calculer_remise en mode interactif
>>> from main import calculer_remise
>>> calculer_remise(10_000)
0
>>> calculer_remise(30_000)
1500
>>> calculer_remise(60_000)
6000
Oui, les résultats sont ceux attendus : rien sous 20 000 FCFA, 5 % dès 20 000 FCFA, 10 % dès
50 000 FCFA.
C'était impossible avant, car le calcul n'était pas dans une fonction : importer le fichier aurait
lancé tout le programme.