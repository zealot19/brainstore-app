# HTML document layouts implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans; native implementation, one fresh final review. No independent implementer agents.

**Goal:** HTML and document-specific properties determine actual printed content/layout.
**Architecture:** Reuse DocumentTemplate and its versioned/sandboxed engine. Add a declarative property registry and plain-value context builders; integrate via a Django layout block for existing paper previews and scoped standalone rendering. Isolate HTML/CSS preview and preserve shared print routing.
**Tech Stack:** Django, sandboxed Jinja2, existing JavaScript/CSS; no new dependencies.
**Spec:** ../specs/2026-12-11-html-document-layouts-design.md

## Global constraints

- Preserve company/branch/user scopes and current transaction services.
- No raw model objects or unrestricted query access in user templates.
- Keep default output when no HTML layout exists; templates control the full custom page.
- Reuse save/version/restore and ADMIN.modeles privileges.
- No real printing, funds, notifications or production migrations.

## Review focus

- Other-company/module/header/footer templates must never be rendered.
- Layout preview CSS/scripts must not affect the ERP or fetch external resources.
- Preview, canonical output and browser/local-agent print must agree.
- Optional fields, long rows, accents, QR and variable paper heights must survive.
- Every advertised document type needs actual runtime wiring, not catalogue-only support.

## Task1 — rendering foundation

Files: documents/layouts.py, layout_context.py, services.py, tests/test_html_layouts.py, templatetags/document_layouts.py.
- [x] RED tests for per-type data, scoped resolution, custom layout replacing default, no raw models and safe formatting.
- [x] Implement registry, synthetic samples, starter HTML, context builders, full-page shell and isolated preview transport.
- [x] GREEN foundation tests; commit/push.

## Task2 — actual document integrations

Files: documents/printing.py; relevant transport/courier/trips/treasury/stats/Business/accounting/HR/payroll templates/views; ui/printing.js.
- [x] RED tests proving edited HTML changes real ticket and other-module outputs, including line collections and scope rejection.
- [x] Wire every registry type to existing authorized context, including canonical/standalone/batch paths.
- [x] Verify default fallback and print protocol tests; commit/push.

## Task3 — usable HTML editor and verification

Files: documents/screens.py, forms.py, views.py, urls.py, editor/catalogue templates, HTML editor JS, ui registry/CSS; tests and docs.
- [x] RED tests for catalogue permissions, property reference, syntax validation and saved/restored output.
- [x] Implement catalogue, starter creation, grouped properties, isolated live preview and history.
- [x] Browser: create ticket layout selecting/reordering fields with bold/columns, save/reload, preview/actualPDF, another module, mobile; no hardware.
- [x] Relevant Python/Node/system/migration checks; fresh review and fix material findings.
- [x] Document usage/evidence, commit/push and verify remote.

Ruling: the user explicitly selected HTML and has already authorized implementation choices and fixes; proceed without reopening approach approval. Work in the parent-tracked repository, preserving the unrelated dirty MOGHAMO evidence.

## Completion — 13 December 2026

Foundation committed/pushed as `bd5721e`; editor and runtime integrations as `d8b1394`. Tasks 2 and 3 implementation were committed together because the preview transport and actual print routing need the same HTML marker/runtime. One fresh review completed; its six material findings were corrected and regression-tested. No implementer subagents were used.

Full suite at d8b1394: 525 passed, 4 PostgreSQL-only skips. Documents after semantic HTML preservation: 73 passed; final helper/semantic check: 7 passed. JavaScript: 28 passed. Django system check clean; no migration drift. Browser verified MOGHAMO ticket and commercial invoice with real QA properties and PDFs, editor property insertion/reload/local restore, and mobile width. Saved-version restoration also verified through the browser. Final visual correction preserves safe semantic grouping tags in both ERP and helper instead of flattening sections. No physical print or production deployment. See `../../html-document-layouts/README.md` for usage and evidence.
