# TimeLens submission documents

Start with [SUBMISSION.md](SUBMISSION.md) for the evaluation checklist, or open [the website](https://devyangggg.github.io/timelens/).

- `proposal/`: proposal report (`.tex` / PDF), presentation (`.tex` / PDF), and archived original diagrams.
- `prototype/`: prototype report (`.tex` / PDF) and original prototype presentation PDF.
- `final/`: final report and presentation, both `.tex` / PDF.
- `uml/`: eight UML types, each in its own folder with PlantUML source and PNG.
- `gantt/`: original planned Gantt chart, PNG and PDF.
- `test-cases/`: test-case specification and execution status, `.tex` / PDF.
- `deployment.md`: live demo link, local fallback, and restart instructions.

Individual Markdown journals are under `Journal/` at repository root. Earlier files in `Proposal/` and `.txt` journals remain available for provenance.

Document rendering dependencies: Python packages in `scripts/requirements-docs.txt`, Java with PlantUML, and Tectonic. Run `python3 -m pip install -r scripts/requirements-docs.txt`, then `PLANTUML_JAR=/path/to/plantuml.jar ./scripts/build-docs.sh`. The prototype pagination script preserves the original presentation content and regenerates the corrected submission copy.
