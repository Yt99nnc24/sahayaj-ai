# Documentation

## Start here

| Task | Guide |
| --- | --- |
| Install and run locally | [Project README](../README.md) |
| Demonstrate a synthetic consultation | [Demo guide](../DEMO_GUIDE.md) |
| Understand storage, ownership and review | [Architecture](../ARCHITECTURE.md) |
| Configure local assistance | [Offline assistant](../OFFLINE_AI.md) |
| Prepare operator-specific notices | [Policy notes](../POLICY_NOTES.md) |
| Contribute and validate documentation | [Contributing](../CONTRIBUTING.md) |

More detailed packages were proposed in [presentation PR #1](https://github.com/Yt99nnc24/sahayaj-ai/pull/1), [engineering PR #2](https://github.com/Yt99nnc24/sahayaj-ai/pull/2) and [demo-quality PR #3](https://github.com/Yt99nnc24/sahayaj-ai/pull/3). Those links remain useful before or after the packages merge.

## Keep claims tied to code

The current backend uses SQLite. MySQL is a proposed direction requiring implementation and migration. Optional local assistant replies, deterministic report extraction and clinician approval have different responsibilities. Describe each separately and do not infer clinical validation from workflow tests.

## Check internal file links

From the repository root:

```text
python tools/check_doc_links.py .
python -m unittest discover -s tests -p test_doc_links.py -v
```

The checker makes no network requests. It checks inline Markdown file/image links, including encoded or angle-bracketed spaces, and skips code blocks and comments. It verifies target existence and repository containment. It does not validate heading fragments, external URLs, reference-style links or HTML links. CI runs the same local checks.
