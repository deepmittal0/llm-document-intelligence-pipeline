# Document Intelligence — Review Routing

![Project illustration](assets/project-illustration.jpg)

## Problem and solution
Routes structured extracted fields to manual review based on confidence and missing values.

## Quick start
Python 3.11+; standard library only.

```bash
python review_routing.py
python -m unittest discover -s tests
```

## Limitations
Consumes pre-extracted data; does not perform OCR, PDF extraction or LLM inference.

All bundled examples are synthetic.
