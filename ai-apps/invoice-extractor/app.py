"""Streamlit UI for the PageIndex Page Extract API (invoice schema).

Run:
    export PAGEINDEX_API_KEY=...
    .venv/bin/streamlit run app.py --server.address 127.0.0.1
"""
import json
import os
import tempfile

import pandas as pd
import streamlit as st
from pageindex import PageExtractClient

from invoice_schema import INVOICE_SCHEMA

st.set_page_config(page_title="PageIndex Invoice Extractor", layout="wide")


def run_extract(pdf_bytes: bytes, tier: str, cite: bool) -> dict:
    # The SDK needs a file path; the temp file is removed right after the job.
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
        tmp.write(pdf_bytes)
        path = tmp.name
    try:
        client = PageExtractClient()  # reads PAGEINDEX_API_KEY
        return client.extract(path, INVOICE_SCHEMA, tier=tier, cite_sources=cite)
    finally:
        os.remove(path)


def show_party(title: str, party: dict | None) -> None:
    st.markdown(f"**{title}**")
    st.table(pd.DataFrame([party or {}]).T.rename(columns={0: "value"}).astype(str))


st.title("Invoice Extractor")

if not os.environ.get("PAGEINDEX_API_KEY"):
    st.error("Set the PAGEINDEX_API_KEY environment variable and restart the app.")
    st.stop()

uploaded = st.file_uploader("PDF invoice", type=["pdf"])
opt1, opt2, opt3 = st.columns([1, 2, 1])
tier = opt1.selectbox("Tier", ["standard", "pro", "max"])
cite = opt2.checkbox("Cite sources (page of each list item)", value=True)
go = opt3.button("Extract", type="primary", disabled=uploaded is None)

if go and uploaded is not None:
    with st.spinner("Extracting..."):
        try:
            st.session_state["job"] = run_extract(uploaded.getvalue(), tier, cite)
            st.session_state["name"] = uploaded.name
            st.session_state["pdf"] = uploaded.getvalue()
        except Exception:
            st.session_state.pop("job", None)
            st.error("Extraction failed. Check the PDF and your API key, then try again.")

job = st.session_state.get("job")
if not job:
    st.info("Upload a PDF and click Extract.")
    if uploaded is not None:
        st.pdf(uploaded.getvalue(), height=700)
    st.stop()

result = job["extract_result"]
left, right = st.columns([3, 2])

with left:
    st.subheader(f"Extracted content: {st.session_state['name']}")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Invoice #", result.get("invoice_number") or "-")
    c2.metric("Date", result.get("invoice_date") or "-")
    c3.metric("Due", result.get("due_date") or "-")
    c4.metric("Total", f"{result.get('total')} {result.get('currency') or ''}".strip()
              if result.get("total") is not None else "-")

    v, c = st.columns(2)
    with v:
        show_party("Vendor", result.get("vendor"))
    with c:
        show_party("Customer", result.get("customer"))

    st.markdown("**Line items**")
    items = result.get("line_items") or []
    st.dataframe(pd.DataFrame(items), width="stretch", hide_index=True)

    t1, t2, t3 = st.columns(3)
    t1.metric("Subtotal", result.get("subtotal") if result.get("subtotal") is not None else "-")
    t2.metric("Tax", result.get("tax") if result.get("tax") is not None else "-")
    t3.metric("Total", result.get("total") if result.get("total") is not None else "-")

with right:
    preview_tab, json_tab, sources_tab = st.tabs(["PDF preview", "Raw JSON", "Sources"])
    with preview_tab:
        st.pdf(st.session_state["pdf"], height=700)
    with json_tab:
        st.json(result)
        st.download_button(
            "Download JSON",
            data=json.dumps(result, indent=2),
            file_name="invoice.json",
            mime="application/json",
        )
    with sources_tab:
        metadata = (job.get("extract_metadata") or {}).get("field_metadata")
        if metadata:
            st.json(metadata)
        else:
            st.caption("No source citations returned.")

