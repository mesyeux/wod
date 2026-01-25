# Web of Data Project: Sustainable Tourism & Heritage

**Authors:** Lau Cheuk Ying, Lamia Hossain

---

## Project Overview

This project addresses the challenge of **Sustainable Tourism** in France by identifying "Hidden Gems"—monuments with high architectural value that are currently isolated from the national rail network. By integrating local government data with global knowledge via **Wikidata**, we provide a spatial analysis tool that highlights where last-mile transport infrastructure is most needed.

---

## Technical Stack

- **Triplestore:** GraphDB
- **Query Language:** SPARQL
- **Frontend:** Streamlit
- **Language:** Python 3.10+

---

## Repository Structure

- **`monuments_ontology.ttl`**: The RDF schema defining classes like `mon:Monument` and `mon:City`, and properties such as `mon:hasStyle`.
- **`monuments_enriched.ttl`**: The materialized knowledge graph containing 2,000+ monuments enriched with architectural styles (P149) and SNCF station proximity (P1427).
- **`app.py`**: The Python script for the interactive Streamlit dashboard.
- **`requirements.txt`**: List of necessary Python libraries (`streamlit`, `pandas`, `SPARQLWrapper`, `folium`).

---

## Getting Started

### 1. GraphDB Setup

1.  Create a new repository named **`WoD-Monument`** and set the Ruleset to **`OWL2-RL (Optimized)`**
2.  Import `monuments_ontology.ttl` and `monuments_enriched.ttl` into the **default graph**.
3.  Ensure the GraphDB server is running locally at: `http://localhost:7200`.

### 2. Launching the Dashboard

Install the required dependencies and run the application using the following commands:

```bash
# for mac
# Create virtual env
python3 -m venv myenv

# Activate virtual env
source myenv/bin/activate

# Install libraries
pip install -r requirements.txt

# Run the app
python3 -m streamlit run app.py


# for windows
python -m venv myenv
myenv\Scripts\activate
pip install requirements.txt
streamlit run app.py
```
