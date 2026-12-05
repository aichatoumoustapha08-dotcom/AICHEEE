Question 2 — résultat des deux commandes
uv --version affiche la version de uv installée.
uv python list --only-installed affiche Python 3.14 (par exemple cpython-3.14.x).
Question 4 — 2 puissance 64 tient-il dans un unsigned long de 64 bits ?
Non. 2 ** 64 vaut 18446744073709551616, et un unsigned long de 64 bits ne dépasse pas
18446744073709551615. Le nombre est trop grand d'un cran. Python n'a pas cette limite.
Question 5 — type de l'erreur de print("As-Salamou Aleykoum !)
C'est une SyntaxError, car il manque le guillemet de fin.
Question 10 — les trois erreurs provoquées dans main.py
• SyntaxError, ligne 10 : unterminated f-string literal (detected at line 10). J'ai remis le
guillemet.
• IndentationError, ligne 14 : expected an indented block after 'if' statement on line 13.
J'ai décalé la ligne de 4 espaces.
• NameError, ligne 10 : name 'modul' is not defined. Did you mean: 'module'?. J'ai écrit
module.