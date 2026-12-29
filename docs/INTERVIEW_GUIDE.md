# How it works
1. **Upload:** pypdf reads each page; text is cut into overlapping chunks; ChromaDB stores each chunk as an embedding (numbers that capture meaning) with file and page.
2. **Route:** Groq reads your question and recent chat, then picks an MCP tool.
3. **Run:** the MCP server (a separate process, talking over stdio) runs the tool.
4. **Answer:** for policy questions, Groq answers only from the retrieved passages. Python turns its [1] citations into file and page.

# Test questions (upload sample_docs/gat_academic_rules_summary.pdf)
| Ask | Expected |
|---|---|
| What is the minimum attendance? | 85% per course, page 1 |
| Can shortage be condoned? (follow-up) | Up to 10% in special cases, never below 75%, page 1 |
| What CGPA is needed for distinction? | 7.0 or above, page 2 |
| How many credits for B.E.? | 160 (lateral 120), page 2 |
| How do I get Honours? | From 5th sem, CGPA 7.50, 18+ MOOC credits, page 3 |
| What are the hostel timings? | Not found in the documents |
| Am I eligible for placements? | Asks for CGPA, backlogs, attendance |
| CGPA 8, no backlogs, attendance 80 | Eligible |
| CGPA 6.8, no backlogs, attendance 90 | Not eligible (CGPA) |

# Interview questions
1. **What is RAG?** Retrieve relevant text first, then let the model answer from it. Like an open-book exam.
2. **Why not send the whole PDF?** It costs more tokens, is slower, and hits free-tier limits.
3. **Why overlap chunks?** So a rule split at a boundary still appears whole in one chunk.
4. **What is MCP?** A standard way for AI apps to discover and call tools, like a common charging port for tools.
5. **Why MCP and not plain functions?** For one app, functions are enough. MCP lets other clients reuse the same tools; the cost is an extra process.
6. **How do you reduce hallucination?** Temperature 0, passages-only prompt, and answers without a valid citation are rejected. A wrong citation is still possible.
7. **Why is eligibility in plain Python?** Rules must be exact and testable. The model only collects the values, and a guard drops numbers you never typed.
8. **How do follow-ups work?** The last 6 messages go to the router, which rewrites the question to stand alone.
9. **How do you avoid duplicates?** File hash for re-uploads, text hash for chunk IDs, and repeated text removed from search results.
10. **What would you improve?** OCR for scanned PDFs, a re-ranker, user logins, an evaluation set, and a long-running MCP server instead of one per question.
