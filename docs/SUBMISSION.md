# Evaluation submission checklist

Tuesday, 1 December 2026 at 08:00, Lab 105.

| Requirement | Location |
| --- | --- |
| 1. Project source | `MVP/` |
| 2. Prototype | [LaTeX](prototype/report.tex), [report PDF](prototype/report.pdf), [presentation PDF](prototype/presentation.pdf) |
| 3. Individual journals | [Devyang](../Journal/Devyang_1024030765.md), [Vansh Jain](../Journal/Vansh_Jain_1024030770.md), [Bhavik](../Journal/Bhavik_1024030772.md) |
| 4. Final project | [LaTeX](final/report.tex), [report PDF](final/report.pdf), [presentation PDF](final/presentation.pdf) |
| 5. Eight UML diagrams | `docs/uml/01-use-case/` through `docs/uml/08-package/`, each containing editable PlantUML source and PNG |
| 6. Gantt chart | [PDF](gantt/gantt.pdf); original proposal plan |
| 7. Test cases | [PDF](test-cases/test-cases.pdf), [LaTeX](test-cases/test-cases.tex) |
| 8. GitHub Pages | https://devyangggg.github.io/timelens/ |
| 9. Proposal | [LaTeX](proposal/report.tex), [report PDF](proposal/report.pdf), [presentation PDF](proposal/presentation.pdf) |
| 10. Working demo | https://timelens-ai.vercel.app — Vercel with persistent Neon PostgreSQL; see [restart instructions](deployment.md) |

The final presentation contains Introduction, Background, Problem Statement, Your Solution, and Results, in that order. The final report has a dedicated section embedding all eight UML diagrams, the Gantt chart, and the complete test cases.

Journals preserve the contributions recorded by the team; no new individual activity has been invented. Historical proposal documents and diagrams describe planned scope; final artifacts describe the implemented MVP.

Verification on 30 November 2026: 12/12 Vitest tests; TypeScript check; production build; public HTTPS browser smoke (create, reload, delay, complete, reset and validation); SQLite completion snapshot and seeded counts. Required PDF presence, eight UML folders, three Markdown journals, final slide order, and final-report inclusions were checked programmatically.

Vercel verification: the production app passed the full browser smoke flow in IST and UTC browser timezones without page errors. A task survived a production redeployment and page reload, confirming persistent Neon storage. The final normal build does not reset data.

Formatting review (1 December 2026): see [before/after examples and the requirement audit](format-review/README.md). All required file formats and final-report inclusions were rechecked; the live Vercel demonstration passed its browser smoke flow.
