import sys
from rag.loader import load_docs
from rag.chunking import chunk_fixed

text = sys.argv[1]
for doc in load_docs():
    for c in chunk_fixed(doc):
        if text in c.text:
            print(f"--- {c.id} ---\n{c.text}\n")