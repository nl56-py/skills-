# skills-

Universal Agent Skills repository.

## Included Skills

### `project-delivery-report`
Step-by-step workflow and Python DOCX generator to scan any software repository, author 7 structured module-wise Markdown handover specifications, and compile an official Nexaform Technologies styled `.docx` Project Delivery Report.

- `SKILL.md` — 4-step structured workflow, company letterhead & design system spec, and verification gates
- `scripts/build_report.py` — Parameterized Python `python-docx` report compiler
- `templates/nexaform_template.docx` — Official Nexaform Technologies letterhead, cover page (logo, wave graphics, Chairman signature, contact icons), headers/footers & sign-off template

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

### `daily-it-brief`
End-to-end multi-agent workflow and Python DOCX generator to search Nepal and global IT, Cybersecurity, AI, and Strategic Technology sources and compile a formatted Nepali Daily IT Brief (`IT_Brief_YYYY_MM_DD.docx` in Bikram Sambat).

- `daily-it-brief/SKILL.md` — 5-step workflow (BS date resolution, 4 parallel research subagents, 8-section Nepali synthesis, DOCX compilation, and verification)
- `daily-it-brief/scripts/generate_brief.py` — Parameterized Python `python-docx` brief compiler
- `daily-it-brief/templates/brief_template.docx` — Reference A4 Nepali brief template with embedded Kokila typography and heading styles

#### Quick Usage
```bash
python daily-it-brief/scripts/generate_brief.py \
  --input "brief_data.json" \
  --template "daily-it-brief/templates/brief_template.docx" \
  --out "IT_Brief_2083_08_28.docx"
```

### `loksewa-gk-current-affairs`
Lok Sewa Aayog (Public Service Commission, Nepal) Section Officer (शाखा अधिकृत) Paper I (GK) — Syllabus **1.8 Major Events and Current Affairs of National and International Importance**.

- `loksewa-gk-current-affairs/SKILL.md` — Master-prompt-driven study & MCQ generation workflow (Master Index first, strict date/source verification, 11-part module format, 25–30 tiered MCQs with separate Answer Keys, 100+ One-Liners, and 7 Final Revision Tools)
- `loksewa-gk-current-affairs/prompts/MASTER_PROMPT.md` — Full Nepali Master Prompt example covering all 13 syllabus areas, national/international current affairs, awards, sports, books/arts, noted personalities, indices, and topper strategy
