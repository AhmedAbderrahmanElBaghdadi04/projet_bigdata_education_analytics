# Guide de démonstration rapide

## 1. Installer
```bash
pip install -r backend/requirements.txt
```

## 2. Tester le dataset
```bash
python -c "import pandas as pd; df=pd.read_csv('data/raw/students_education_analytics_10000.csv'); print(df.head()); print(df.shape)"
```

## 3. Tester les jobs MapReduce en local
```bash
python hadoop/mapreduce/job3_success_prediction/mapper.py < data/raw/students_education_analytics_10000.csv | python hadoop/mapreduce/job3_success_prediction/reducer.py
```

## 4. Entraîner le modèle
```bash
python ml/train_model.py
```

## 5. Lancer l'API
```bash
python backend/app.py
```

## 6. Ouvrir le dashboard
```text
frontend/index.html
```

## 7. Phrase de démonstration
“Nous commençons par charger le dataset dans HDFS, puis nous exécutons les jobs MapReduce pour nettoyer, agréger et prédire. Ensuite, les résultats sont consommés par une API Flask et affichés dans un dashboard web.”
