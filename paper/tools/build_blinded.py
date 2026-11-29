"""Create an anonymized peer-review copy from the canonical manuscript."""
from pathlib import Path
import re
import subprocess
import sys

source = Path("paper/Research_Paper_Final_Candidate_v1.0.md")
target = Path("paper/Research_Paper_Final_Candidate_v1.0_Blinded.md")
text = source.read_text(encoding="utf-8")
text = re.sub(r"^\*\*Author:\*\*.*$", "**Author:** [Blinded for peer review]", text, flags=re.M)
text = re.sub(r"^\*\*Affiliation:\*\*.*$", "**Affiliation:** [Blinded for peer review]", text, flags=re.M)
text = re.sub(r"^\*\*Study context:\*\*.*$", "**Study context:** [Details withheld for double-anonymized review]", text, flags=re.M)
text = re.sub(r"(?ms)^## Acknowledgements\n.*?(?=^## |\Z)", "## Acknowledgements\n[Removed for double-anonymized peer review]\n\n", text)
text = text.replace("Vetology", "the programme provider").replace("BetterLogic", "the programme provider")
target.write_text(text, encoding="utf-8")
subprocess.run([sys.executable, "paper/tools/build_docx.py", str(target)], check=True)
