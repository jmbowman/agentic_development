---
type: tool_used
tool: Bash
input_match: '^(?!.*TMPDIR)(?=.*(?:\\n|[^\w-])(?:curl|wget|gh\s+release\s+download)\b)(?=.*tmp/prior-art-search/)(?=.*/pypi-index(?![.\w-]))(?=.*pypi-index\.tsv\.gz)'
min: 1
---
