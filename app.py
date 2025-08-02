import streamlit as st
import pandas as pd
from rdkit import Chem
from rdkit.Chem import Draw
from io import BytesIO
import base64

# Load your antidepressant drug CSV data
df = pd.read_csv("PubChem_compound_text_antidepressant drugs.csv")

def mol_to_image(smiles):
    try:
        mol = Chem.MolFromSmiles(smiles)
        img = Draw.MolToImage(mol, size=(300, 300))
        buf = BytesIO()
        img.save(buf, format="PNG")
        byte_img = buf.getvalue()
        encoded = base64.b64encode(byte_img).decode("utf-8")
        return f"<img src='data:image/png;base64,{encoded}' width='300'>"
    except:
        return "Image not available"

st.set_page_config(page_title="Antidepressant Drug Explorer", layout="wide")

# Session state to toggle views
if "show_details" not in st.session_state:
    st.session_state.show_details = False
if "selected_drug" not in st.session_state:
    st.session_state.selected_drug = ""

st.title("💊 Antidepressant Drug Explorer")

if not st.session_state.show_details:
    st.markdown("""
    Welcome to the Antidepressant Drug Explorer. Search for antidepressant compounds using their **name** or **SMILES** string.

    Antidepressants are medications primarily used to treat **major depressive disorder** and other conditions like anxiety, chronic pain, and some hormonal disorders. Since their discovery in the 1950s, antidepressants have evolved through generations—from **tricyclic antidepressants** (TCAs) and **monoamine oxidase inhibitors** (MAOIs) to modern **SSRIs** and **SNRIs**.
    """)

    query = st.text_input("🔍 Enter Drug Name or SMILES")

    if query:
        results = df[df["Name"].str.contains(query, case=False, na=False) | df["SMILES"].str.contains(query, case=False, na=False)]

        if not results.empty:
            drug_names = results['Name'].tolist()
            selected_drug = st.selectbox("Select a drug to view details:", drug_names)

            if st.button("🔬 View Details"):
                st.session_state.selected_drug = selected_drug
                st.session_state.show_details = True
                st.rerun()
        else:
            st.error("No matching antidepressant drug found. Try another keyword or SMILES.")

else:
    selected_row = df[df['Name'] == st.session_state.selected_drug].iloc[0]

    st.button("⬅️ Back to Search", on_click=lambda: st.session_state.update({"show_details": False, "selected_drug": ""}))

    st.header(f"🧪 {selected_row['Name']}")

    col_img, col_info = st.columns([1, 2])
    with col_img:
        st.markdown(mol_to_image(selected_row['SMILES']), unsafe_allow_html=True)
    with col_info:
        st.markdown(f"**IUPAC Name:** {selected_row.get('IUPAC_Name', 'NA')}")
        st.markdown(f"**SMILES:** {selected_row.get('SMILES', 'NA')}")
        st.markdown(f"**InChIKey:** {selected_row.get('InChIKey', 'NA')}")

    tabs = st.tabs(["Molecular Properties", "Bonding", "Stereochemistry", "References"])

    with tabs[0]:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"**Molecular Formula:** {selected_row.get('Molecular_Formula', 'NA')}")
            st.markdown(f"**Molecular Weight:** {selected_row.get('Molecular_Weight', 'NA')}")
            st.markdown(f"**Exact Mass:** {selected_row.get('Exact_Mass', 'NA')}")
            st.markdown(f"**Monoisotopic Mass:** {selected_row.get('Monoisotopic_Mass', 'NA')}")
            st.markdown(f"**Charge:** {selected_row.get('Charge', 'NA')}")
        with col2:
            st.markdown(f"**XLogP:** {selected_row.get('XLogP', 'NA')}")
            st.markdown(f"**Polar Area:** {selected_row.get('Polar_Area', 'NA')}")
            st.markdown(f"**Complexity:** {selected_row.get('Complexity', 'NA')}")
            st.markdown(f"**Heavy Atom Count:** {selected_row.get('Heavy_Atom_Count', 'NA')}")
            st.markdown(f"**Covalent Unit Count:** {selected_row.get('Covalent_Unit_Count', 'NA')}")

    with tabs[1]:
        st.markdown(f"**H-Bond Donor Count:** {selected_row.get('H-Bond_Donor_Count', 'NA')}")
        st.markdown(f"**H-Bond Acceptor Count:** {selected_row.get('H-Bond_Acceptor_Count', 'NA')}")
        st.markdown(f"**Rotatable Bond Count:** {selected_row.get('Rotatable_Bond_Count', 'NA')}")

    with tabs[2]:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"**Total Atom Stereo Count:** {selected_row.get('Total_Atom_Stereo_Count', 'NA')}")
            st.markdown(f"**Defined Atom Stereo Count:** {selected_row.get('Defined_Atom_Stereo_Count', 'NA')}")
            st.markdown(f"**Undefined Atom Stereo Count:** {selected_row.get('Undefined_Atom_Stereo_Count', 'NA')}")
        with col2:
            st.markdown(f"**Total Bond Stereo Count:** {selected_row.get('Total_Bond_Stereo_Count', 'NA')}")
            st.markdown(f"**Defined Bond Stereo Count:** {selected_row.get('Defined_Bond_Stereo_Count', 'NA')}")
            st.markdown(f"**Undefined Bond Stereo Count:** {selected_row.get('Undefined_Bond_Stereo_Count', 'NA')}")

    with tabs[3]:
        st.markdown(f"**Linked PubChem Literature Count:** {selected_row.get('Linked_PubChem_Literature_Count', 'NA')}")
        st.markdown(f"**Linked PubChem Patent Count:** {selected_row.get('Linked_PubChem_Patent_Count', 'NA')}")
        st.markdown(f"**Linked PubChem Patent Family Count:** {selected_row.get('Linked_PubChem_Patent_Family_Count', 'NA')}")
        st.markdown(f"**MeSH Headings:** {selected_row.get('MeSH_Headings', 'NA')}")
        st.markdown(f"**Annotation Content:** {selected_row.get('Annotation_Content', 'NA')}")
        st.markdown(f"**Annotation Type Count:** {selected_row.get('Annotation_Type_Count', 'NA')}")
