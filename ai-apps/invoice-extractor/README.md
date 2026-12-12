# PageIndex Page Extract: Invoice Extractor

A small Streamlit app that uploads a PDF invoice, extracts structured fields with the PageIndex **Page Extract API**, and shows the result next to a preview of the PDF.

## What Page Extract does

Page Extract reads a PDF and returns JSON that matches a schema you provide. There is no OCR step, chunking or vector database.

- **Schema:** a JSON Schema dict or a Pydantic model. The field `description` values are the instructions, so say what each field is and the form you want (for example "as YYYY-MM-DD").
- **Missing values:** make fields nullable (`"type": ["string", "null"]`). Values the document doesn't give come back as `null`, never invented.
- **Arrays:** every row comes back, in printed order, across pages.
- **Tiers:** `standard` (default), `pro` ($0.05 per page) and `max` ($0.10 per page, highest accuracy).
- **Citations:** `cite_sources=True` adds the page of each list item to `job["extract_metadata"]["field_metadata"]`.
- **Jobs:** a job is charged only when it completes. A failed or cancelled job costs nothing. Jobs and results are deleted 7 days after they end.
- **Uploaded PDFs:** a PDF sent with the job is read for that job only and deleted 48 hours later. It is not kept as a document, so extracting the same file twice is billed twice.

Docs: https://pageindex.ai/docs/extract/quick-start

## Project files

| File | Purpose |
|---|---|
| [`app.py`](app.py) | The Streamlit UI. |
| [`invoice_schema.py`](invoice_schema.py) | `INVOICE_SCHEMA`, the JSON Schema used for extraction. |
| [`requirements.txt`](requirements.txt) | Pinned dependencies. |
| [`.env.example`](.env.example) | Template for the API keys. |

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
export PAGEINDEX_API_KEY="..."   # create one at https://developer.pageindex.ai/api-keys
```

Keep the key in the environment. Never put it in source or commit it.

## Run

```bash
.venv/bin/streamlit run app.py --server.address 127.0.0.1
```

1. Upload a PDF invoice. A preview appears under the uploader.
2. Choose a tier and whether to cite sources, then click **Extract**.
3. The left column shows the invoice fields, vendor and customer, line items and totals. The right column has tabs for the PDF preview, the raw JSON (with a download button) and the sources.

## Use it from Python

```python
from pageindex import PageExtractClient
from invoice_schema import INVOICE_SCHEMA

client = PageExtractClient()  # reads PAGEINDEX_API_KEY
job = client.extract("invoice.pdf", INVOICE_SCHEMA, tier="standard", cite_sources=True)
print(job["extract_result"])
```

`extract()` accepts a PDF path or the `doc_id` of an uploaded document, and waits for the result. Other options:

- `pages="1-3"` reads only those pages.
- `system_prompt="..."` adds whole-document notes such as units.
- `wait=False` returns a pending job. Call `client.wait_extract(job["id"])` later.
- `persist_results=True` keeps the job until you call `delete_extract`.

To extract from the same file more than once, upload it once and reuse its `doc_id`:

```python
from pageindex import PageSearchClient

doc_id = PageSearchClient().upload("invoice.pdf")["doc_id"]
job = client.extract(doc_id, INVOICE_SCHEMA)
```

## Customizing the schema

Edit [`invoice_schema.py`](invoice_schema.py), or pass a different schema to `extract()`.

- Put the details in each field's `description`.
- List only the fields that must exist under `required`. The current ones are `invoice_number`, `vendor` and `line_items`.
- Use `["number", "null"]` for amounts that may be missing.
