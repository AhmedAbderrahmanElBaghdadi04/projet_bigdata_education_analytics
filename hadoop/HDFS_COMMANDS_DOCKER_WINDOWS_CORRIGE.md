# Commandes HDFS et Hadoop Streaming avec Docker Hadoop sous Windows PowerShell

Ce fichier est adapté à une exécution Hadoop/HDFS avec Docker sur Windows.

Important : dans ce projet, Hadoop n’est pas installé directement sur Windows.  
Il tourne dans des conteneurs Docker :

- `namenode`
- `datanode`

Donc, il ne faut pas utiliser directement :

```powershell
hdfs dfs ...
start-dfs.sh
start-yarn.sh
```

Il faut utiliser :

```powershell
docker exec -it namenode hdfs dfs ...
```

---

## 1. Démarrer Docker Hadoop

Assurez-vous d’abord que Docker Desktop est ouvert.

Puis, dans le dossier du projet :

```powershell
docker compose -f docker-compose-hadoop.yml up -d
```

Vérifier que les conteneurs sont lancés :

```powershell
docker ps
```

Vous devez voir :

```text
namenode
datanode
```

---

## 2. Vérifier l’état HDFS

```powershell
docker exec -it namenode hdfs dfsadmin -report
```

Résultat attendu :

```text
Live datanodes (1)
```

Si vous voyez `Configured Capacity: 0`, cela signifie que le NameNode ne voit pas encore le DataNode.

---

## 3. Créer les zones HDFS

```powershell
docker exec -it namenode hdfs dfs -mkdir -p /education/raw
docker exec -it namenode hdfs dfs -mkdir -p /education/clean
docker exec -it namenode hdfs dfs -mkdir -p /education/results
```

Vérifier :

```powershell
docker exec -it namenode hdfs dfs -ls /education
```

---

## 4. Copier le dataset local vers le conteneur NameNode

Le fichier existe localement dans :

```text
data/raw/students_education_analytics_10000.csv
```

On le copie d’abord dans le conteneur Docker :

```powershell
docker cp data/raw/students_education_analytics_10000.csv namenode:/tmp/
```

---

## 5. Charger le dataset dans HDFS

```powershell
docker exec -it namenode hdfs dfs -put /tmp/students_education_analytics_10000.csv /education/raw/
```

Vérifier que le fichier est bien dans HDFS :

```powershell
docker exec -it namenode hdfs dfs -ls /education/raw
```

Résultat attendu :

```text
/education/raw/students_education_analytics_10000.csv
```

---

## 6. Lire les premières lignes du dataset depuis HDFS

Sous Windows PowerShell, `head` ne fonctionne pas.  
On utilise `Select-Object -First 10`.

```powershell
docker exec -it namenode hdfs dfs -cat /education/raw/students_education_analytics_10000.csv | Select-Object -First 10
```

---

# Hadoop Streaming

Les scripts `mapper.py` et `reducer.py` sont dans ton dossier Windows :

```text
hadoop/mapreduce/
```

Mais Hadoop Streaming s’exécute dans le conteneur Docker.

Donc il faut copier le dossier `hadoop` dans le conteneur :

```powershell
docker cp hadoop namenode:/tmp/hadoop
```

Vérifier :

```powershell
docker exec -it namenode ls /tmp/hadoop/mapreduce
```

---

## 7. Job 1 — Data Cleaning

Objectif : nettoyer les données brutes.

Supprimer l’ancien résultat s’il existe :

```powershell
docker exec -it namenode hdfs dfs -rm -r -f /education/clean/students_cleaned
```

Exécuter le job :

```powershell
docker exec -it namenode hadoop jar /opt/hadoop-3.2.1/share/hadoop/tools/lib/hadoop-streaming-3.2.1.jar -input /education/raw/students_education_analytics_10000.csv -output /education/clean/students_cleaned -mapper "python3 /tmp/hadoop/mapreduce/job1_cleaning/mapper.py" -reducer "python3 /tmp/hadoop/mapreduce/job1_cleaning/reducer.py"
```

Vérifier le résultat :

```powershell
docker exec -it namenode hdfs dfs -ls /education/clean/students_cleaned
```

Lire les premières lignes :

```powershell
docker exec -it namenode hdfs dfs -cat /education/clean/students_cleaned/part-00000 | Select-Object -First 10
```

---

## 8. Job 2 — Correlation Analysis

Objectif : analyser la relation entre présence, heures d’étude, participation et notes.

Supprimer l’ancien résultat :

```powershell
docker exec -it namenode hdfs dfs -rm -r -f /education/results/correlation
```

Exécuter le job :

```powershell
docker exec -it namenode hadoop jar /opt/hadoop-3.2.1/share/hadoop/tools/lib/hadoop-streaming-3.2.1.jar -input /education/clean/students_cleaned -output /education/results/correlation -mapper "python3 /tmp/hadoop/mapreduce/job2_correlation/mapper.py" -reducer "python3 /tmp/hadoop/mapreduce/job2_correlation/reducer.py"
```

Consulter le résultat :

```powershell
docker exec -it namenode hdfs dfs -cat /education/results/correlation/part-00000 | Select-Object -First 20
```

---

## 9. Job 3 — Success Prediction

Objectif : calculer un score de réussite pour chaque étudiant.

Supprimer l’ancien résultat :

```powershell
docker exec -it namenode hdfs dfs -rm -r -f /education/results/success_prediction
```

Exécuter le job :

```powershell
docker exec -it namenode hadoop jar /opt/hadoop-3.2.1/share/hadoop/tools/lib/hadoop-streaming-3.2.1.jar -input /education/clean/students_cleaned -output /education/results/success_prediction -mapper "python3 /tmp/hadoop/mapreduce/job3_success_prediction/mapper.py" -reducer "python3 /tmp/hadoop/mapreduce/job3_success_prediction/reducer.py"
```

Consulter le résultat :

```powershell
docker exec -it namenode hdfs dfs -cat /education/results/success_prediction/part-00000 | Select-Object -First 20
```

---

## 10. Job 4 — Dropout Detection

Objectif : détecter les étudiants à risque d’abandon.

Supprimer l’ancien résultat :

```powershell
docker exec -it namenode hdfs dfs -rm -r -f /education/results/dropout_detection
```

Exécuter le job :

```powershell
docker exec -it namenode hadoop jar /opt/hadoop-3.2.1/share/hadoop/tools/lib/hadoop-streaming-3.2.1.jar -input /education/clean/students_cleaned -output /education/results/dropout_detection -mapper "python3 /tmp/hadoop/mapreduce/job4_dropout_detection/mapper.py" -reducer "python3 /tmp/hadoop/mapreduce/job4_dropout_detection/reducer.py"
```

Consulter le résultat :

```powershell
docker exec -it namenode hdfs dfs -cat /education/results/dropout_detection/part-00000 | Select-Object -First 20
```

---

## 11. Job 5 — Student Clustering

Objectif : regrouper les étudiants en profils.

Profils :

- Excellent
- Average
- Weak
- At Risk

Supprimer l’ancien résultat :

```powershell
docker exec -it namenode hdfs dfs -rm -r -f /education/results/student_clustering
```

Exécuter le job :

```powershell
docker exec -it namenode hadoop jar /opt/hadoop-3.2.1/share/hadoop/tools/lib/hadoop-streaming-3.2.1.jar -input /education/clean/students_cleaned -output /education/results/student_clustering -mapper "python3 /tmp/hadoop/mapreduce/job5_clustering/mapper.py" -reducer "python3 /tmp/hadoop/mapreduce/job5_clustering/reducer.py"
```

Consulter le résultat :

```powershell
docker exec -it namenode hdfs dfs -cat /education/results/student_clustering/part-00000
```

---

## 12. Job 6 — Ranking & Analytics

Objectif : générer des statistiques globales.

Résultats produits :

- Top étudiants
- Étudiants les plus faibles
- Statistiques par département
- Taux d’échec

Supprimer l’ancien résultat :

```powershell
docker exec -it namenode hdfs dfs -rm -r -f /education/results/ranking_analytics
```

Exécuter le job :

```powershell
docker exec -it namenode hadoop jar /opt/hadoop-3.2.1/share/hadoop/tools/lib/hadoop-streaming-3.2.1.jar -input /education/clean/students_cleaned -output /education/results/ranking_analytics -mapper "python3 /tmp/hadoop/mapreduce/job6_ranking_analytics/mapper.py" -reducer "python3 /tmp/hadoop/mapreduce/job6_ranking_analytics/reducer.py"
```

Consulter le résultat :

```powershell
docker exec -it namenode hdfs dfs -cat /education/results/ranking_analytics/part-00000
```

---

# 13. Résumé des dossiers HDFS

```text
/education/raw
```

Contient les données brutes.

```text
/education/clean
```

Contient les données nettoyées.

```text
/education/results
```

Contient les résultats analytiques.

---

# 14. Interface Web HDFS

Ouvrir dans le navigateur :

```text
http://localhost:9870
```

Cette interface permet de consulter l’état du NameNode et les fichiers HDFS.

---

# 15. Arrêter Hadoop Docker

```powershell
docker compose -f docker-compose-hadoop.yml down
```

---

# 16. Supprimer complètement Hadoop Docker et les données HDFS

Attention : cette commande supprime aussi les volumes HDFS.

```powershell
docker compose -f docker-compose-hadoop.yml down -v
```

---

# 17. Remarque importante pour la soutenance

Dans notre environnement Windows, Hadoop est exécuté via Docker.  
Les commandes HDFS sont donc envoyées au conteneur `namenode` avec :

```powershell
docker exec -it namenode ...
```

Cela permet de simuler une architecture Hadoop distribuée réaliste avec un NameNode et un DataNode.
