import streamlit as st
from agent import AGENT

st.title("Weather Risk Advisor")
st.caption("Sample data: July 2024")

if q := st.chat_input("Ask about a city's weather risk"):
    st.chat_message("user").write(q)
    with st.spinner("Checking..."):
        res = AGENT.predict({"input": [{"role": "user", "content": q}]})
    st.chat_message("assistant").write(res.output[-1].model_dump()["content"][0]["text"])
    