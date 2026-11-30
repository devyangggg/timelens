# Formatting review and submission audit

Reviewed on 1 December 2026. [Open the before-and-after gallery](index.html). The screenshots under `images/` preserve genuine pre-edit and rebuilt output; they are not mockups.

## Corrections

| Artifact | Before | After |
| --- | --- | --- |
| Class UML | Two relationship labels collided above TaskHistory | Shortened separate labels; foreign-key explanation moved into a note |
| State UML | Self-loop labels overprinted each other | Two separate internal-action rows in PENDING; wrapped completion label |
| Deployment UML | Wide nested layout reduced print readability | Shorter container titles, stacked artifacts and compact deployment note |
| Sequence UML | SQLite-only database label despite PostgreSQL deployment | Production/local database labels corrected; repeated bottom participant boxes removed |
| Gantt chart | Date axis displayed ordinal numbers; task labels ran into bar boundaries | Calendar dates, separate task labels, consistent phase colors and vector PDF; original planned intervals preserved |
| Final report | Diagrams left aligned; portrait Gantt; duplicate test/report folios; mostly empty test heading page | Centered diagrams, landscape Gantt and inline test cases with continuous report page numbers |
| Test cases | One final case stranded on a nearly blank third page | Two balanced pages, eight complete cases on each; shared case source for report and standalone PDF |
| Prototype presentation | Folios 03, 04, 06, 08 and 09 wrapped into two lines | All ten folios aligned horizontally; original slide content retained |
| Final/proposal presentations | Dense footers and small text | Larger base font, consistent side margins and simple page counts; required final section order preserved |
| Prototype report | Long unbroken equation; section heading separated from its body | Aligned multiline equation and protected section spacing |
| Proposal report | Overfull paragraph extended beyond text margin | Paragraph reflowed within the margin |
| Prototype metric wording | MAE described as prediction error | Corrected to original-estimate error to match `src/lib/analytics.ts` |

## Original evaluation requirements

| Requirement | Result and evidence |
| --- | --- |
| 1. Project source code | Present under `MVP/` |
| 2. Prototype report .tex/PDF and presentation PDF | All present under `docs/prototype/` |
| 3. One Markdown journal per member | Three named `.md` journals under `Journal/`, with recorded team contributions preserved |
| 4. Final report .tex/PDF and presentation PDF | All present under `docs/final/` |
| 5. Eight UML diagrams, separate folders under docs/ | Eight folders under `docs/uml/`, each with editable `.puml` and PNG; use case, activity, class, sequence, state, component, deployment and package |
| 6. Gantt PDF under docs/ | `docs/gantt/gantt.pdf`, with readable calendar ticks |
| 7. Test cases PDF under docs/ | `docs/test-cases/test-cases.pdf`, all 16 specifications |
| 8. GitHub Pages link | https://devyangggg.github.io/timelens/ returned HTTP 200 during this review |
| 9. Proposal report .tex/PDF and presentation PDF | All present under `docs/proposal/` |
| 10. Deployed working demonstration | https://timelens-ai.vercel.app returned HTTP 200 and passed the full browser smoke flow during this review |
| Final presentation order | Confirmed after title slide: Introduction → Background → Problem Statement → Your Solution → Results |
| Dedicated final-report section | All eight rendered UML diagrams, vector Gantt and all 16 test cases are included under section 6 |

The evaluation notice did not name the required eight UML types. The eight supplied are listed above; no claim is made about a separate course-specific list that was not provided. The Gantt remains the historical **planned** timeline, not fabricated actual completion dates. Attendance and the in-person demonstration remain the team's responsibility.

## Validation and reproducibility

- Visually inspected rendered pages of all eight submission PDFs and all eight current UML diagrams. Archived proposal materials remain available as historical sources.
- `python3 scripts/audit-deliverables.py` passes file-format, journal, diagram-folder, report-embedding, slide-order, prototype-folio, download-link and text-boundary checks; details in [audit.json](audit.json). Text-boundary checks do not replace visual overlap inspection.
- `npm test`: 12/12 passed. Production browser smoke: reset, empty-title validation, create at 95m, persist after reload, delay to 130m, complete, and final reset all passed, without browser errors. This review did not rerun a production deployment-persistence experiment or benchmark prediction accuracy.
- Rebuild with `python3 -m pip install -r scripts/requirements-docs.txt`, then `PLANTUML_JAR=/path/to/plantuml.jar ./scripts/build-docs.sh`.
- Reports rebuild without overfull-box warnings. Beamer retains its existing initialization warning about a character in `nullfont`; rendered slides were inspected and no missing visible slide text was found.
- Canonical submission documents are under `docs/`; original files under `Proposal/` and archived proposal diagrams remain historical references.
- `understand.md` remains locally excluded and untracked. The pre-existing `.DS_Store` change was not included in this work.
