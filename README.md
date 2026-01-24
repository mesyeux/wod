Web of Data Project  
Sustainable Tourism & Heritage Knowledge Graph
Lau Cheuk Ying, Lamia Hossain

Project Overview
This project addresses the challenge of Sustainable Tourism in France by identifying "Hidden Gems"—monuments with high architectural value but currently isolated from the national rail network. By integrating local government data with global knowledge via Wikidata, we provide a spatial analysis tool that highlights where last-mile transport infrastructure is most needed.

Technical Stack
Triplestore: GraphDB
Query Language: SPARQL
Frontend: Streamlit
Language: Python 3.10+

Repository Structure
monuments_ontology.ttl: The RDF schema defining classes like mon:Monument and mon:City, and properties such as mon:hasStyle.

monuments_enriched.ttl: The materialized knowledge graph containing 2,000+ monuments enriched with architectural styles (P149) and SNCF station proximity (P1427).

app.py: The interactive dashboard script.

requirements.txt: Necessary Python libraries (streamlit, pandas, SPARQLWrapper, folium).

Getting Started

1. GraphDB Setup
   Create a new repository named WoD-Monument.

Import ontology.ttl and monuments_enriched.ttl into the default graph.

Ensure the GraphDB server is running at http://localhost:7200.

2. Launching the Dashboard
   Install the dependencies and run the app:

Bash

pip install -r requirements.txt
python3 -m streamlit run app.py

Key Research Insights
Sustainability Gap: The visualization color-codes monuments (Green: Rail Access | Red: Isolated).

Architectural Analysis: Users can filter by styles (e.g., Gothic, Renaissance) to see which cultural eras are most "hidden" from eco-friendly transport.

Priority Ranking: The dashboard identifies the top 18 towns with the highest monument density but zero rail connectivity, serving as a priority list for sustainable infrastructure development.
