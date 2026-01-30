import streamlit as st
import pandas as pd
import altair as alt
import networkx as nx
from sentence_transformers import SentenceTransformer, util, CrossEncoder
import torch

# --- 1. NEURO-SYMBOLIC CORE ---


class PolicyEngine:
    def __init__(self):
        # Scout (Bi-Encoder) and Analyst (Cross-Encoder)
        self.scout = SentenceTransformer('all-MiniLM-L6-v2')
        self.analyst = CrossEncoder('cross-encoder/nli-deberta-v3-base')
        self.labels = ["CONTRADICTION", "ENTAILMENT", "NEUTRAL"]

    def find_loopholes(self, clauses, threshold=0.5):
        embeddings = self.scout.encode(clauses, convert_to_tensor=True)
        results = []
        
        for i in range(len(clauses)):
            # Fast Symbolic Filter: Vector Similarity
            scores = util.cos_sim(embeddings[i], embeddings)[0]
            for j in range(i + 1, len(clauses)):
                if scores[j] > threshold:
                    # Neural Logic Check
                    logits = self.analyst.predict([(clauses[i], clauses[j])])
                    label_id = logits.argmax()
                    
                    if self.labels[label_id] == "CONTRADICTION":
                        conf = torch.softmax(torch.tensor(logits), dim=0)[label_id].item()
                        results.append({"a": i, "b": j, "conf": conf})
        return results

# --- 2. STREAMLIT UI ---
st.set_page_config(page_title="Loophole Detective", layout="wide")
st.title("🕵️ Policy Loophole Detective")
st.markdown("### *Neuro-Symbolic Conflict Analysis*")

# Sidebar for controls
st.sidebar.header("Configuration")
sim_threshold = st.sidebar.slider("Semantic Similarity Threshold", 0.0, 1.0, 0.45)
min_conf = st.sidebar.slider("Minimum Logic Confidence", 0.0, 1.0, 0.75)

# Input Area
input_text = st.text_area("Paste Policy Clauses (One per line):", 
                         value="Refunds are guaranteed within 30 days.\nAll sales are final and non-refundable.\nEmployees must wear badges.\nContractors are not employees.")
clauses = [line.strip() for line in input_text.split('\n') if line.strip()]

if st.button("Run Neuro-Symbolic Scan"):
    engine = PolicyEngine()
    with st.spinner("Analyzing logical stru ctures..."):
        findings = engine.find_loopholes(clauses, threshold=sim_threshold)
    
    if findings:
        st.success(f"Detected {len(findings)} potential loopholes.")
        
        # --- 3. ALTAIR VISUALIZATION ---
        # Build graph data
        G = nx.Graph()
        for i in range(len(clauses)): G.add_node(i)
        for f in findings: G.add_edge(f['a'], f['b'])
        
        pos = nx.spring_layout(G, k=1.2)
        
        # Prepare DataFrames for Altair
        nodes_df = pd.DataFrame([
            {'id': i, 'x': pos[i][0], 'y': pos[i][1], 'text': clauses[i]} 
            for i in range(len(clauses))
        ])
        
        edges_df = pd.DataFrame([
            {'x': pos[f['a']][0], 'y': pos[f['a']][1], 
             'x2': pos[f['b']][0], 'y2': pos[f['b']][1], 'conf': f['conf']} 
            for f in findings if f['conf'] >= min_conf
        ])

        # Layers
        lines = alt.Chart(edges_df).mark_line(color='red').encode(
            x='x:Q', y='y:Q', x2='x2:Q', y2='y2:Q', strokeWidth=alt.value(3)
        )
        
        points = alt.Chart(nodes_df).mark_circle(size=600, color='#3498db').encode(
            x=alt.X('x:Q', axis=None), y=alt.Y('y:Q', axis=None),
            tooltip=['id', 'text']
        )
        
        labels = points.mark_text(dy=-20, color='white').encode(text='id:O')

        st.altair_chart((lines + points + labels).interactive(), use_container_width=True)

        # --- 4. DATA TABLE ---
        st.write("### Detailed Findings")
        for f in findings:
            if f['conf'] >= min_conf:
                with st.expander(f"Conflict between Clause {f['a']} and {f['b']} ({f['conf']:.1%} Conf)"):
                    st.error(f"**Clause {f['a']}:** {clauses[f['a']]}")
                    st.error(f"**Clause {f['b']}:** {clauses[f['b']]}")
    else:
        st.info("No logical contradictions found with current settings.")