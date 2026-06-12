Arit Caberol Rosell
Programació per a la ciència de dades - PAC4
Lliga de futbol 1995-2025

Dataset obtingut de : 
https://www.kaggle.com/datasets/kishan305/la-liga-results-19952020

El dataset pertany a Kishan Kumar i no és obra pròpia del projecte, utilitzant-se només amb finalitats educatives.

Executar des de l'arrel del projecte com python -m src.main:

```cmd
python -m src.main
```

Per generar documentació, executar des de l'arrel:

```cmd
pdoc src -o doc
```

Per executar el test, executar des de l'arrel:

```cmd
python -m pytest -v
```

Per pujar el projecte a GitHub:

1. Inicialitzem el repositori local.
2. Afegim els canvis del projecte.
3. Confirmem els canvis.
4. Vinculem el repositori local amb el repositori remot.
5. Finalment, publiquem els canvis al repositori remot.

```cmd
git init -b main
git add .
git commit -m "Pujada de la PAC4 a Git"
git remote add origin https://github.com/acaberolr/Activity_4_AritCaberolRosell.git
git push -u origin main
```