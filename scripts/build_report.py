import argparse
import copy
import os
import re
import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor
from docx.table import Table

NAVY = RGBColor(0x10, 0x1F, 0x46)
AMBER = RGBColor(0xB4, 0x53, 0x09)
SLATE = RGBColor(0x1E, 0x29, 0x3B)
GREEN = RGBColor(0x15, 0x80, 0x3D)
CRIMSON = RGBColor(0x9F, 0x2D, 0x18)
BODY_FONT = 'Calibri'

REPORT_MODULES = [
    '01_EXECUTIVE_SUMMARY_AND_SCOPE.md',
    '02_ARCHITECTURE_AND_DATABASE_SPEC.md',
    '03_FEATURE_SPECIFICATION_AND_MATRIX.md',
    '04_SECURITY_AND_OWASP_COMPLIANCE.md',
    '05_SEO_AEO_GEO_SPECIFICATION.md',
    '06_ADMIN_PANEL_OPERATOR_MANUAL.md',
    '07_LIMITATIONS_MAINTENANCE_AND_HANDOVER.md',
]


def set_cell_shading(cell, hex_color):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=90, bottom=90, left=130, right=130):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, color='CBD5E1', sz='4'):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def replace_paragraph_text_preserve_style(p, new_text):
    if p.runs:
        p.runs[0].text = new_text
        for r in p.runs[1:]:
            r.text = ''
    else:
        p.add_run(new_text)


def add_inline_formatted_runs(p, text, base_size=10, base_color=SLATE):
    tokens = re.split(r'(\*\*[^*]+\*\*|`[^`]+`|https?://[^\s)]+)', text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith('**') and tok.endswith('**'):
            r = p.add_run(tok[2:-2].replace('`', ''))
            r.bold = True
            r.font.name = BODY_FONT
            r.font.size = Pt(base_size)
            r.font.color.rgb = NAVY if ':' in tok else base_color
        elif tok.startswith('`') and tok.endswith('`'):
            r = p.add_run(tok[1:-1])
            r.font.name = 'Consolas'
            r.font.size = Pt(max(8, base_size - 1))
            r.font.color.rgb = CRIMSON
        elif tok.startswith('http://') or tok.startswith('https://'):
            r = p.add_run(tok)
            r.font.name = BODY_FONT
            r.font.size = Pt(base_size)
            r.font.color.rgb = RGBColor(0x02, 0x84, 0xC7)
            r.underline = True
        else:
            r = p.add_run(tok)
            r.font.name = BODY_FONT
            r.font.size = Pt(base_size)
            r.font.color.rgb = base_color


def add_module_title(doc, title_text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(title_text.upper())
    r.bold = True
    r.font.name = BODY_FONT
    r.font.size = Pt(16.5)
    r.font.color.rgb = NAVY
    return p


def add_h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(13)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.name = BODY_FONT
    r.font.size = Pt(13)
    r.font.color.rgb = AMBER
    return p


def add_h3(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.name = BODY_FONT
    r.font.size = Pt(10.5)
    r.font.color.rgb = NAVY
    return p


def add_meta_box(doc, lines):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.6)
    set_cell_shading(cell, 'F1F5F9')
    set_cell_margins(cell, top=110, bottom=110, left=160, right=140)
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/><w:right w:val="none"/><w:bottom w:val="none"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="1A2B5F"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.25
    for idx, line in enumerate(lines):
        if idx > 0:
            p.add_run('\n')
        add_inline_formatted_runs(p, line, base_size=9.5, base_color=SLATE)
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(6)


def add_code_block(doc, code_lines):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.6)
    set_cell_shading(cell, 'F8FAFC')
    set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
    set_table_borders(tbl, color='CBD5E1', sz='6')
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.12
    r = p.add_run('\n'.join(code_lines))
    r.font.name = 'Consolas'
    r.font.size = Pt(7.5)
    r.font.color.rgb = SLATE
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(6)


def add_styled_table(doc, rows):
    if len(rows) < 2:
        return
    headers = rows[0]
    data_rows = rows[1:]
    tbl = doc.add_table(rows=len(data_rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, color='CBD5E1', sz='4')

    hdr_row = tbl.rows[0]
    hdr_row._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
    for c_idx, h_text in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        set_cell_shading(cell, '1A2B5F')
        set_cell_margins(cell, top=85, bottom=85, left=100, right=100)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text.replace('**', ''))
        r.bold = True
        r.font.name = BODY_FONT
        r.font.size = Pt(9)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for r_idx, row_vals in enumerate(data_rows):
        row = tbl.rows[r_idx + 1]
        row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
        bg = 'F8FAFC' if r_idx % 2 == 1 else 'FFFFFF'
        for c_idx, val in enumerate(row_vals):
            if c_idx >= len(row.cells):
                continue
            cell = row.cells[c_idx]
            set_cell_shading(cell, bg)
            set_cell_margins(cell, top=70, bottom=70, left=100, right=100)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            clean = val.strip()
            if clean.replace('*', '') in ('Complete & Live', 'Complete & Verified', 'COMPLIANT', 'PASS'):
                r = p.add_run(clean.replace('*', ''))
                r.bold = True
                r.font.name = BODY_FONT
                r.font.size = Pt(8.5)
                r.font.color.rgb = GREEN
            else:
                add_inline_formatted_runs(p, clean, base_size=8.5, base_color=SLATE)
                if c_idx == 0 and not clean.startswith('**') and not clean.startswith('`'):
                    for run in p.runs:
                        run.bold = True

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(6)


def parse_md_and_render(doc, md_text):
    lines = md_text.splitlines()
    i = 0
    meta_lines = []
    in_meta = False

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if line.startswith('# '):
            title = re.sub(r'^Module\s+\d+:\s*', '', line[2:].strip())
            add_module_title(doc, title)
            in_meta = True
            i += 1
            continue

        if in_meta:
            if stripped == '---':
                if meta_lines:
                    add_meta_box(doc, meta_lines)
                    meta_lines = []
                in_meta = False
                i += 1
                continue
            if stripped:
                meta_lines.append(stripped)
                i += 1
                continue
            i += 1
            continue

        if stripped == '---' or not stripped:
            i += 1
            continue

        if stripped.startswith('```'):
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code_lines.append(lines[i])
                i += 1
            i += 1
            add_code_block(doc, code_lines)
            continue

        if stripped.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s:-]+\|', lines[i + 1].strip()):
            tbl_rows = [[c.strip() for c in stripped.strip('|').split('|')]]
            i += 2
            while i < len(lines) and lines[i].strip().startswith('|'):
                tbl_rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i += 1
            add_styled_table(doc, tbl_rows)
            continue

        if line.startswith('## '):
            add_h2(doc, line[3:].strip())
            i += 1
            continue
        if line.startswith('### '):
            add_h3(doc, line[4:].strip())
            i += 1
            continue

        m_num = re.match(r'^\s*(\d+\.)\s+', line)
        if m_num or re.match(r'^\s*[-*]\s+', line):
            is_num = bool(m_num)
            indent = len(line) - len(line.lstrip())
            content = re.sub(r'^\s*([-*]|\d+\.)\s+', '', line).strip()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.25 if indent < 2 else 0.5)
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(3.5)
            p.paragraph_format.line_spacing = 1.22
            prefix = (m_num.group(1) + '  ') if is_num else '•  '
            r_pre = p.add_run(prefix)
            r_pre.bold = True
            r_pre.font.name = BODY_FONT
            r_pre.font.size = Pt(10)
            r_pre.font.color.rgb = AMBER if is_num else NAVY
            add_inline_formatted_runs(p, content, base_size=10, base_color=SLATE)
            i += 1
            continue

        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(5.5)
        p.paragraph_format.line_spacing = 1.24
        add_inline_formatted_runs(p, stripped, base_size=10, base_color=SLATE)
        i += 1


def fix_signoff_table(doc, signoff_tbl_el, client_short, client_org, client_role, client_address):
    tbl = Table(signoff_tbl_el, doc)

    for row in tbl.rows:
        for t_node in row.cells[0]._tc.iter(qn('w:t')):
            if t_node.text and 'Chariman' in t_node.text:
                t_node.text = t_node.text.replace('Chariman', 'Chairman')

    c01 = tbl.rows[0].cells[1]
    for p in c01.paragraphs[1:]:
        p._element.getparent().remove(p._element)
    p01 = c01.paragraphs[0]
    p01.clear()
    r1 = p01.add_run(f'FOR THE CLIENT ORGANIZATION ({client_short.upper()})\n')
    r1.bold = True
    r1.font.name = BODY_FONT
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = AMBER
    r2 = p01.add_run(f'Received & Accepted on behalf of {client_org}')
    r2.bold = True
    r2.font.name = BODY_FONT
    r2.font.size = Pt(9.5)
    r2.font.color.rgb = NAVY

    c11 = tbl.rows[1].cells[1]
    for p in c11.paragraphs[1:]:
        p._element.get_or_add_pPr()
        p._element.getparent().remove(p._element)
    p11 = c11.paragraphs[0]
    p11.clear()
    p11.paragraph_format.space_before = Pt(36)
    p11.paragraph_format.line_spacing = 1.25
    r_line = p11.add_run('____________________________________\n\n')
    r_line.font.name = BODY_FONT
    r_line.font.size = Pt(10)
    r_line.font.color.rgb = SLATE
    r_role = p11.add_run(f'{client_role}\n')
    r_role.bold = True
    r_role.font.name = BODY_FONT
    r_role.font.size = Pt(10)
    r_role.font.color.rgb = NAVY
    r_org = p11.add_run(f'{client_org}\n{client_address}\n\nDate:         ')
    r_org.font.name = BODY_FONT
    r_org.font.size = Pt(9.5)
    r_org.font.color.rgb = SLATE


def main():
    default_tpl = os.path.join(os.path.dirname(__file__), '..', 'templates', 'nexaform_template.docx')
    ap = argparse.ArgumentParser(description='Build Nexaform Project Delivery Report DOCX from 7 MD modules.')
    ap.add_argument('--template', default=default_tpl)
    ap.add_argument('--docs-dir', default='docs')
    ap.add_argument('--out', default='Project_Delivery_Report.docx')
    ap.add_argument('--project-title', required=True)
    ap.add_argument('--client-short', required=True)
    ap.add_argument('--client-role', default='Executive Leadership & Management')
    ap.add_argument('--client-signatory-role', default='Managing Director / Authorized Signatory')
    ap.add_argument('--client-org', required=True)
    ap.add_argument('--client-address', required=True)
    ap.add_argument('--domain', required=True)
    args = ap.parse_args()

    doc = docx.Document(args.template)
    replace_paragraph_text_preserve_style(doc.paragraphs[1], args.project_title)
    replace_paragraph_text_preserve_style(doc.paragraphs[3], args.client_role)
    replace_paragraph_text_preserve_style(doc.paragraphs[4], args.client_org)
    replace_paragraph_text_preserve_style(doc.paragraphs[5], args.client_address)

    s1 = doc.sections[1]
    if s1.header.paragraphs:
        replace_paragraph_text_preserve_style(
            s1.header.paragraphs[0],
            f'Nexaform Technologies | Project Deliverable Report — {args.client_short}',
        )
    if s1.footer.paragraphs:
        replace_paragraph_text_preserve_style(
            s1.footer.paragraphs[0],
            f'Confidential & Institutional Handover — {args.domain}',
        )

    signoff_tbl_el = copy.deepcopy(doc.tables[-1]._tbl)
    fix_signoff_table(
        doc,
        signoff_tbl_el,
        args.client_short,
        args.client_org,
        args.client_signatory_role,
        args.client_address,
    )

    body = doc.element.body
    for el in list(body)[13:-1]:
        body.remove(el)

    final_sect = body[-1]
    body.remove(final_sect)

    for idx, fname in enumerate(REPORT_MODULES):
        md_path = os.path.join(args.docs_dir, fname)
        if not os.path.exists(md_path):
            raise FileNotFoundError(f'Missing required module: {md_path}')
        if idx > 0:
            doc.add_page_break()
        with open(md_path, 'r', encoding='utf-8') as f:
            parse_md_and_render(doc, f.read())

    doc.add_page_break()
    body.append(signoff_tbl_el)
    body.append(final_sect)
    doc.save(args.out)
    print('Saved:', args.out)


if __name__ == '__main__':
    main()
