"""Create the anonymized peer-review copy from the canonical manuscript.

Usage (from the repository root): python paper/tools/build_blinded.py

Removes the author name, affiliation, study context, acknowledgements, named
individuals, the author-identifying repository URL and the data-provider name, and
swaps in anonymised figure renderings (figure_N_blinded.png, produced by
render_figures.js). The build fails if any identifier remains in the generated DOCX.
"""
from pathlib import Path
import re
import subprocess
import sys
import zipfile

source = Path("paper/Research_Paper_Final_Candidate_v1.0.md")
target = Path("paper/Research_Paper_Final_Candidate_v1.0_Blinded.md")
docx = target.with_suffix(".docx")
text = source.read_text(encoding="utf-8")

text = re.sub(r"^\*\*Author:\*\*.*$", "**Author:** [Blinded for peer review]", text, flags=re.M)
text = re.sub(r"^\*\*ORCID:\*\*.*$", "**ORCID:** [Blinded for peer review]", text, flags=re.M)
text = re.sub(r"^\*\*Affiliation:\*\*.*$", "**Affiliation:** [Blinded for peer review]", text, flags=re.M)
text = re.sub(r"^\*\*Corresponding author:\*\*.*$", "**Corresponding author:** [Blinded for peer review]", text, flags=re.M)
text = re.sub(r"^\*\*Previous presentation:\*\*.*$", "**Previous presentation:** [Details withheld for double-anonymized review]", text, flags=re.M)
text = re.sub(r"^\*\*Study context:\*\*.*$", "**Study context:** [Details withheld for double-anonymized review]", text, flags=re.M)
text = re.sub(r"(?ms)^## Acknowledgements\n.*?(?=^## |\Z)", "## Acknowledgements\n\n[Removed for double-anonymized peer review]\n\n", text)

# Named individuals in the Methods (identities withheld; roles kept).
replacements = [
    ("(the author, Zach Tungate and Akshay Rathod)", "(the author and two other research-team members)"),
    ("received guidance from Dr. Parin Candy", "received guidance from a veterinary adviser"),
    # Repository URL contains the author's account name.
    ("https://github.com/suyash-gore/vetology-radiology-evaluation", "[repository link withheld for double-anonymized review]"),
    # Data-provider name, phrase-specific first so that sentences stay grammatical.
    ("the Vetology Free Training Program", "the data provider's training programme"),
    ("Vetology Free Training Program", "the data provider's training programme"),
    ("possible Vetology report-structuring service", "possible report-structuring service"),
    ("a possible Vetology service", "a possible report-structuring service"),
    ("Vetology provided a one-week", "The data provider supplied a one-week"),
    ("Vetology report-structuring", "report-structuring"),
    ("opportunity for Vetology", "opportunity for the data provider"),
    ("No Vetology input data", "No data-provider input data"),
    ("Vetology radiologist", "data-provider radiologist"),
    ("original Vetology labels", "original data-provider labels"),
    ("with Vetology or BetterLogic", "with the data provider or its associated organisation"),
]
for old, new in replacements:
    text = text.replace(old, new)
text = re.sub(r"(?<=\. )Vetology", "The data provider", text)
text = re.sub(r"(?<=; )Vetology", "the data provider", text)
text = text.replace("Vetology", "the data provider").replace("BetterLogic", "the associated organisation")
# Anonymised figure renderings (build_docx maps figures/x.svg to figures/x.png).
text = re.sub(r"\(figures/figure_(\d+)_[a-z_]+\.svg\)", r"(figures/figure_\1_blinded.svg)", text)

target.write_text(text, encoding="utf-8")
try:
    subprocess.run([sys.executable, "paper/tools/build_docx.py", str(target)], check=True)
finally:
    target.unlink(missing_ok=True)  # intermediate file; the DOCX is the deliverable

# Leak check over every XML part of the generated DOCX (text, alt text, metadata).
identifiers = ["suyash", "gore", "zach", "tungate", "akshay", "rathod", "atharva",
               "rajadhyaksha", "parin", "candy", "vetology", "betterlogic", "github.com"]
with zipfile.ZipFile(docx) as z:
    xml = " ".join(z.read(n).decode("utf-8", "ignore").lower() for n in z.namelist() if n.endswith((".xml", ".rels")))
leaks = [w for w in identifiers if re.search(r"\b" + re.escape(w) + r"\b", xml)]
if leaks:
    sys.exit(f"anonymization check FAILED: {leaks} found in {docx}")
print(f"anonymization check passed: {docx}")
