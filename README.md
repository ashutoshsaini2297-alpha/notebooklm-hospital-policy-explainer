# Hospital Policy Explainer — NotebookLM Companion Prototype

**Course:** Prompt Engineering, AI & ML for Healthcare Managers | MBA Healthcare Management  
**Purpose:** Demonstrate source-grounded explanation and abstention for non-clinical hospital policy questions.

## What this repository actually does
This repository contains a small local Python retrieval baseline over a fixed, synthetic policy pack. It is **not a NotebookLM integration**, does not call a hosted LLM, and does not access live hospital policies. Use NotebookLM separately by uploading approved source documents and checking its citations.

## Run
```bash
python -m unittest -v
python demo.py
```

## Demonstration questions
- “Where do I register for OPD?”
- “How do I confirm an appointment?”
- “What is the hospital privacy rule?”
- “What is the cafeteria menu?” (should abstain)

## Evaluation and learning
The tests check a supported question, source labelling and unsupported-question abstention. For a stronger academic evaluation, add a larger question set, expected source IDs, ambiguous questions, paraphrases, and human scoring for retrieval precision and answer faithfulness.

## Limitations and governance
The current keyword-overlap baseline is not semantic search or a production RAG system. The policy statements are synthetic teaching examples. It must not be used for clinical advice or live operational decisions. Replace them only with current, approved, access-controlled documents and a documented owner/review date.
