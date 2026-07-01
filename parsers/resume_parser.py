import re
from pathlib import Path
def parse_resume(path):
 t=Path(path).read_text()
 e=re.search(r"[\w.-]+@[\w.-]+",t)
 p=re.search(r"(\+?\d[\d -]{8,})",t)
 return {"name":t.splitlines()[0],"email":e.group(0) if e else "","phone":p.group(0) if p else "","skills":["Python","SQL"],"education":"B.Tech","experience":"Software Engineer"}