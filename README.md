# Prédiction de réussite des étudiants — Education & Learning Analytics

Projet Big Data académique EMSI.

## Membres
- El Baghdadi Ahmed Abderrahman
- Boughanem Youssef
- Srati Saad
- El Amrani Imad
- Ammari Soufiane

## Technologies
- Hadoop
- HDFS
- MapReduce Python
- Flask
- HTML/CSS/JavaScript
- Chart.js
- Scikit-learn
- Random Forest

## Structure
```text
data/
  raw/
  clean/
  results/
hadoop/
  mapreduce/
ml/
backend/
frontend/
docs/
```

## Exécution locale sans Hadoop
```bash
python -m venv venv
venv\Scripts\activate
pip install -r backend/requirements.txt
python ml/train_model.py
python backend/app.py
```

Puis ouvrir :
```text
frontend/index.html
```

## Exécution Hadoop
Lire :
```text
hadoop/HDFS_COMMANDS.md
```

## Rapport et présentation
- Rapport : `docs/RAPPORT_ACADEMIQUE.md`
- Présentation : `docs/PRESENTATION_10_MINUTES.md`
- Diagrammes : `docs/diagrams/`
