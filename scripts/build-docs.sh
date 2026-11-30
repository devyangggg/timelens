#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
: "${PLANTUML_JAR:?Set PLANTUML_JAR to a local PlantUML jar}"
python3 scripts/render-gantt.py
python3 scripts/fix-prototype-pagination.py
java -jar "$PLANTUML_JAR" -tpng 'docs/uml/**/diagram.puml'
for folder in proposal prototype; do (cd "docs/$folder" && tectonic report.tex); done
(cd docs/test-cases && tectonic test-cases.tex)
(cd docs/final && tectonic report.tex && tectonic presentation.tex)
(cd docs/proposal && tectonic presentation.tex)
