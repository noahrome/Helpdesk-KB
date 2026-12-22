from pathlib import Path
import re

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


SOURCE = Path('/Users/e25347/.codex/attachments/3ee59840-5dce-4069-a08b-b3e72a4d7157/pasted-text.txt')
OUTPUT = Path('/Users/e25347/Software Development Lifecycle and Delivery Governance Framework./SDLC & Deliverance Governance Framework.docx')
BLACK = '000000'
LIGHT_GRAY = 'E7E7E7'

LIFECYCLE_PROGRESSION = (
    'Idea → Discovery → Product Definition → Architecture → Development Plan → '
    'Sprint → Build → Review → Prototype → Production Readiness → Release → '
    'Operations → Evolution'
)

LIFECYCLE_STAGES = [
    ('Idea', 'Capture the initial opportunity, problem, or need without assuming a solution.'),
    ('Discovery', 'Validate the problem with users, stakeholders, evidence, constraints, and desired outcomes.'),
    ('Product Definition', 'Define the required capabilities, users, workflows, scope, exclusions, and acceptance expectations.'),
    ('Architecture', 'Establish the approved technical structure, data and integration boundaries, security model, and deployment approach.'),
    ('Development Plan', 'Sequence the approved product and architecture into achievable, capability-based increments.'),
    ('Sprint', 'Authorize a bounded increment with a clear objective, scope, dependencies, exclusions, acceptance criteria, and Definition of Done.'),
    ('Build', 'Implement the approved sprint within the Project Constitution and established technical standards.'),
    ('Review', 'Evaluate the implementation through quality, security, user experience, documentation, technical, and release disciplines.'),
    ('Prototype', 'Demonstrate the integrated product and validate workflows, architecture, usability, security, and key assumptions.'),
    ('Production Readiness', 'Confirm that functionality, evidence, documentation, ownership, deployment, rollback, monitoring, and support are ready.'),
    ('Release', 'Promote an approved, versioned change through a controlled deployment and preserve the release record.'),
    ('Operations', 'Monitor, support, secure, maintain, and recover the service while recording production outcomes.'),
    ('Evolution', 'Route feedback, incidents, defects, security findings, enhancements, and new capabilities back through the appropriate lifecycle stage.'),
]

ARROW_LISTS = {
    'Decision → Reason → Alternatives → Consequences → Date': ('bullet', [
        ('Decision', 'State the exact issue decided, the approved outcome, and the person or role authorized to make the decision.'),
        ('Reason', 'Record the evidence, requirements, constraints, and governing principles that support the selected outcome.'),
        ('Alternatives', 'Identify the credible options considered and explain why each unselected option was rejected or deferred.'),
        ('Consequences', 'Describe the expected benefits, costs, risks, dependencies, follow-up work, and limits created by the decision.'),
        ('Date', 'Record when the decision was approved, when it takes effect, and any review or expiration date.'),
    ]),
    'Finding → Triage → Fix → Test → Regression Test → Release': ('number', [
        ('Finding', 'Record the observed and expected behavior, affected version and users, reproduction evidence, severity, and reporter.'),
        ('Triage', 'Confirm the defect, assess impact and urgency, assign an owner, and decide whether containment or escalation is required.'),
        ('Fix', 'Implement the smallest approved correction and link the change to the defect record and affected requirement.'),
        ('Test', 'Verify that the corrected behavior satisfies the original requirement, including relevant boundary and failure conditions.'),
        ('Regression Test', 'Run the affected regression suite and targeted checks to confirm that the correction did not damage related behavior.'),
        ('Release', 'Promote the verified fix through the controlled release process and record the version, approvals, and deployment result.'),
    ]),
    'Finding → Severity Assessment → Containment if necessary → Remediation → Security Validation → Release → Documentation': ('number', [
        ('Finding', 'Record the vulnerability, affected assets and versions, discovery source, available evidence, and immediate exposure.'),
        ('Severity Assessment', 'Evaluate likelihood, exploitability, business impact, data sensitivity, and affected users using the approved risk method.'),
        ('Containment, if necessary', 'Reduce immediate exposure through an authorized temporary control while preserving evidence and service continuity.'),
        ('Remediation', 'Correct the root cause, update affected dependencies or controls, and trace the work to the security finding.'),
        ('Security Validation', 'Independently verify that the weakness is resolved, the control is effective, and related attack paths remain protected.'),
        ('Release', 'Deploy the validated remediation through an approved, monitored, and reversible release process.'),
        ('Documentation', 'Update the finding record, risk decision, affected baselines, operating guidance, and any lessons that change future controls.'),
    ]),
    'Request → Product Review → Scope → Sprint → Build → Review → Release': ('number', [
        ('Request', 'Capture the requested improvement, affected users, supporting evidence, expected value, and requestor.'),
        ('Product Review', 'Validate the need, compare it with product priorities and existing commitments, and record the decision to proceed, defer, or decline.'),
        ('Scope', 'Define the included behavior, explicit exclusions, dependencies, constraints, success measures, and acceptance criteria.'),
        ('Sprint', 'Place the approved enhancement into a bounded sprint with an owner, objective, test plan, and Definition of Done.'),
        ('Build', 'Implement the approved scope in accordance with the Project Constitution, architecture, and development standards.'),
        ('Review', 'Complete required quality, security, user-experience, documentation, technical, and release reviews and resolve findings.'),
        ('Release', 'Deploy the approved enhancement, publish the change, and preserve the release and operational evidence.'),
    ]),
    'Idea → Discovery': ('number', [
        ('Idea', 'Create a separate product concept that states the opportunity, intended users, expected value, and the boundary from the existing product.'),
        ('Discovery', 'Validate the new problem and product independently, while documenting which existing components or decisions may be reused.'),
    ]),
    'Detect → Assess → Contain → Restore → Investigate → Correct → Document → Prevent': ('number', [
        ('Detect', 'Confirm the event through monitoring, user reports, or operational evidence and open an incident record.'),
        ('Assess', 'Determine severity, affected services and users, business and security impact, and the required response authority.'),
        ('Contain', 'Limit ongoing harm with an authorized temporary action while protecting evidence and avoiding unnecessary change.'),
        ('Restore', 'Return the service to an acceptable operating state using the approved recovery, rollback, or forward-fix procedure.'),
        ('Investigate', 'Reconstruct the timeline and identify technical, process, control, and organizational conditions that contributed to the incident.'),
        ('Correct', 'Implement and verify the permanent corrective work needed to remove the cause and affected weaknesses.'),
        ('Document', 'Preserve the timeline, decisions, impact, actions, evidence, owners, and residual risk in the incident record.'),
        ('Prevent', 'Convert lessons into owned changes to architecture, testing, security, monitoring, documentation, or operating procedures.'),
    ]),
    'Production → Enhancement → Planning': ('bullet', [
        ('Production finding', 'Record the operational evidence, classify the need as an enhancement, and return it to planning for prioritization and scope approval.'),
    ]),
    'Security Finding → Development': ('bullet', [
        ('Security finding', 'Assign severity and ownership, then return the issue to development with remediation requirements and a security-validation condition.'),
    ]),
    'Prototype → Architecture': ('bullet', [
        ('Prototype finding', 'Document the failed assumption or structural limitation and reopen the relevant architecture decision before additional implementation.'),
    ]),
    'QA → Development': ('bullet', [
        ('Quality finding', 'Record the failed requirement or acceptance criterion and return the work to development with reproducible evidence and retest expectations.'),
    ]),
    'User Feedback → Product Definition': ('bullet', [
        ('User feedback', 'Validate the observation with evidence and route it to product definition so scope, requirements, and priority can be reconsidered.'),
    ]),
    'Incident → Architecture / Security / Development': ('bullet', [
        ('Incident learning', 'Classify each corrective action and assign it to architecture, security, or development with an owner, due date, and verification method.'),
    ]),
    'Need → Decision → Requirement → Architecture → Sprint → Implementation → Test → Review → Approval → Release → Operation': ('number', [
        ('Need', 'Preserve the evidenced user, business, operational, or risk-based need that justifies the capability.'),
        ('Decision', 'Record the authorized product decision, rationale, alternatives, consequences, owner, and date.'),
        ('Requirement', 'Translate the decision into testable behavior, constraints, acceptance criteria, and a stable traceability identifier.'),
        ('Architecture', 'Document the approved technical design and the security, data, integration, deployment, and operating boundaries.'),
        ('Sprint', 'Authorize a bounded implementation increment that identifies scope, exclusions, dependencies, tests, and Definition of Done.'),
        ('Implementation', 'Build only the approved behavior and connect the source change to the governing requirement and sprint.'),
        ('Test', 'Produce retained evidence that the implementation satisfies requirements and handles relevant normal, boundary, and failure conditions.'),
        ('Review', 'Complete the required specialist evaluations and record findings, corrections, and accepted residual risks.'),
        ('Approval', 'Obtain the authorized readiness decision based on the completed evidence rather than implementation status alone.'),
        ('Release', 'Deploy the approved version through a controlled process and preserve the release, configuration, migration, and rollback record.'),
        ('Operation', 'Monitor and support the capability, retain operational history, and route production learning back into governed work.'),
    ]),
}


CHAPTER_TITLES = {
    1: 'Chapter 1 — Purpose',
    2: 'Chapter 2 — Core Operating Model',
    3: 'Chapter 3 — Project Constitution',
    4: 'Chapter 4 — Idea and Discovery (Phase 1)',
    5: 'Chapter 5 — Product Definition (Phase 2)',
    6: 'Chapter 6 — Architecture and Governance (Phase 3)',
    7: 'Chapter 7 — Development Planning (Phase 4)',
    8: 'Chapter 8 — Sprint Handoff (Phase 5)',
    9: 'Chapter 9 — Development (Phase 6)',
    10: 'Chapter 10 — Specialist Review (Phase 7)',
    11: 'Chapter 11 — Prototype (Phase 8)',
    12: 'Chapter 12 — Production Readiness (Phase 9)',
    13: 'Chapter 13 — Release (Phase 10)',
    14: 'Chapter 14 — Production Operations (Phase 11)',
    15: 'Chapter 15 — Post-Production Work Streams',
    16: 'Chapter 16 — Feedback Loops',
    17: 'Chapter 17 — Artifact Hierarchy',
    18: 'Chapter 18 — Authority Model',
    19: 'Chapter 19 — Governing Principle',
}


CHAPTER_SUMMARIES = {
    1: (
        'The framework provides a common response to the governance problems that arise across software delivery. '
        'It establishes a common operating structure for turning product intent into controlled, reviewable, and traceable software delivery.'
    ),
    2: (
        'The end-to-end operating model connects an initial idea to production operation and continued evolution. '
        'It explains the purpose of each lifecycle stage and the evidence required to move work forward responsibly.'
    ),
    3: (
        'The Project Constitution is the persistent source of rules, boundaries, responsibilities, and approved working methods. '
        'It explains how people and AI agents must use those controls to keep decisions and implementation aligned throughout the project.'
    ),
    4: (
        'An opportunity or problem must be captured, investigated, and validated before a solution is authorized. '
        'Discovery work must establish the users, evidence, constraints, assumptions, desired outcomes, and decision needed to proceed.'
    ),
    5: (
        'Validated discovery becomes a clear definition of the product, its required behavior, and its deliberate boundaries. '
        'The resulting requirements and acceptance expectations provide the authoritative basis for architecture, planning, and testing.'
    ),
    6: (
        'Technical structure, decision authority, and governance controls establish the boundaries that constrain implementation. '
        'Architecture records must make security, data, integration, deployment, technology, and operational decisions explicit and reviewable.'
    ),
    7: (
        'Approved product and architecture decisions become an ordered, capability-based development roadmap. '
        'Planning must identify dependencies, sequencing, risks, milestones, and the evidence needed to authorize individual increments.'
    ),
    8: (
        'Planning hands work into a bounded sprint that can be implemented without unresolved ambiguity. '
        'Each sprint must state its objective, approved scope, exclusions, dependencies, acceptance criteria, required checks, and Definition of Done.'
    ),
    9: (
        'Developers and AI build agents implement only work authorized through an approved sprint. '
        'Implementation must follow the Project Constitution, preserve traceability, update supporting artifacts, and avoid unauthorized scope or architectural change.'
    ),
    10: (
        'Independent specialist reviews evaluate whether an implementation is complete, safe, usable, and supportable. '
        'Each discipline must record its evidence, findings, corrections, approvals, and any formally accepted residual risk.'
    ),
    11: (
        'The integrated prototype tests whether the product works as a coherent system rather than as isolated components. '
        'The prototype must expose workflow, usability, architecture, security, integration, and operating assumptions before production readiness is assessed.'
    ),
    12: (
        'A release may enter production only when the required evidence and ownership are established. '
        'Readiness includes accepted functionality, resolved or accepted findings, deployment and rollback plans, monitoring, documentation, support, and operational accountability.'
    ),
    13: (
        'An approved version enters production through a controlled promotion process. '
        'The release process must preserve authorization, version identity, configuration, migration, rollback, deployment results, and communication records.'
    ),
    14: (
        'After release, the production service must be monitored, supported, secured, maintained, and recoverable. '
        'Operational evidence and ownership must remain visible so production outcomes can be acted on and traced back into governed work.'
    ),
    15: (
        'Post-production work is classified so defects, maintenance, enhancements, upgrades, spin-off products, and incidents receive the appropriate governance path. '
        'Each work stream specifies the actions, evidence, reviews, and approvals required to change a production capability safely.'
    ),
    16: (
        'Findings and learning may move work backward or sideways through the lifecycle without bypassing governance. '
        'Every feedback route must identify the evidence, destination, owner, required decision, and method for verifying the resulting action.'
    ),
    17: (
        'A hierarchy of authoritative artifacts preserves project intent, decisions, implementation evidence, and operating history. '
        'The hierarchy helps users and AI agents locate the controlling record and understand which artifact governs when information conflicts.'
    ),
    18: (
        'Decision authority remains distinct from execution responsibility across product, architecture, delivery, assurance, release, and operations. '
        'One person or AI agent may perform several functions, but each function and its required approval must remain logically distinct and visible.'
    ),
    19: (
        'Every production capability must have a visible and durable lineage. '
        'The retained record should explain the need, decisions, requirements, implementation, evidence, approval, release, and operational outcome without relying on personal memory or private conversations.'
    ),
}


TOC_ENTRIES = [
    (CHAPTER_TITLES[index], f'section_{index}') for index in range(1, 20)
]


def set_font(run, size=None, bold=None, italic=None, underline=None):
    run.font.name = 'Arial'
    rpr = run._element.get_or_add_rPr()
    rpr.rFonts.set(qn('w:ascii'), 'Arial')
    rpr.rFonts.set(qn('w:hAnsi'), 'Arial')
    rpr.rFonts.set(qn('w:eastAsia'), 'Arial')
    run.font.color.rgb = RGBColor(0, 0, 0)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if underline is not None:
        run.underline = underline


def set_bookmark(paragraph, name, bookmark_id):
    start = OxmlElement('w:bookmarkStart')
    start.set(qn('w:id'), str(bookmark_id))
    start.set(qn('w:name'), name)
    end = OxmlElement('w:bookmarkEnd')
    end.set(qn('w:id'), str(bookmark_id))
    paragraph._p.insert(0, start)
    paragraph._p.append(end)


def add_internal_link(paragraph, text, anchor, size=10.5, bold=False):
    hyperlink = OxmlElement('w:hyperlink')
    hyperlink.set(qn('w:anchor'), anchor)
    hyperlink.set(qn('w:history'), '1')
    run = OxmlElement('w:r')
    rpr = OxmlElement('w:rPr')
    rfonts = OxmlElement('w:rFonts')
    rfonts.set(qn('w:ascii'), 'Arial')
    rfonts.set(qn('w:hAnsi'), 'Arial')
    color = OxmlElement('w:color')
    color.set(qn('w:val'), BLACK)
    underline = OxmlElement('w:u')
    underline.set(qn('w:val'), 'single')
    size_node = OxmlElement('w:sz')
    size_node.set(qn('w:val'), str(int(size * 2)))
    rpr.extend([rfonts, color, underline, size_node])
    if bold:
        rpr.append(OxmlElement('w:b'))
    text_node = OxmlElement('w:t')
    text_node.text = text
    run.extend([rpr, text_node])
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def add_page_field(paragraph):
    run = paragraph.add_run()
    begin = OxmlElement('w:fldChar')
    begin.set(qn('w:fldCharType'), 'begin')
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = ' PAGE '
    separate = OxmlElement('w:fldChar')
    separate.set(qn('w:fldCharType'), 'separate')
    display = OxmlElement('w:t')
    display.text = '1'
    end = OxmlElement('w:fldChar')
    end.set(qn('w:fldCharType'), 'end')
    run._r.extend([begin, instr, separate, display, end])
    set_font(run, size=8.5)


def add_inline(paragraph, text, size=None, bold_default=False, italic_default=False):
    parts = re.split(r'(\*\*.*?\*\*|\*.*?\*)', text)
    for part in parts:
        if not part:
            continue
        value = part
        bold = bold_default
        italic = italic_default
        if part.startswith('**') and part.endswith('**'):
            value = part[2:-2]
            bold = True
        elif part.startswith('*') and part.endswith('*'):
            value = part[1:-1]
            italic = True
        run = paragraph.add_run(value)
        set_font(run, size=size, bold=bold, italic=italic)


def configure_styles(doc):
    styles = doc.styles
    normal = styles['Normal']
    normal.font.name = 'Arial'
    normal._element.rPr.rFonts.set(qn('w:ascii'), 'Arial')
    normal._element.rPr.rFonts.set(qn('w:hAnsi'), 'Arial')
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.space_after = Pt(7)
    normal.paragraph_format.line_spacing = 1.15

    for name, size, before, after in [
        ('Heading 1', 16, 18, 8),
        ('Heading 2', 12.5, 13, 6),
        ('Heading 3', 11.5, 10, 5),
    ]:
        style = styles[name]
        style.font.name = 'Arial'
        style._element.rPr.rFonts.set(qn('w:ascii'), 'Arial')
        style._element.rPr.rFonts.set(qn('w:hAnsi'), 'Arial')
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True

    if 'Expanded Guidance' not in styles:
        expanded = styles.add_style('Expanded Guidance', WD_STYLE_TYPE.PARAGRAPH)
    else:
        expanded = styles['Expanded Guidance']
    expanded.font.name = 'Arial'
    expanded._element.rPr.rFonts.set(qn('w:ascii'), 'Arial')
    expanded._element.rPr.rFonts.set(qn('w:hAnsi'), 'Arial')
    expanded.font.size = Pt(10.5)
    expanded.font.color.rgb = RGBColor(0, 0, 0)
    expanded.paragraph_format.left_indent = Inches(0)
    expanded.paragraph_format.first_line_indent = Inches(0)
    expanded.paragraph_format.space_after = Pt(8)
    expanded.paragraph_format.line_spacing = 1.15

    if 'Governance Quote' not in styles:
        quote = styles.add_style('Governance Quote', WD_STYLE_TYPE.PARAGRAPH)
    else:
        quote = styles['Governance Quote']
    quote.font.name = 'Arial'
    quote._element.rPr.rFonts.set(qn('w:ascii'), 'Arial')
    quote._element.rPr.rFonts.set(qn('w:hAnsi'), 'Arial')
    quote.font.size = Pt(11)
    quote.font.bold = True
    quote.font.color.rgb = RGBColor(0, 0, 0)
    quote.paragraph_format.left_indent = Inches(0)
    quote.paragraph_format.right_indent = Inches(0)
    quote.paragraph_format.first_line_indent = Inches(0)
    quote.paragraph_format.space_before = Pt(6)
    quote.paragraph_format.space_after = Pt(9)


def disable_automatic_hyphenation(doc):
    """Prevent Word from automatically dividing words at line endings."""
    settings = doc.settings._element
    auto_hyphenation = settings.find(qn('w:autoHyphenation'))
    if auto_hyphenation is None:
        auto_hyphenation = OxmlElement('w:autoHyphenation')
        settings.append(auto_hyphenation)
    auto_hyphenation.set(qn('w:val'), 'false')

    do_not_hyphenate_caps = settings.find(qn('w:doNotHyphenateCaps'))
    if do_not_hyphenate_caps is None:
        do_not_hyphenate_caps = OxmlElement('w:doNotHyphenateCaps')
        settings.append(do_not_hyphenate_caps)
    do_not_hyphenate_caps.set(qn('w:val'), 'true')

    for style in doc.styles:
        if style.type != WD_STYLE_TYPE.PARAGRAPH:
            continue
        p_pr = style._element.get_or_add_pPr()
        suppress = p_pr.find(qn('w:suppressAutoHyphens'))
        if suppress is None:
            suppress = OxmlElement('w:suppressAutoHyphens')
            p_pr.append(suppress)
        suppress.set(qn('w:val'), 'true')

    def suppress_in_paragraph(paragraph):
        p_pr = paragraph._p.get_or_add_pPr()
        suppress = p_pr.find(qn('w:suppressAutoHyphens'))
        if suppress is None:
            suppress = OxmlElement('w:suppressAutoHyphens')
            p_pr.append(suppress)
        suppress.set(qn('w:val'), 'true')

    for paragraph in doc.paragraphs:
        suppress_in_paragraph(paragraph)
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    suppress_in_paragraph(paragraph)
    for section in doc.sections:
        for paragraph in section.header.paragraphs:
            suppress_in_paragraph(paragraph)
        for paragraph in section.footer.paragraphs:
            suppress_in_paragraph(paragraph)


def clear_paragraph(paragraph):
    for child in list(paragraph._p):
        if child.tag != qn('w:pPr'):
            paragraph._p.remove(child)


def add_header_footer(section, footer_label='SDLC & Deliverance Governance Framework', unlink=False):
    if unlink:
        section.header.is_linked_to_previous = False
        section.footer.is_linked_to_previous = False
    hp = section.header.paragraphs[0]
    clear_paragraph(hp)
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hp.paragraph_format.space_after = Pt(2)
    run = hp.add_run('GOVERNANCE FRAMEWORK')
    set_font(run, size=8, bold=True)
    fp = section.footer.paragraphs[0]
    clear_paragraph(fp)
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fp.paragraph_format.space_before = Pt(4)
    run = fp.add_run(f'{footer_label}  |  ')
    set_font(run, size=8.5)
    add_page_field(fp)


def add_short_divider(doc):
    divider = doc.add_paragraph()
    divider.paragraph_format.right_indent = Inches(5.25)
    divider.paragraph_format.space_before = Pt(7)
    divider.paragraph_format.space_after = Pt(14)
    p_pr = divider._p.get_or_add_pPr()
    borders = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '8')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), BLACK)
    borders.append(bottom)
    p_pr.append(borders)


def add_chapter_opener(doc, chapter_index):
    chapter_title = CHAPTER_TITLES[chapter_index]
    chapter_section = doc.add_section(WD_SECTION.NEW_PAGE)
    chapter_section.top_margin = Inches(1)
    chapter_section.bottom_margin = Inches(1)
    chapter_section.left_margin = Inches(1)
    chapter_section.right_margin = Inches(1)
    chapter_section.header_distance = Inches(0.492)
    chapter_section.footer_distance = Inches(0.492)
    add_header_footer(chapter_section, chapter_title, unlink=True)

    title = doc.add_paragraph(style='Heading 1')
    title.paragraph_format.space_before = Pt(14)
    title.paragraph_format.space_after = Pt(12)
    title.paragraph_format.keep_with_next = True
    title_size = 20 if chapter_index == 14 else 22
    add_inline(title, chapter_title, size=title_size)
    set_bookmark(title, f'section_{chapter_index}', chapter_index)

    summary = doc.add_paragraph()
    summary.paragraph_format.space_after = Pt(0)
    summary.paragraph_format.line_spacing = 1.2
    add_inline(summary, CHAPTER_SUMMARIES[chapter_index], size=12)
    add_short_divider(doc)


def add_cover(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(120)
    p.paragraph_format.space_after = Pt(14)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('GOVERNANCE AND DELIVERY')
    set_font(run, size=10, bold=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(14)
    run = p.add_run('SDLC & Deliverance\nGovernance Framework')
    set_font(run, size=27, bold=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(26)
    run = p.add_run('AI-Assisted Software Development Lifecycle Framework')
    set_font(run, size=13)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run('City of Albuquerque')
    set_font(run, size=12, bold=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(28)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run('A practical operating model for governed product decisions, implementation, assurance, release, and continuous improvement.')
    set_font(run, size=10.5, italic=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(52)
    run = p.add_run('Expanded Guidance Edition')
    set_font(run, size=9, bold=True)


def add_contents(doc):
    p = doc.add_paragraph(style='Heading 1')
    p.paragraph_format.space_before = Pt(12)
    add_inline(p, 'Contents')
    set_bookmark(p, 'TOC', 900)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(12)
    run = p.add_run('Select any section title below to jump directly to that part of the document.')
    set_font(run, size=9.5, italic=True)
    for label, anchor in TOC_ENTRIES:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(5)
        add_internal_link(p, label, anchor, size=10.5)


EXACT = {
    'how product decisions are made': (
        'Product decisions need a named decision owner, clear inputs, and a recorded outcome. The team should document the problem being decided, the options considered, the evidence used, and the reason one option was selected. For example, a decision to defer single sign-on should identify who approved the deferral, the user and security impact, the temporary alternative, and the date on which the decision will be reviewed.'
    ),
    'how requirements become development work': (
        'Requirements should be translated from desired outcomes into testable behavior and then assigned to a defined development increment. A requirement is ready for implementation when its user, trigger, expected result, constraints, acceptance criteria, and dependencies are understood. For instance, “support account recovery” should become a workflow with identity checks, error states, security controls, and acceptance tests rather than a vague ticket.'
    ),
    'how development work is divided into controlled sprints': (
        'Work should be grouped into sprints that deliver a coherent capability, not merely a quantity of code. Each sprint needs a bounded objective, explicit exclusions, dependencies, acceptance criteria, and a Definition of Done. A useful sprint might deliver a complete read-only reporting workflow, including access control and tests, while explicitly deferring editing and export features.'
    ),
    'how implementation is reviewed': (
        'Implementation should be reviewed against the approved requirement, architecture, security baseline, user experience, and operating expectations. Review evidence should show what was tested, what findings were raised, what was corrected, and who accepted any remaining risk. Code review alone is not sufficient when the change affects users, data, deployment, or support.'
    ),
    'which specialist disciplines participate': (
        'The project should identify the specialist functions required for the risk and complexity of the work. Typical participation includes product, architecture, development, quality assurance, security, user experience, documentation, release engineering, and operations. The same person may fill more than one role on a small project, but each responsibility and approval must remain visible.'
    ),
    'what must occur before production': (
        'Production entry requires a deliberate readiness decision. Required functionality must be accepted; material defects and security findings must be resolved or formally accepted; deployment, rollback, monitoring, support, documentation, and operational ownership must be ready. The release record should make these checks auditable rather than relying on an informal statement that the application “looks ready.”'
    ),
    'how decisions and artifacts are preserved': (
        'Important decisions and evidence should be stored in durable, discoverable project artifacts. The repository or approved knowledge system should retain product definitions, decision records, sprint specifications, review evidence, release records, and operational history. A future contributor should not need access to a private chat or a person’s memory to understand why the system works as it does.'
    ),
    'how the application continues to evolve after release': (
        'Post-release work should return through the appropriate lifecycle path. Defects may move directly through triage, fix, regression testing, and release, while new features return to product definition and planning. Monitoring, incidents, support requests, security findings, and user feedback should create traceable work rather than unrecorded production changes.'
    ),
    'what are we building': (
        'State the product in one or two concrete sentences: who it serves, the problem it addresses, and the capability it provides. Confirm the statement against the current Product Definition and prototype boundary; if two stakeholders describe materially different products, discovery is not complete.'
    ),
    'why are we building it': (
        'Connect the proposed capability to an evidenced user, operational, risk, or business need. Record the expected benefit and how it will be observed, such as reduced processing time, fewer support cases, improved control effectiveness, or a new service outcome.'
    ),
    'what decisions have already been made': (
        'Review the decision log, Project Constitution, and approved product and architecture records before proposing work. Distinguish binding decisions from recommendations and expired assumptions; note the decision owner, date, rationale, and any condition that permits reconsideration.'
    ),
    'what requirements and constraints exist': (
        'Gather functional, security, data, accessibility, operational, legal, integration, platform, schedule, and support requirements in one traceable view. Each constraint should state its source, affected work, verification method, and the authority allowed to approve an exception.'
    ),
    'what is currently being developed': (
        'Identify the active sprint or approved change, its objective, owner, status, dependencies, and current evidence. The answer should distinguish work in progress from ideas, blocked items, completed work awaiting review, and changes that have not yet been approved.'
    ),
    'what has already been completed': (
        'Use accepted deliverables and review evidence rather than code presence or status claims. Record which acceptance criteria passed, what version contains the capability, which findings remain open, and whether the work is ready for integration, prototype evaluation, or release.'
    ),
    'how will the work be tested': (
        'Define the test approach before implementation is considered complete. Connect every material requirement and risk to normal, boundary, failure, permission, integration, security, accessibility, and regression checks, then identify the environment, data, owner, and retained result for each check.'
    ),
    'what prevents it from reaching production': (
        'Identify every unmet readiness condition, not only defects. Typical blockers include incomplete acceptance evidence, unresolved security risk, missing operational ownership, untested migration or rollback, inadequate monitoring, incomplete documentation, pending approvals, or an unavailable dependency.'
    ),
    'what changed after production': (
        'Use release records, configuration history, incident records, support activity, and approved maintenance or enhancement work to reconstruct the production timeline. Include changes outside application code, such as infrastructure, secrets, dependencies, data fixes, feature settings, and operating procedures.'
    ),
    'why does the application look and behave as it does today': (
        'Trace current behavior to requirements, user research, design decisions, architecture records, constraints, defect corrections, security findings, and production learning. If a behavior cannot be connected to a retained decision or approved change, treat that gap as governance debt that should be investigated and documented.'
    ),
    'problem being solved': (
        'Describe the present condition, who experiences it, how often it occurs, and the consequence of leaving it unchanged. Support the statement with observations, process evidence, support data, risk findings, or user research so the team solves a demonstrated problem rather than an assumed one.'
    ),
    'proposed solution': (
        'Explain the capability being considered and how it changes the current process or user outcome. Keep the description implementation-neutral during discovery, identify the assumptions it depends on, and use a prototype or workflow sketch to test whether it addresses the stated problem.'
    ),
    'what must the application do': (
        'Describe required behavior as user- or system-observable outcomes, including triggers, rules, permissions, inputs, outputs, errors, and completion conditions. Each capability should be traceable to a need and be specific enough to produce acceptance criteria.'
    ),
    'what should it deliberately not do': (
        'Record excluded users, workflows, data, integrations, platforms, or administrative capabilities. Explain why each boundary exists and where deferred needs will be reconsidered so stakeholders do not mistake an intentional non-goal for an omission.'
    ),
    'what information enters the system': (
        'Inventory every input, including user entry, files, events, API payloads, imported records, configuration, and administrative actions. For each input, identify its source, format, validation, sensitivity, authorization, error handling, and system of record.'
    ),
    'what does the system produce': (
        'Define outputs such as screens, decisions, notifications, reports, exports, API responses, records, and audit events. Specify the audience, required content, timing, accuracy, security, retention, and evidence that each output was produced successfully.'
    ),
    'what constitutes a usable first version': (
        'Set the minimum complete workflow that delivers value safely to a defined user group. The first version should include necessary security, accessibility, support, monitoring, data handling, and error recovery; it should not be described only as a shortened feature list.'
    ),
    'what belongs in later versions': (
        'Identify valuable capabilities that are not required to prove the initial outcome, and record the reason for deferral. Preserve dependencies, risks, and learning questions so later work can be prioritized deliberately rather than rediscovered.'
    ),
    'functional requirements': (
        'State each required behavior with an actor, trigger, rule or action, expected result, and acceptance condition. Give the requirement a stable identifier and trace it to the originating need, workflow, sprint, test evidence, and released version.'
    ),
    'initial ux direction': (
        'Describe the intended information hierarchy, navigation model, primary workflows, interaction patterns, accessibility expectations, and supported form factors. Validate the direction with low-fidelity prototypes before detailed implementation makes change expensive.'
    ),
    'mvp/prototype boundaries': (
        'Define the users, workflows, integrations, data, environments, and quality level included in the prototype or minimum viable product. State what the prototype may demonstrate but is not yet trusted to do in production, such as processing regulated data or supporting operational volumes.'
    ),
    'external services': (
        'List every third-party or shared service, its owner, purpose, contract, authentication method, data exchanged, availability commitment, cost, rate limits, support path, and exit strategy. Record how the application behaves when the service is slow, unavailable, changed, or retired.'
    ),
    'project constitution': (
        'Publish the persistent product, architecture, security, development, documentation, and AI-agent rules that govern all lower-level work. Assign owners for amendments and require material exceptions to be recorded and approved rather than embedded silently in a sprint.'
    ),
    'development standards': (
        'Define repository structure, coding conventions, dependency rules, branching, review, automated checks, testing thresholds, documentation, and Definition of Done. Make the standards executable through templates and continuous-integration checks wherever practical.'
    ),
    'environment strategy': (
        'Define the purpose, data policy, access model, configuration ownership, deployment path, refresh process, monitoring, and support expectations for development, test, staging, and production. State which evidence must be produced in each environment before promotion.'
    ),
    'decision log': (
        'Maintain an indexed record of material product, architecture, security, scope, and release decisions. Each entry should show the decision, owner, date, context, evidence, alternatives, consequences, affected artifacts, and any review or expiration condition.'
    ),
    'business capability': (
        'Name the end-to-end business or user outcome that will exist when the sprint is accepted. Describe who can perform it, the conditions under which it works, and how the team will demonstrate the capability in a realistic workflow.'
    ),
    'technical requirements': (
        'Capture required interfaces, data behavior, performance, reliability, compatibility, observability, deployment, and operating constraints. Tie each requirement to the architecture and a verification method so it cannot be satisfied only by assertion.'
    ),
    'ux requirements': (
        'Specify navigation, content, interaction, responsive behavior, accessibility, feedback, error recovery, and consistency expectations for the sprint. Link requirements to approved designs or prototypes and include representative user validation where risk warrants it.'
    ),
    'definition of done': (
        'Define the evidence required before work may be called complete: implementation, review, automated and manual tests, security and accessibility checks, documentation, configuration, migration, observability, and artifact updates. Any waived criterion needs an owner, rationale, risk decision, and follow-up.'
    ),
    'application code': (
        'Implement only the behavior and boundaries approved for the sprint, following repository and architecture standards. The change should be reviewable, maintainable, observable, and connected to requirements and tests; unrelated refactoring should be separated or explicitly approved.'
    ),
    'supporting artifacts': (
        'Update the non-code evidence required to understand and operate the change, such as diagrams, decision records, configuration references, migration plans, test results, screenshots, runbooks, and release notes. Store each artifact in its authoritative location and link it to the sprint or change record.'
    ),
    'project identity': (
        'Provide the project name, repository, product owner, technical owner, service identifier, documentation location, and supported environments. Stable identifiers prevent agents and people from applying instructions or release actions to the wrong system.'
    ),
    'current phase': (
        'Record the lifecycle phase the project is actually in and the gate or evidence required to leave it. The value should be updated when governance approval occurs, not merely when implementation activity begins.'
    ),
    'current sprint': (
        'Identify the active sprint specification, objective, owner, approved scope, status, and acceptance evidence. If multiple increments are active, distinguish their dependencies and release relationships rather than presenting an ambiguous single status.'
    ),
    'required checks': (
        'List the automated and human reviews that must pass for the current change, including build, lint, unit, integration, security, accessibility, performance, documentation, and approval checks as applicable. Record results and prohibit bypasses unless an authorized exception is documented.'
    ),
    'functional behavior': (
        'Exercise each requirement through the user or system workflow and compare the actual result with the acceptance condition. Verify state changes, calculations, permissions, notifications, persistence, and audit evidence rather than limiting QA to interface appearance.'
    ),
    'edge cases': (
        'Test boundary values, missing and duplicate data, unusual sequences, repeated actions, interrupted sessions, time changes, concurrency, large volumes, and combinations of valid conditions. Select cases from real risk and architecture characteristics, not from a generic checklist alone.'
    ),
    'input validation': (
        'Validate format, type, range, length, allowed values, encoding, business rules, authorization, and consistency at the trusted processing boundary. Reject or safely normalize invalid input, return useful errors, log security-relevant attempts, and test malicious as well as accidental cases.'
    ),
    'consistency': (
        'Compare terminology, layouts, controls, interaction patterns, status messages, and error behavior with the approved design system and neighboring workflows. Deliberate differences should support a user need and be documented rather than arising from implementation drift.'
    ),
    'cross-team requirements': (
        'Identify deliverables or decisions required from another team, together with the provider, consumer, interface, due date, acceptance condition, and escalation path. Confirm the commitment with both teams and track changes that affect sequencing or release readiness.'
    ),
    'developers': (
        'Provide setup, architecture, repository, testing, debugging, dependency, contribution, and release guidance sufficient for a new contributor to make a safe change. Verify the instructions by following them in a clean environment or onboarding exercise.'
    ),
    'operations': (
        'Document deployment, configuration, monitoring, alert response, scaling, backup, recovery, routine maintenance, access, escalation, and known-failure procedures. The operating team should review the material and confirm that it can support the service without relying on the development team’s memory.'
    ),
    'significant decisions': (
        'Preserve decisions that materially affect behavior, scope, architecture, security, data, operations, or user experience. Documentation should point to the decision record and explain the resulting constraint so future changes do not unknowingly reverse it.'
    ),
    'build process': (
        'Define the reproducible steps, trusted tools, dependencies, version inputs, quality checks, artifact naming, provenance, and retention needed to produce a release candidate. A rebuild from the same source and inputs should yield an identifiable, verifiable artifact.'
    ),
    'ci/cd': (
        'Automate build, test, security, packaging, promotion, and deployment controls with protected credentials and environment approvals. Pipeline changes should be reviewed like application code, and failures or bypasses should be visible and auditable.'
    ),
    'operational readiness': (
        'Confirm ownership, support coverage, monitoring, alerts, dashboards, capacity, configuration, backup, recovery, rollback, runbooks, access, vendor dependencies, and incident procedures. Readiness is demonstrated by evidence and rehearsal, not by the absence of known defects.'
    ),
    'does it solve the intended problem': (
        'Evaluate the prototype against the original problem statement and success measure using representative users, scenarios, and data. Record where the workflow improves the current condition, where it does not, and whether the product concept or scope must change.'
    ),
    'what did development reveal that planning did not': (
        'Capture new constraints, user behavior, data quality issues, integration limitations, performance characteristics, security concerns, and operating needs discovered during implementation. Route each finding to a decision, requirement change, remediation item, or explicit deferral.'
    ),
    'approved changes': (
        'Enumerate the requirements, fixes, configuration changes, migrations, infrastructure changes, and documentation included in the release. Each entry should link to approval and verification evidence so the release contents can be reconstructed later.'
    ),
    'release notes': (
        'Explain the delivered capabilities, corrected defects, behavioral or compatibility changes, required actions, migrations, known issues, and support information for the intended audience. Derive the notes from approved release contents rather than from commit messages alone.'
    ),
    'certificate changes': (
        'Track the certificate owner, purpose, domains or identities, issuing authority, trust chain, storage, access, renewal date, rotation procedure, dependent systems, and validation steps. Rehearse replacement before expiration and monitor for failed or unexpected use.'
    ),
    'operating-system changes': (
        'Assess compatibility, security advisories, support lifecycle, configuration drift, restart or downtime needs, rollback, and application dependencies before applying the change. Validate in a representative non-production environment and retain patch and verification evidence.'
    ),
}


KEYWORD_GUIDANCE = [
    (('purpose',), 'Define the intended outcome in plain language, including the problem the product solves and the value it should create. Validate the statement with sponsors and users so the team has a stable basis for scope and trade-offs.'),
    (('users', 'user roles', 'intended users'), 'Identify the people or systems that use, operate, administer, or depend on the capability. Capture their goals, permissions, constraints, and failure consequences; representative user scenarios should be used to validate requirements and design.'),
    (('use cases', 'workflows', 'workflow'), 'Describe the end-to-end situation from trigger through successful completion, including decisions, handoffs, exceptions, and error paths. A workflow is sufficiently defined when a reviewer can explain what the user does, what the system does, and what evidence confirms success.'),
    (('non-goals', 'explicit exclusions'), 'State what the project or sprint will not deliver. This protects the approved objective from quiet expansion and gives reviewers a clear basis for rejecting work that belongs in a later increment.'),
    (('principles',), 'Express the rule that should guide recurring trade-offs when detailed requirements do not provide an answer. Teams should test proposed changes against the principle and record any deliberate exception.'),
    (('architecture',), 'Specify the structural boundary or decision clearly enough that implementation teams can comply without guessing. The record should identify the approved approach, its rationale, affected components, constraints, alternatives considered, and conditions that would trigger reconsideration.'),
    (('technology', 'framework', 'stack'), 'Name the approved technology and the reason it is appropriate for the product, team, security posture, and operating environment. New technology should be evaluated for supportability, licensing, integration cost, lifecycle risk, and migration impact before adoption.'),
    (('data',), 'Identify the information involved, where it originates, who owns it, how sensitive it is, where it may travel, and how long it is retained. Design and test controls for validation, access, privacy, recovery, and deletion in proportion to the data’s classification.'),
    (('integration', 'apis', 'api'), 'Define the contract between systems, including ownership, authentication, data mapping, validation, timeouts, retries, error handling, versioning, monitoring, and support. Test both normal exchanges and failures such as unavailable services, invalid payloads, duplicate messages, and partial processing.'),
    (('hosting', 'infrastructure', 'environments'), 'Document where the application runs and how development, test, staging, and production are separated. Include ownership, configuration boundaries, capacity assumptions, network controls, recovery expectations, and the process for promoting changes between environments.'),
    (('dependency', 'dependencies'), 'List the internal and external capabilities that must exist before the work can succeed. Assign an owner, expected availability, compatibility requirement, and contingency to each material dependency so it can be monitored rather than discovered late.'),
    (('authentication', 'identity'), 'Define how an identity is established and verified, including supported sign-in methods, credential or token handling, recovery, session behavior, and assurance requirements. Test successful access as well as expired, revoked, missing, and fraudulent credentials.'),
    (('authorization', 'permissions'), 'Define what each role may view, create, change, approve, or administer. Enforce authorization on the server or trusted service boundary and verify denial cases so the interface cannot grant access merely by hiding controls.'),
    (('secrets',), 'Keep credentials, tokens, and keys out of source code, logs, prompts, and ordinary configuration files. Use an approved secrets service, least-privilege access, rotation procedures, expiration, and monitoring for use or disclosure.'),
    (('logging', 'observability', 'monitoring'), 'Define the events, metrics, traces, and alerts needed to understand system health, user-impacting failures, security activity, and business outcomes. Logs should provide diagnostic context without exposing sensitive data, and alerts should have owners and response instructions.'),
    (('security', 'vulnerabilities', 'attack surface'), 'Identify threats and required controls early, then verify them with design review, automated checks, and targeted testing. Findings should have severity, ownership, remediation expectations, evidence of validation, and an explicit risk decision if not corrected before release.'),
    (('coding standards', 'repository structure', 'branching strategy'), 'Turn the rule into repository-level instructions that developers and AI agents can follow consistently. Compliance should be visible through review, automated checks, naming conventions, protected branches, and documented exceptions.'),
    (('testing', 'tests', 'test', 'verification', 'acceptance criteria'), 'State the observable condition that demonstrates correct behavior and the method used to verify it. Include normal, boundary, failure, permission, integration, and regression scenarios; retain results so approval is based on evidence rather than confidence alone.'),
    (('documentation',), 'Identify the audience and the task the documentation must support, then assign an owner and update point. User, developer, deployment, configuration, support, and decision documentation should be reviewed with the same change that makes it necessary.'),
    (('objective', 'desired outcome', 'success criteria', 'business value', 'value'), 'Translate the aspiration into a measurable or observable result with an owner and time horizon. The team should be able to compare the delivered behavior with the intended outcome and decide whether further work is warranted.'),
    (('scope',), 'Define the capabilities, users, data, interfaces, and environments included in the work. Pair the boundary with explicit exclusions and a change process so additions are evaluated for schedule, risk, architecture, and test impact before commitment.'),
    (('constraints', 'boundaries'), 'Record the condition that limits available choices, why it exists, and who may approve an exception. Examples include regulatory obligations, supported platforms, delivery dates, data residency, budget, or compatibility requirements.'),
    (('unknown', 'unresolved questions', 'unresolved decisions'), 'Record the uncertainty rather than converting it into an assumption. Assign an owner, a method for resolving it, a due date, and the work that must pause or remain provisional until an answer exists.'),
    (('current process',), 'Map how the work is performed today, including handoffs, delays, duplicate entry, manual controls, workarounds, and failure points. This baseline prevents the project from automating an inefficient process without understanding the actual problem.'),
    (('pain points',), 'Describe the specific friction, frequency, affected users, consequence, and current workaround. Prioritize pain points using evidence such as time lost, error rates, support volume, financial impact, or risk exposure.'),
    (('available data',), 'Inventory the data that can support the product and assess its quality, timeliness, completeness, permissions, bias, and ownership. A sample should be examined before design assumptions are based on it.'),
    (('user experience', 'usability', 'accessibility', 'responsive behavior', 'navigation', 'design-system'), 'Define and test how users discover, understand, complete, recover from, and confirm the task across supported devices and assistive technologies. Use prototypes and representative users where possible, and record findings as requirements or remediation work.'),
    (('error', 'failure conditions', 'error states', 'empty states'), 'Specify what can fail, how the system detects it, what the user sees, what is logged, and how recovery occurs. Tests should verify that failures are safe, understandable, observable, and do not corrupt or expose data.'),
    (('configuration',), 'Separate environment-specific settings from code and document allowed values, defaults, ownership, validation, and change control. Sensitive values belong in approved secret storage, and production configuration changes should be traceable and reversible.'),
    (('migration',), 'Define how data, schema, configuration, or users move from the prior state to the new one. Include validation, rehearsal, compatibility, downtime expectations, rollback or forward-fix strategy, and reconciliation evidence.'),
    (('rollback', 'recovery', 'backup'), 'Specify the condition that triggers recovery, the responsible owner, the technical steps, the recovery objective, and the evidence required to declare service restored. Rehearse the procedure before relying on it for a high-risk release.'),
    (('deployment', 'release'), 'Use a repeatable, authorized process that identifies the exact version, environment, configuration, migrations, approvals, monitoring, and rollback point. Preserve the deployment result and any deviations in the release record.'),
    (('support', 'operational ownership', 'responsible owner'), 'Name the individual or team that receives issues and owns service outcomes after release. Provide contact paths, severity definitions, escalation rules, service expectations, diagnostic access, and known-issue guidance.'),
    (('incident',), 'Treat the event as both a restoration problem and a source of learning. Preserve a timeline, impact assessment, containment and recovery actions, contributing conditions, corrective work, owners, and verification that prevention measures were completed.'),
    (('risk', 'blockers'), 'Describe the uncertain event or impediment, its likelihood and impact, the affected milestone or outcome, the mitigation, the owner, and the trigger for escalation. Review material risks regularly and close them only with evidence.'),
    (('milestone', 'sequencing'), 'Connect the date or order to a meaningful capability, dependency, or decision rather than using it as a reporting label. Define entry and exit conditions so progress reflects completed outcomes instead of elapsed time.'),
    (('performance', 'capacity'), 'Set measurable expectations for response time, throughput, concurrency, resource use, and degradation under load. Test representative and peak conditions, monitor the same indicators in production, and define thresholds that require action.'),
    (('version',), 'Assign a unique version to the released software and connect it to source, build evidence, configuration, migrations, approvals, and release notes. This allows operations to identify what is running and reproduce or roll back the release.'),
    (('known issues',), 'Record unresolved behavior with severity, impact, workaround, owner, and planned disposition. Users and support teams should know what to expect, and release approvers should explicitly accept the residual risk.'),
    (('feedback',), 'Provide a defined channel for collecting the observation, connecting it to affected users and evidence, and routing it to product review. Feedback becomes actionable only after it is classified, prioritized, owned, and traced to a decision.'),
]


def normalize_item(item):
    clean = re.sub(r'[;,.?]+$', '', item.strip()).strip()
    clean = re.sub(r'[;,:]?\s+(and|or)$', '', clean, flags=re.IGNORECASE).strip()
    return clean


def label_for(item):
    clean = normalize_item(re.sub(r'\*\*', '', item))
    if len(clean) <= 58:
        return clean[0].upper() + clean[1:] if clean else 'Guidance'
    words = clean.split()
    return ' '.join(words[:7]).rstrip(':')


def expansion_for(item, section, subsection):
    clean = normalize_item(re.sub(r'\*\*', '', item))
    lower = clean.lower()
    if lower in EXACT:
        return EXACT[lower]
    for keywords, guidance in KEYWORD_GUIDANCE:
        if any(keyword in lower for keyword in keywords):
            return guidance
    context = subsection or section
    return (
        f'Within {context}, this item should be converted into a specific, owned action rather than treated as a reminder. '
        'Document the expected result, responsible role, dependencies, evidence of completion, and any exception or residual risk. '
        'Reviewers should be able to determine what was done, why it was sufficient, and where the supporting record is stored.'
    )


def add_expanded_item(doc, item, section, subsection):
    p = doc.add_paragraph(style='Expanded Guidance')
    label = label_for(item)
    run = p.add_run(label + '. ')
    set_font(run, size=10.5, bold=True)
    run = p.add_run(expansion_for(item, section, subsection))
    set_font(run, size=10.5)


def create_bullet_numbering(doc):
    numbering = doc.part.numbering_part.element
    abstract_ids = [int(node.get(qn('w:abstractNumId'))) for node in numbering.findall(qn('w:abstractNum'))]
    num_ids = [int(node.get(qn('w:numId'))) for node in numbering.findall(qn('w:num'))]
    abstract_id = max(abstract_ids, default=0) + 1
    num_id = max(num_ids, default=0) + 1

    abstract = OxmlElement('w:abstractNum')
    abstract.set(qn('w:abstractNumId'), str(abstract_id))
    multi_level = OxmlElement('w:multiLevelType')
    multi_level.set(qn('w:val'), 'singleLevel')
    abstract.append(multi_level)

    level = OxmlElement('w:lvl')
    level.set(qn('w:ilvl'), '0')
    start = OxmlElement('w:start')
    start.set(qn('w:val'), '1')
    num_fmt = OxmlElement('w:numFmt')
    num_fmt.set(qn('w:val'), 'bullet')
    level_text = OxmlElement('w:lvlText')
    level_text.set(qn('w:val'), '•')
    level_justification = OxmlElement('w:lvlJc')
    level_justification.set(qn('w:val'), 'left')
    paragraph_properties = OxmlElement('w:pPr')
    tabs = OxmlElement('w:tabs')
    tab = OxmlElement('w:tab')
    tab.set(qn('w:val'), 'num')
    tab.set(qn('w:pos'), '360')
    tabs.append(tab)
    indentation = OxmlElement('w:ind')
    indentation.set(qn('w:left'), '360')
    indentation.set(qn('w:hanging'), '240')
    paragraph_properties.extend([tabs, indentation])
    run_properties = OxmlElement('w:rPr')
    fonts = OxmlElement('w:rFonts')
    fonts.set(qn('w:ascii'), 'Arial')
    fonts.set(qn('w:hAnsi'), 'Arial')
    run_properties.append(fonts)
    level.extend([start, num_fmt, level_text, level_justification, paragraph_properties, run_properties])
    abstract.append(level)
    numbering.append(abstract)

    num = OxmlElement('w:num')
    num.set(qn('w:numId'), str(num_id))
    abstract_ref = OxmlElement('w:abstractNumId')
    abstract_ref.set(qn('w:val'), str(abstract_id))
    num.append(abstract_ref)
    numbering.append(num)
    return num_id


def create_decimal_numbering(doc):
    numbering = doc.part.numbering_part.element
    abstract_ids = [int(node.get(qn('w:abstractNumId'))) for node in numbering.findall(qn('w:abstractNum'))]
    num_ids = [int(node.get(qn('w:numId'))) for node in numbering.findall(qn('w:num'))]
    abstract_id = max(abstract_ids, default=0) + 1
    num_id = max(num_ids, default=0) + 1

    abstract = OxmlElement('w:abstractNum')
    abstract.set(qn('w:abstractNumId'), str(abstract_id))
    multi_level = OxmlElement('w:multiLevelType')
    multi_level.set(qn('w:val'), 'singleLevel')
    abstract.append(multi_level)

    level = OxmlElement('w:lvl')
    level.set(qn('w:ilvl'), '0')
    start = OxmlElement('w:start')
    start.set(qn('w:val'), '1')
    num_fmt = OxmlElement('w:numFmt')
    num_fmt.set(qn('w:val'), 'decimal')
    level_text = OxmlElement('w:lvlText')
    level_text.set(qn('w:val'), '%1.')
    level_justification = OxmlElement('w:lvlJc')
    level_justification.set(qn('w:val'), 'left')
    paragraph_properties = OxmlElement('w:pPr')
    tabs = OxmlElement('w:tabs')
    tab = OxmlElement('w:tab')
    tab.set(qn('w:val'), 'num')
    tab.set(qn('w:pos'), '420')
    tabs.append(tab)
    indentation = OxmlElement('w:ind')
    # Leave enough room for two-digit procedure numbers before the list text.
    indentation.set(qn('w:left'), '540')
    indentation.set(qn('w:hanging'), '360')
    paragraph_properties.extend([tabs, indentation])
    run_properties = OxmlElement('w:rPr')
    fonts = OxmlElement('w:rFonts')
    fonts.set(qn('w:ascii'), 'Arial')
    fonts.set(qn('w:hAnsi'), 'Arial')
    run_properties.append(fonts)
    level.extend([start, num_fmt, level_text, level_justification, paragraph_properties, run_properties])
    abstract.append(level)
    numbering.append(abstract)

    num = OxmlElement('w:num')
    num.set(qn('w:numId'), str(num_id))
    abstract_ref = OxmlElement('w:abstractNumId')
    abstract_ref.set(qn('w:val'), str(abstract_id))
    num.append(abstract_ref)
    numbering.append(num)
    return num_id


def apply_numbering(paragraph, num_id):
    p_pr = paragraph._p.get_or_add_pPr()
    num_pr = OxmlElement('w:numPr')
    ilvl = OxmlElement('w:ilvl')
    ilvl.set(qn('w:val'), '0')
    num_id_node = OxmlElement('w:numId')
    num_id_node.set(qn('w:val'), str(num_id))
    num_pr.extend([ilvl, num_id_node])
    p_pr.append(num_pr)


def add_action_list(doc, items, num_id):
    for label, description in items:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(5)
        p.paragraph_format.line_spacing = 1.1
        apply_numbering(p, num_id)
        run = p.add_run(label + ' — ')
        set_font(run, size=10.5, bold=True)
        run = p.add_run(description)
        set_font(run, size=10.5)


def add_lifecycle_list(doc, num_id):
    add_action_list(doc, LIFECYCLE_STAGES, num_id)


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        tc_pr.append(shd)
    shd.set(qn('w:fill'), fill)


def set_cell_margins(cell, top=90, start=120, bottom=90, end=120):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.find(qn('w:tcMar'))
    if tc_mar is None:
        tc_mar = OxmlElement('w:tcMar')
        tc_pr.append(tc_mar)
    for side, value in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        node = tc_mar.find(qn(f'w:{side}'))
        if node is None:
            node = OxmlElement(f'w:{side}')
            tc_mar.append(node)
        node.set(qn('w:w'), str(value))
        node.set(qn('w:type'), 'dxa')


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    marker = OxmlElement('w:tblHeader')
    marker.set(qn('w:val'), 'true')
    tr_pr.append(marker)


def set_table_geometry(table, widths_dxa):
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn('w:tblW'))
    if tbl_w is None:
        tbl_w = OxmlElement('w:tblW')
        tbl_pr.append(tbl_w)
    tbl_w.set(qn('w:w'), str(sum(widths_dxa)))
    tbl_w.set(qn('w:type'), 'dxa')
    tbl_ind = OxmlElement('w:tblInd')
    tbl_ind.set(qn('w:w'), '120')
    tbl_ind.set(qn('w:type'), 'dxa')
    tbl_pr.append(tbl_ind)
    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths_dxa:
        col = OxmlElement('w:gridCol')
        col.set(qn('w:w'), str(width))
        grid.append(col)
    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            tc_w = cell._tc.get_or_add_tcPr().find(qn('w:tcW'))
            if tc_w is None:
                tc_w = OxmlElement('w:tcW')
                cell._tc.get_or_add_tcPr().append(tc_w)
            tc_w.set(qn('w:w'), str(widths_dxa[idx]))
            tc_w.set(qn('w:type'), 'dxa')
            set_cell_margins(cell)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def parse_markdown(doc, lines):
    i = 0
    source_title_seen = False
    section = ''
    subsection = ''
    section_index = 0
    bullet_num_id = create_bullet_numbering(doc)
    lifecycle_num_id = create_decimal_numbering(doc)
    while i < len(lines):
        raw = lines[i].rstrip()
        stripped = raw.strip()
        if not stripped or stripped == '---':
            i += 1
            continue

        if stripped.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s:\-\|]+\|$', lines[i + 1].strip()):
            headers = [c.strip() for c in stripped.strip('|').split('|')]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i += 1
            table = doc.add_table(rows=1, cols=len(headers))
            table.style = 'Table Grid'
            for cell, value in zip(table.rows[0].cells, headers):
                set_cell_shading(cell, LIGHT_GRAY)
                p = cell.paragraphs[0]
                p.paragraph_format.space_after = Pt(0)
                add_inline(p, value, size=9.5, bold_default=True)
            for row_data in rows:
                cells = table.add_row().cells
                for cell, value in zip(cells, row_data):
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_after = Pt(0)
                    add_inline(p, value, size=9.3)
            set_repeat_table_header(table.rows[0])
            set_table_geometry(table, [2500, 6860])
            doc.add_paragraph()
            continue

        heading = re.match(r'^(#{1,4})\s+(.*)$', stripped)
        if heading:
            md_level = len(heading.group(1))
            text = heading.group(2)
            if md_level == 1 and not source_title_seen:
                source_title_seen = True
                i += 1
                continue
            section_match = re.match(r'^([1-9]|1[0-9])\.\s+', text)
            if section_match:
                section = CHAPTER_TITLES[int(section_match.group(1))]
                subsection = ''
                section_index = int(section_match.group(1))
                add_chapter_opener(doc, section_index)
            else:
                subsection = text
                p = doc.add_paragraph(style='Heading 2')
                add_inline(p, text)
            i += 1
            continue

        if stripped.startswith('>'):
            p = doc.add_paragraph(style='Governance Quote')
            add_inline(p, stripped[1:].strip(), size=11)
            i += 1
            continue

        if stripped.strip('*') == LIFECYCLE_PROGRESSION:
            add_lifecycle_list(doc, lifecycle_num_id)
            i += 1
            continue

        arrow_text = stripped.strip('*')
        if arrow_text in ARROW_LISTS:
            list_kind, items = ARROW_LISTS[arrow_text]
            num_id = bullet_num_id if list_kind == 'bullet' else create_decimal_numbering(doc)
            add_action_list(doc, items, num_id)
            i += 1
            continue

        bullet = re.match(r'^\*\s+(.*)$', stripped)
        if bullet:
            add_expanded_item(doc, bullet.group(1), section, subsection)
            i += 1
            continue

        numbered = re.match(r'^\d+\.\s+(.*)$', stripped)
        if numbered:
            add_expanded_item(doc, numbered.group(1), section, subsection)
            i += 1
            continue

        para_parts = [stripped]
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if not nxt or nxt == '---' or re.match(r'^(#{1,4})\s+', nxt) or nxt.startswith('>') or re.match(r'^\*\s+', nxt) or re.match(r'^\d+\.\s+', nxt) or nxt.startswith('|'):
                break
            para_parts.append(nxt)
            i += 1
        p = doc.add_paragraph()
        add_inline(p, ' '.join(para_parts))


def main():
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Inches(1)
    sec.bottom_margin = Inches(1)
    sec.left_margin = Inches(1)
    sec.right_margin = Inches(1)
    sec.header_distance = Inches(0.492)
    sec.footer_distance = Inches(0.492)
    configure_styles(doc)
    add_header_footer(sec)
    add_cover(doc)
    doc.add_page_break()
    add_contents(doc)
    parse_markdown(doc, SOURCE.read_text(encoding='utf-8').splitlines())
    disable_automatic_hyphenation(doc)

    settings = doc.settings._element
    update = settings.find(qn('w:updateFields'))
    if update is None:
        update = OxmlElement('w:updateFields')
        settings.append(update)
    update.set(qn('w:val'), 'true')

    props = doc.core_properties
    props.title = 'SDLC & Deliverance Governance Framework'
    props.subject = 'Expanded AI-Assisted Software Development Lifecycle and Delivery Governance guidance'
    props.keywords = 'SDLC, governance, software delivery, AI-assisted development, lifecycle controls'
    props.author = 'OpenAI Codex'
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == '__main__':
    main()
