"""Offline tests: no API key or internet needed. Run: python -m pytest -q"""
import asyncio
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from chromadb import EmbeddingFunction
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

import config
import eligibility
import rag
from mcp_client.groq_mcp_client import format_answer, was_stated


class FakeEmbedding(EmbeddingFunction):
    def __init__(self):
        pass

    def __call__(self, input):
        return [[float(len(t)), float(t.count("a")), 1.0] for t in input]


def test_upload_dedupe_and_delete(tmp_path):
    col = rag.get_collection(FakeEmbedding(), tmp_path)
    data = (ROOT / "sample_docs" / "gat_academic_rules_summary.pdf").read_bytes()
    assert rag.index_pdf(col, "a.pdf", data)[0] == "added"
    assert rag.index_pdf(col, "copy.pdf", data)[0] == "duplicate of a.pdf"
    hits = rag.search(col, "hostel")
    assert len({h["text"] for h in hits}) == len(hits)
    assert {h["page"] for h in hits} == {1, 2, 3}
    rag.delete_document(col, "a.pdf")
    assert rag.list_documents(col) == {}


def test_eligibility():
    assert eligibility.check(8.0)["status"] == "missing"
    assert eligibility.check(7.0, 0, 75)["status"] == "eligible"
    assert eligibility.check(9.0, 1, 90)["status"] == "not_eligible"
    assert eligibility.check(11, 0, 90)["status"] == "invalid"


def test_guards():
    assert not was_stated("cgpa", 8.0, "am I eligible?")
    assert was_stated("active_backlogs", 0, "I have no backlogs")
    passages = [{"text": "t", "source": "a.pdf", "page": 2}]
    assert "a.pdf, page 2" in format_answer("75% [1]", passages)["answer"]
    assert format_answer("made up [9]", passages)["answer"] == config.NOT_FOUND


def test_mcp_server():
    async def run():
        params = StdioServerParameters(command=sys.executable,
                                       args=[str(ROOT / "mcp_server" / "server.py")])
        async with stdio_client(params) as (r, w), ClientSession(r, w) as s:
            await s.initialize()
            names = {t.name for t in (await s.list_tools()).tools}
            out = await s.call_tool("check_placement_eligibility", {"cgpa": 8})
            return names, out.content[0].text

    names, text = asyncio.run(run())
    assert names == {"search_college_policy", "check_placement_eligibility"}
    assert "missing" in text
