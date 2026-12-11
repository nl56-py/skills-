# skills-

Universal Agent Skills repository.

## Included Skills

### `project-delivery-report`
Step-by-step workflow and Python DOCX generator to scan any software repository, author 7 structured module-wise Markdown handover specifications, and compile an official Nexaform Technologies styled `.docx` Project Delivery Report.

- `SKILL.md` — 4-step structured workflow & verification checklist
- `scripts/build_report.py` — Parameterized Python `python-docx` report compiler
- `templates/nexaform_template.docx` — Official Nexaform cover page, headers/footers & sign-off template

#### Quick Usage
```bash
python scripts/build_report.py \
  --docs-dir "docs" \
  --out "Project_Delivery_Report.docx" \
  --project-title "Project: <Client> — Official Web Portal, CMS & CRM Suite" \
  --client-short "<Client Short Name>" \
  --client-org "<Client Legal Name>" \
  --client-address "<City, Province, Country>" \
  --domain "www.example.com"
```
