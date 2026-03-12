
---

# Rapport de Projet : Analyse des Ventes Superstore

**Objectif :** Création d'un dashboard interactif pour visualiser la performance globale des ventes et des profits par région et catégorie.

## 1️⃣ Connexion à PostgreSQL

La première phase a consisté à établir une connexion robuste avec la base de données SQL pour extraire les données sources.

* **Outil utilisé :** SQLAlchemy a été utilisé pour créer le moteur de connexion (`create_engine`) vers la base de données `superstore_db` localisée sur un serveur PostgreSQL.
* **Extraction :** Les données ont été importées dans un DataFrame Pandas via la commande `pd.read_sql` en interrogeant la vue `global_performance`.
* **Vérification :** Une inspection initiale a été réalisée pour confirmer l'absence de valeurs nulles (`df.isnull().sum()`) et pour comprendre la structure statistique (moyenne, min, max) des ventes et profits.

## 2️⃣ Préparation des Données

Cette étape a permis de transformer les données brutes en indicateurs exploitables.

* **Calcul des métriques :** Le chiffre d'affaires total et le profit total ont été agrégés par catégorie de produits.
* **Statistiques de base :** Une analyse descriptive a révélé une moyenne de ventes d'environ 51 539 **$et un profit moyen de 10 307$** sur l'ensemble des segments analysés.
* **Cohérence :** Les types de données ont été vérifiés et convertis en formats numériques pour garantir l'exactitude des calculs mathématiques.

## 3️⃣ Feature Engineering (Ingénierie des données)

Pour enrichir les visualisations, de nouvelles colonnes et agrégations ont été créées.

* **Profit Ratio :** Création d'une colonne calculant le ratio profit/ventes pour identifier la rentabilité relative de chaque transaction ou catégorie.
* **Classement :** Les régions ont été classées par chiffre d'affaires, identifiant la région "West" comme le leader des ventes (180 818 $) suivie de la région "East".
* **Agrégation ciblée :** Les données ont été regroupées par couple "Région/Catégorie" pour permettre une analyse granulaire dans le dashboard.

## 4️⃣ Création des Visualisations

Le projet utilise des bibliothèques modernes pour transformer les chiffres en insights visuels.

* **Outils :** `Plotly Express` a été privilégié pour son interactivité (zoom, survol) dans l'application finale.
* **Types de graphiques :**
  * Diagrammes en barres pour comparer les ventes par catégorie.
  * Graphiques de distribution pour analyser la dispersion des profits.
* **Filtres :** Mise en place de mécanismes permettant de filtrer dynamiquement les graphiques selon la région sélectionnée.

## 5️⃣ Construction du Dashboard Streamlit

L'application finale (`app.py`) centralise toutes les étapes précédentes dans une interface utilisateur fluide.

* **Configuration :** Utilisation de `st.set_page_config` pour une mise en page large ("wide") améliorant la visibilité des graphiques.
* **KPIs Interactifs :** Affichage de trois indicateurs clés en haut de page :  **Ventes Totales** , **Profit Total** et  **Marge Bénéficiaire** .
* **Sidebar :** Ajout d'un menu latéral avec un `multiselect` permettant à l'utilisateur de choisir une ou plusieurs régions à analyser simultanément.
* **Performance :** Utilisation du décorateur `@st.cache_resource` pour optimiser la connexion à la base de données et accélérer le chargement des données.

---
