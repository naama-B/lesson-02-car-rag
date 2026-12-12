from rag.loader import load_docs
from rag.chunking import chunk_by_headings
from rag.answer import Answer, Citation, verify_citations

chunks = [c for d in load_docs() for c in chunk_by_headings(d) if d.id == "of-210-city"]
answer = Answer(
    answer="בדיקה",
    insufficient_context=False,
    citations=[
        Citation(chunk_id="of-210-city#1", quote="| צריכת דלק משולבת | 18.5 ק״מ לליטר |"),
        Citation(chunk_id="of-210-city#1", quote="צריכת דלק   משולבת\n| 18.5"),
        Citation(chunk_id="of-210-city#1", quote="צריכת דלק משולבת | 25 ק״מ לליטר"),
        Citation(chunk_id="of-999#0", quote="18.5"),
    ],
)
bad = verify_citations(answer, chunks)
for i, c in enumerate(answer.citations, 1):
    print(i, "BAD" if c in bad else "OK ", c.chunk_id, repr(c.quote))