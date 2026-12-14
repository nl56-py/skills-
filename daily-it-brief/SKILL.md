---
name: daily-it-brief
description: End-to-end multi-agent workflow and Python DOCX generator to search Nepal and global IT, Cybersecurity, AI, and Strategic Technology sources and compile a formatted Nepali Daily IT Brief (IT_Brief_YYYY_MM_DD.docx in Bikram Sambat). Use when asked to prepare, research, or generate today's daily IT brief.
---

# Daily IT Brief (Nepali) — Multi-Agent Research & DOCX Generation Skill

Follow this 5-step workflow to research the latest 24–48 hours of Nepal and global IT, cybersecurity, AI, and strategic technology developments using parallel subagents and compile a styled Nepali `.docx` brief.

---

## Step 1: Determine Bikram Sambat (BS) Date & Environment

1. **Convert Current Local Date to Bikram Sambat (BS):**
   - Look up or verify today's exact BS date (`YYYY/MM/DD`) via `search_web` (e.g., Hamro Patro / NepCal).
   - Format the Devanagari header date as `मिति: २०८३/MM/DD` and the output filename as `IT_Brief_YYYY_MM_DD.docx` (e.g., `IT_Brief_2083_08_28.docx`).
2. **Verify Python `python-docx`:**
   - Run `python -c "import docx"` to confirm `python-docx` is installed.

---

## Step 2: Deploy Four Parallel Research Subagents

Launch **4 parallel `self` subagents** (inheriting `search_web` access) with distinct roles covering the past **24–48 hours**:

1. **`Nepal Gov IT Researcher`**
   - **Sources:** Onlinekhabar, Setopati, Ekantipur, Ratopati, TechPana, ICTFrame, The Kathmandu Post, The Himalayan Times, The Rising Nepal, MyRepublica, MOCIT, DoIT, NTA, NRB, Nepal Police Cyber Bureau.
   - **Focus:** e-Governance, digital public infrastructure, `.gov.np` cyber incidents, NTA/telecom regulation, digital rights/forensics, and public-sector IT policy.
2. **`Nepal FinTech & Tech Researcher`**
   - **Sources:** TechPana, ICTFrame, TechSathi, Bizmandu, Clickmandu, MeroLagani, ShareSansar, Arthik Abhiyan, Onlinekhabar, Setopati.
   - **Focus:** Banking IT, digital payments (Fonepay, eSewa, Khalti, connectIPS, NepalPay QR, NRB), telecoms (Nepal Telecom, Ncell, ISPs), ride-sharing/e-commerce, crypto enforcement, and private-sector cyber incidents.
3. **`Global Cyber & Vulns Researcher`**
   - **Sources:** The Hacker News, BleepingComputer, CISA KEV/Advisories, SecurityWeek, Dark Reading, KrebsOnSecurity, Ars Technica, The Record, and vendor advisories (Microsoft, Cisco, Fortinet, Palo Alto, Ivanti, SonicWall, VMware, Atlassian).
   - **Focus:** Active zero-days, CISA KEV deadlines, ransomware outbreaks, major data breaches, and npm/PyPI/CI-CD supply-chain attacks (include exact CVE IDs, CVSS scores, affected versions, and mitigations).
4. **`AI & Strategic Tech Researcher`**
   - **Sources:** Reuters, Bloomberg, TechCrunch, The Verge, Wired, Financial Times, Cyberscoop, The Record, Mandiant, Microsoft Threat Intelligence, OpenAI, Anthropic, Google DeepMind, Meta, NVIDIA.
   - **Focus:** Frontier AI releases & safety ratings, AI regulation/summits, data centers & subsea cables, semiconductor supply/export controls, and state-sponsored cyber espionage/sanctions.

**Verification Rule:** Instruct every subagent to return exact headlines, publication dates, source names/URLs, and verified numbers/CVEs only. Never fabricate dates, CVEs, or facts.

---

## Step 3: Synthesize & Structure the 8-Section Nepali Brief

Compile the verified findings into a JSON payload (see schema below) written in clear, formal Nepali prose (preserving technical terms, CVE IDs, and product/agency names in English where standard):

1. **`१. समग्र सारांश`** — Single cohesive executive summary paragraph covering top Nepal & global highlights.
2. **`२. Nepal Government IT`** — Sub-items `क.`, `ख.`, `ग.`... (2–3 concise paragraphs each: event/facts, agencies/numbers, technical/policy implication).
3. **`३. Nepal FinTech, Telecom & Tech`** — Sub-items `क.`, `ख.`, `ग.`...
4. **`४. Global Cyber Security & Vulnerabilities`** — Sub-items `क.`, `ख.`, `ग.`...
5. **`५. AI & Emerging Tech`** — Sub-items `क.`, `ख.`, `ग.`...
6. **`६. Global Tech, Data Centres & Policy`** — Sub-items `क.`, `ख.`, `ग.`...
7. **`७. Strategic Cyber / Intelligence`** — Sub-items `क.`, `ख.`, `ग.`...
8. **`८. सुरक्षा विश्लेषण`** — 4–5 analytical paragraphs with bold English risk-category lead-ins (e.g., `Government Email & APT Risk:`, `Enterprise Server, IIS & Edge Patching:`, `Developer, AI Token & Supply-Chain Risk:`) and actionable Nepali recommendations.

### JSON Payload Schema (`brief_data.json`)

```json
{
  "date_nepali": "२०८३/०८/२८",
  "title": "नेपाल तथा विश्वको IT, Cyber Security, AI एवं Strategic Technology गतिविधि सम्बन्धी दैनिक प्रतिवेदन",
  "summary": "...",
  "sections": [
    {
      "heading": "२. Nepal Government IT",
      "items": [
        {
          "title": "क. ...",
          "paragraphs": ["...", "..."]
        }
      ]
    }
  ],
  "analysis": [
    {
      "lead": "Government Email & APT Risk:",
      "body": "..."
    }
  ]
}
```

---

## Step 4: Compile the Styled `.docx` Deliverable

Run the bundled compiler script with `templates/brief_template.docx` (which preserves A4 page geometry, margins, styles, and embedded **Kokila** fonts: 18pt Bold Headings 1–2, 16pt Bold Heading 3, 16pt Normal body):

```bash
python scripts/generate_brief.py \
  --input "brief_data.json" \
  --template "templates/brief_template.docx" \
  --out "IT_Brief_2083_08_28.docx"
```

---

## Step 5: Verify Output

1. Confirm the output `.docx` exists and is non-empty.
2. Inspect paragraph count and all `Heading 1` / `Heading 2` / `Heading 3` entries via `python-docx` to verify clean structure and zero missing sections.
3. Present a concise summary with a clickable link to the generated `.docx`.
