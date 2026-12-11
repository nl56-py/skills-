---
name: project-delivery-report
description: Step-by-step workflow and generator to scan any software repository, author 7 structured module-wise Markdown handover specifications, and compile an official Nexaform Technologies styled .docx Project Delivery Report. Use when asked to create a final project delivery report, technical handover document, or client deliverable .docx/.md suite.
---

# Project Delivery Report & Technical Handover Skill

Follow this 4-step, structure-first workflow to produce an enterprise-grade **Official Project Delivery Report** (`.md` module suite + styled `.docx` deliverable) from any live codebase.

---

## Step 1: Full Repository & Live Infrastructure Audit

Before writing any documentation, scan the target repository thoroughly so zero features, routes, tables, or security controls are missed or fabricated:

1. **Stack & Dependencies:** Read `package.json` (or `pyproject.toml` / `pubspec.yaml`) for exact framework, runtime, UI, validation, and database package versions.
2. **Routes & Components:** List all public pages, dynamic routes, forms, and Admin/CMS modules (`src/app/`, `src/components/`).
3. **API & Backend Handlers:** List every `/api/**` route, HTTP methods, validation schemas, rate limiters, and role/auth guards.
4. **Database & Storage:** Inspect all SQL migrations (`supabase/migrations/` or Prisma/Drizzle schemas) for table names, columns, constraints, indexes, and RLS policies.
5. **Security & SEO/AEO/GEO Config:** Inspect `next.config.*` (security headers, image config), `auth` / `rbac` helpers, `sitemap.ts`, `robots.ts`, `llms.txt`, and JSON-LD builders.
6. **Client Institutional Details:** Confirm the exact client organization name, headquarters address, registration numbers, contact channels, and canonical production domain.

---

## Step 2: Author the 7 Module-Wise Markdown Specifications (`docs/`)

Create **7 numbered Markdown files** in `docs/` using descriptive, enterprise-grade prose, shaded-ready metadata headers, structured tables, and ASCII architecture/wireframe diagrams. **Always load these 7 files in exact numerical order** (ignore older planning notes in `docs/`):

1. **`01_EXECUTIVE_SUMMARY_AND_SCOPE.md`** *(Always Page 2 — immediately after Cover Page)*
   - Metadata block (`Document Identification`, `Project Name`, `Client Organization`, `Lead Technology Partner`, `Live Production URL`, `Administrative Gateway`, `Release Version`, `Release Date`).
   - `## 1. Executive Summary` — Client background, business problem solved, and 4 numbered strategic pillars + 3-tier **System Architecture ASCII diagram**.
   - `## 2. Project Scope & Delivered Work Breakdown Structure` — Full WBS table (`Scope Module | Architectural & Functional Deliverable | Operational Status`).
   - `## 3. Technology Stack & Component Justification` — Frontend, Backend/DB/Auth, Network/Deployment.
   - `## 4. Client Institutional Profile` — Registration details, headquarters, contacts, canonical domain.

2. **`02_ARCHITECTURE_AND_DATABASE_SPEC.md`**
   - Cloud Architecture ASCII diagram, Caching/Revalidation strategy, complete Database Schema across all migrations, and full API Route Matrix table (`Endpoint | Methods | Authorization | Functional Responsibility`).

3. **`03_FEATURE_SPECIFICATION_AND_MATRIX.md`**
   - Two-surface architecture overview, detailed breakdown of every Public Portal module, and complete Admin Command Center capability table (`Module | Component | Core Administrative Capabilities`).

4. **`04_SECURITY_AND_OWASP_COMPLIANCE.md`**
   - Defense-in-depth principles, full **OWASP Top 10 Compliance Matrix** (`A01`–`A10` with concrete code/file mitigations), and Role-Based Access Control (RBAC) matrix.

5. **`05_SEO_AEO_GEO_SPECIFICATION.md`**
   - Technical SEO (`sitemap.xml`, `robots.txt`, canonicals, OpenGraph), Unified JSON-LD `@graph` schemas, **Answer Engine Optimization (AEO) Query-Response Matrix**, and Generative Engine Optimization (`llms.txt`).

6. **`06_ADMIN_PANEL_OPERATOR_MANUAL.md`**
   - Role-based sign-in guide, **Admin Console ASCII HUD Wireframe**, step-by-step CRM & Drawer workflow, and numbered visual CMS editor instructions.

7. **`07_LIMITATIONS_MAINTENANCE_AND_HANDOVER.md`**
   - Cloud dependencies & operational ceilings, live verification summary, monthly backup & quarterly credential rotation protocols, Legal Disclaimer of Warranty & Limitation of Liability, and Formal Technical Handover Acceptance.

---

## Step 3: Compile the Styled `.docx` Delivery Report

Run the bundled generator script `scripts/build_report.py` with `templates/nexaform_template.docx`:

```bash
python "<SKILL_DIR>/scripts/build_report.py" \
  --docs-dir "docs" \
  --out "Project_Delivery_Report.docx" \
  --project-title "Project: <Client Name> — Official Web Portal, CMS & CRM Suite" \
  --client-role "Executive Leadership & Management" \
  --client-org "<Client Legal Name>" \
  --client-address "<City, Province, Country>" \
  --domain "www.example.com"
```

### What `build_report.py` Enforces Automatically (Company Letterhead & Design System)
- **Official Company Letterhead & Cover Page (`templates/nexaform_template.docx`, Section 0):** Preserves the Nexaform Technologies Pvt. Ltd. top-right logo, top-left & bottom-right cyan/gray wave corner graphics, Chairman (`Shristi Acharya`) signature block, and contact icon stack (`9868731607`, `www.nexa-form.com`, `info@nexa-form.com`, `Gatthaghar-03, Bhaktapur`), while updating only the project title and client block in-place.
- **Running Letterhead Header & Footer (Section 1):** Updates the running header (`Nexaform Technologies | Project Deliverable Report — <Client>`) and confidentiality footer (`Confidential & Institutional Handover — <domain>`).
- **Exact Brand Color & Typography System:**
  - **Module Titles:** Deep Navy (`#101F46`), `16.5pt` Bold Uppercase (`Calibri`)
  - **Section Headings (`H2`):** Amber/Gold (`#B45309`), `13pt` Bold
  - **Subsection Headings (`H3`):** Deep Navy (`#101F46`), `10.5pt` Bold
  - **Body & Inline Formatting:** Slate (`#1E293B`) `10pt` prose (`1.24` line height), `Consolas` crimson (`#9F2D18`) inline code, and sky-blue (`#0284C7`) underlined URLs
  - **Metadata Callout Boxes:** Shaded `#F1F5F9` background with a `3pt` `#1A2B5F` left accent border
  - **ASCII Architecture & HUD Boxes:** Shaded `#F8FAFC` bordered blocks in `Consolas 7.5pt`
  - **Styled Data Tables:** Navy (`#1A2B5F`) repeating header row, `#F8FAFC` alternating zebra rows, `#CBD5E1` borders, and green (`#15803D`) bold status badges (`Complete & Live`, `COMPLIANT`, `PASS`)
- **Clean Signatories Block:** Rebuilds the final two-party acceptance table at the paragraph level (preserving Nexaform's Chairman signature on the left and populating the exact Client legal name, signatory title, and headquarters address on the right).

---

## Step 4: Mandatory Verification Checklist

Before delivering the `.docx` to the client, run a quick Python verification on the output file:
1. **Executive Summary First:** Confirm the first paragraph after the cover page is `PROJECT DELIVERABLE REPORT & EXECUTIVE SUMMARY` followed by `1. Executive Summary`.
2. **Zero Unparsed Tables:** Confirm `0` paragraphs start with `|` (`raw_pipes == 0`).
3. **Signatories Accuracy:** Print `d.tables[-1]` cell paragraphs and verify the client organization name, signatory title, and city/address match the client (and zero leftover template text remains).
