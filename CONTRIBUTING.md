# Contributing to SAHAYAJ AI

Use a focused branch and open a pull request describing the problem, resulting behavior, validation and known limitations. Keep unrelated changes separate. Follow the existing [local setup](README.md) and [documentation index](docs/README.md).

## Before changing the application

Trace the relevant Flask handler and browser code. Preserve case ownership checks, CSRF validation, private file access and the clinician finalization boundary. Treat uploaded text as untrusted data. Test with synthetic users and reports only.

Do not commit `.env`, session keys, databases, private uploads or real medical records. The demo credentials already in this repository are fictional and only for local use.

## Validation

Run the applicable checks from an installed checkout:

```text
python -m pytest tests -q -p no:cacheprovider
python -m unittest discover -s tests -p test_doc_links.py -v
python tools/check_doc_links.py .
```

The documentation checker and its unit tests require only the standard library. The application suite needs the dependencies in `requirements.txt`. Follow the existing synthetic-workflow CI job for JavaScript syntax checks.

Record actual results and the tested commit. Do not copy an older success report as evidence for new changes. A passing synthetic suite does not prove clinical effectiveness, accessibility conformance, local-model quality or microphone behavior.

## Documentation and demonstrations

Distinguish implemented behavior from proposed work, particularly the SQLite implementation versus a MySQL target. Keep concept images labeled and use genuine synthetic screenshots as demo evidence. Document errors and incomplete paths plainly.

When adding internal Markdown links, use repository-relative paths. Check them locally before opening a PR. The lightweight checker intentionally does not validate external resources or heading anchors, so review those manually when changed.
