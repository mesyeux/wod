import streamlit as st
import pandas as pd
from SPARQLWrapper import SPARQLWrapper, JSON
import folium
from streamlit_folium import st_folium

# 1. Page Configuration
st.set_page_config(layout="wide", page_title="Sustainable Heritage Dashboard")

st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    </style>
    """, unsafe_allow_html=True)

# 2. SPARQL Connection
@st.cache_data
def get_data(query):
    sparql = SPARQLWrapper("http://localhost:7200/repositories/WoD-Monument")
    sparql.setQuery(query)
    sparql.setReturnFormat(JSON)
    results = sparql.query().convert()
    rows = []
    for res in results["results"]["bindings"]:
        row = {k: v["value"] for k, v in res.items()}
        rows.append(row)
    return pd.DataFrame(rows)

# --- QUERY 1: FOR THE MAP (Monuments) ---
map_query = """
PREFIX mon: <http://www.semanticweb.org/wod/monuments/>
SELECT ?title ?lat ?lon ?img ?stations WHERE {
    ?m mon:hasTitle ?title ;
       mon:isLocatedIn ?city .
    ?city mon:latitude ?lat ;
          mon:longitude ?lon .
    OPTIONAL { ?city mon:image ?img }
    OPTIONAL { ?city mon:hasNearestStation ?stations }
} LIMIT 2000
"""

# --- QUERY 2: FOR THE SIDEBAR (Gap Analysis) ---
gap_query = """
PREFIX mon: <http://www.semanticweb.org/wod/monuments/>
PREFIX wdt: <http://www.wikidata.org/prop/direct/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX wikibase: <http://wikiba.se/ontology#>

SELECT ?cityName ?monumentCount WHERE {
  {
    SELECT ?city ?insee (COUNT(?m) AS ?monumentCount) WHERE {
        ?m a mon:Monument ; mon:isLocatedIn ?city .
        ?city mon:hasInseeCode ?insee .
        FILTER NOT EXISTS { ?city mon:hasNearestStation ?s }
    } GROUP BY ?city ?insee ORDER BY DESC(?monumentCount) LIMIT 20
  }
  SERVICE <https://query.wikidata.org/sparql> {
      ?wdCity wdt:P374 ?insee ; rdfs:label ?cityName ; wikibase:sitelinks ?pop .
      FILTER(?pop < 90 && LANG(?cityName) = "fr")
  }
} ORDER BY DESC(?monumentCount) LIMIT 18
"""

# Fetch both datasets
df_map = get_data(map_query)
df_gap = get_data(gap_query)

# 4. Main UI Layout
st.title("🇫🇷 Sustainable Tourism & Heritage Dashboard")
col_map, col_stats = st.columns([2.5, 1])

with col_map:
    st.subheader("📍 Interactive Map: Transport Connectivity")
    m = folium.Map(location=[46.2276, 2.2137], zoom_start=6, tiles="cartodbpositron")
    
    for _, row in df_map.iterrows():
        station_text = row.get('stations')
        is_gap = pd.isna(station_text) or str(station_text).lower() == 'nan'
        marker_color = "red" if is_gap else "green"
        station_label = "⚠️ No direct rail access" if is_gap else f"✅ {station_text}"

        popup_content = f"<b>{row['title']}</b><br><hr>"
        if 'img' in row and pd.notna(row['img']):
            popup_content = f"<img src='{row['img']}' width='150'><br>" + popup_content
        popup_content += f"<small><b>Access:</b> {station_label}</small>"
        
        folium.CircleMarker(
            location=[float(row['lat']), float(row['lon'])],
            radius=5, color=marker_color, fill=True, fill_opacity=0.7,
            popup=folium.Popup(popup_content, max_width=200)
        ).add_to(m)
    st_folium(m, width="100%", height=600)

with col_stats:
    st.subheader("📊 Research Insights")
    st.metric(label="Total Monuments Analyzed", value=len(df_map))
    st.divider()
    
    st.markdown("### 🚀 Top 18 Priority Towns")
    st.caption("Cities with high heritage density but ZERO rail access.")

    st.dataframe(
        df_gap[['cityName', 'monumentCount']], 
        hide_index=True, use_container_width=True,
        column_config={
            "cityName": "Commune",
            "monumentCount": "Monuments"
        }
    )
    st.info("💡 **Insight:** These towns are the 'Hidden Gems'. They have the most to gain from new sustainable transport links.")