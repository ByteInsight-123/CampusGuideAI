import asyncio
import time

import streamlit as st

import config
import rag
import ui
from mcp_client.groq_mcp_client import ask_campusguide

log = config.setup_logging().getChild("app")
WELCOME = "Welcome to CampusGuide AI. Ask me about your college policies and rules."
AVATARS = {"user": "🧑‍🎓", "assistant": "📘"}
EXAMPLES = ["What is the minimum attendance required?",
            "Am I eligible for placements?",
            "What CGPA is needed for distinction?"]

st.set_page_config(page_title="CampusGuide AI", page_icon="🎓")


@st.cache_resource(show_spinner="Loading the document database...")
def get_collection():
    return rag.get_collection()


def reset_chat():
    st.session_state.messages = [{"role": "assistant", "content": WELCOME}]


if "messages" not in st.session_state:
    reset_chat()
collection = get_collection()

with st.sidebar:
    st.header("Your documents")
    files = st.file_uploader("Upload rulebook PDFs", type=["pdf"], accept_multiple_files=True)
    if st.button("Process documents", disabled=not files, type="primary"):
        for file in files:
            try:
                with st.spinner(f"Reading {file.name}..."):
                    status, count = rag.index_pdf(collection, file.name, file.getvalue())
                if status == "added":
                    st.success(f"{file.name}: added {count} chunks.")
                elif status == "empty":
                    st.warning(f"{file.name}: no text found. It may be a scanned PDF.")
                else:
                    st.info(f"{file.name}: skipped, {status}.")
            except Exception:
                log.exception("Could not process %s", file.name)
                st.error(f"{file.name}: could not be read. Check it isn't damaged or locked.")

    saved = rag.list_documents(collection)
    st.divider()
    if saved:
        st.caption(f"{len(saved)} document(s) ready")
    if not saved:
        st.info("No documents yet. Upload a PDF to get started.")
    for name, count in sorted(saved.items()):
        left, right = st.columns([4, 1])
        left.write(f"{name} ({count} chunks)")
        if right.button("✕", key=f"del_{name}", help=f"Remove {name}"):
            rag.delete_document(collection, name)
            reset_chat()  # old answers may quote the deleted file
            st.rerun()
    st.divider()
    st.button("Clear chat", on_click=reset_chat)
    st.download_button(
        "Download chat",
        "\n\n".join(f"{m['role']}: {m['content']}" for m in st.session_state.messages),
        file_name="campusguide_chat.txt")

ui.header(len(st.session_state.messages) == 1)
if not saved:
    st.info("Start by uploading a rulebook PDF in the sidebar, then press Process documents.")

for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar=AVATARS[message["role"]]):
        st.markdown(message["content"])
        ui.show_sources(message.get("sources"))

picked = None
if len(st.session_state.messages) == 1:
    for column, example in zip(st.columns(len(EXAMPLES)), EXAMPLES):
        if column.button(example, use_container_width=True):
            picked = example

question = st.chat_input("Ask about your college...", max_chars=500) or picked

if question:
    history = st.session_state.messages[1:]  # skip the welcome text
    with st.chat_message("user", avatar=AVATARS["user"]):
        st.markdown(question)
    with st.chat_message("assistant", avatar=AVATARS["assistant"]):
        box = st.empty()
        box.markdown(ui.DOTS, unsafe_allow_html=True)
        try:
            result = asyncio.run(asyncio.wait_for(
                ask_campusguide(question, history), config.ANSWER_TIMEOUT))
        except asyncio.TimeoutError:
            result = {"answer": "That took too long. Please try again.", "sources": []}
        except Exception:
            log.exception("Question failed")
            result = {"answer": "Something went wrong. Please try again.", "sources": []}
        words = result["answer"].split(" ")  # typing effect
        for i in range(1, len(words)):
            box.markdown(" ".join(words[:i]) + " ▌")
            time.sleep(min(0.03, 1.5 / len(words)))
        box.markdown(result["answer"])
        ui.show_sources(result["sources"])
    st.session_state.messages += [
        {"role": "user", "content": question},
        {"role": "assistant", "content": result["answer"], "sources": result["sources"]}]
