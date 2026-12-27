
import streamlit as st
import pandas as pd
from Bio.Seq import Seq

st.set_page_config(
    page_title="BioLens | Bioinformatics Toolkit",
    page_icon="🧬",
    layout="wide"
)

st.title("🧬 BioLens")
st.subheader("Open-Source Bioinformatics Toolkit")

st.write(
    "A simple platform for biological sequence analysis."
)

st.sidebar.title("BioLens Tools")

tool = st.sidebar.radio(
    "Choose Analysis",
    [
        "DNA Analysis",
        "GC Content",
        "Reverse Complement",
        "DNA Translation"
    ]
)

sequence_input = st.text_area(
    "Enter DNA sequence",
    placeholder="ATGCGTACGTAGCTAGCTAA"
)

def clean_sequence(raw):
    lines = [
        line.strip()
        for line in raw.splitlines()
        if line.strip() and not line.startswith(">")
    ]
    return "".join(lines).upper().replace(" ", "")

sequence = clean_sequence(sequence_input)

if sequence:

    if not set(sequence).issubset(set("ACGTN")):
        st.error("Invalid DNA sequence. Use A, T, G, C or N.")

    else:
        dna = Seq(sequence)
        length = len(sequence)
        known_bases = length - sequence.count("N")

        gc = (
            (sequence.count("G") + sequence.count("C"))
            / known_bases * 100
            if known_bases else 0
        )

        if tool == "DNA Analysis":

            st.header("Sequence Analysis")

            col1, col2 = st.columns(2)

            col1.metric("Sequence Length", f"{length} bp")
            col2.metric("GC Content", f"{gc:.2f}%")

            composition = pd.DataFrame({
                "Nucleotide": ["A", "T", "G", "C", "N"],
                "Count": [
                    sequence.count(base)
                    for base in ["A", "T", "G", "C", "N"]
                ]
            })

            st.bar_chart(
                composition.set_index("Nucleotide")
            )

            st.dataframe(composition, hide_index=True)

        elif tool == "GC Content":

            st.header("GC Content Analysis")
            st.metric("GC Content", f"{gc:.2f}%")

        elif tool == "Reverse Complement":

            result = str(dna.reverse_complement())

            st.header("Reverse Complement")
            st.code(result)

            st.download_button(
                "Download Result",
                result,
                file_name="reverse_complement.txt"
            )

        elif tool == "DNA Translation":

            protein = str(
                dna[:length - length % 3].translate()
            )

            st.header("Protein Translation")
            st.code(protein)

            st.download_button(
                "Download Protein",
                protein,
                file_name="protein.txt"
            )

else:
    st.info("Enter a DNA sequence to begin.")

st.sidebar.markdown("---")
st.sidebar.caption("BioLens | Open Source")
