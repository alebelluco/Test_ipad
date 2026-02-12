import streamlit as st

# Configurazione della pagina per layout wide (meglio su tablet)
st.set_page_config(page_title="Dichiara Produzione", layout="wide")

# Inizializzazione dello stato della sessione pre i contatori
if 'scatole' not in st.session_state:
    st.session_state.scatole = 0
if 'pallet' not in st.session_state:
    st.session_state.pallet = 0
if 'scarti' not in st.session_state:
    st.session_state.scarti = 0

# Titolo App
st.title("🏭 Dichiarazione Produzione")

# Input commessa
col_input, col_reset = st.columns([3, 1])
with col_input:
    commessa = st.text_input("Numero Commessa", placeholder="Scansiona o inserisci commessa...")
with col_reset:
    st.write("") # Spaziatura
    st.write("") 
    if st.button("🔄 Reset Contatori", type="secondary", use_container_width=True):
        st.session_state.scatole = 0
        st.session_state.pallet = 0
        st.session_state.scarti = 0
        st.rerun()

st.divider()

# Layout a 3 colonne per i pulsanti giganti
col1, col2, col3 = st.columns(3)

# Stile CSS per rendere i bottoni più grandi (opzionale, ma aiuta su tablet)
st.markdown("""
<style>
div.stButton > button {
    height: 150px;
    font-size: 30px !important;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

with col1:
    # Pulsante Scatola
    if st.button("📦 SCATOLA", use_container_width=True, key="btn_scatola"):
        st.session_state.scatole += 1
    
    # Display conteggio
    st.markdown(f"<h1 style='text-align: center; color: #1E88E5;'>{st.session_state.scatole}</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Totale Scatole</p>", unsafe_allow_html=True)

with col2:
    # Pulsante Pallet
    if st.button("🏗️ PALLET", use_container_width=True, key="btn_pallet"):
        st.session_state.pallet += 1
    
    # Display conteggio
    st.markdown(f"<h1 style='text-align: center; color: #43A047;'>{st.session_state.pallet}</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Totale Pallet</p>", unsafe_allow_html=True)

with col3:
    # Pulsante Scarti
    if st.button("⚠️ SCARTI", use_container_width=True, key="btn_scarti"):
        st.session_state.scarti += 1
    
    # Display conteggio
    st.markdown(f"<h1 style='text-align: center; color: #E53935;'>{st.session_state.scarti}</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Totale Scarti</p>", unsafe_allow_html=True)

# Footer info
st.divider()
if commessa:
    st.caption(f"Operando sulla commessa: {commessa}")
else:
    st.caption("Nessuna commessa selezionata")
