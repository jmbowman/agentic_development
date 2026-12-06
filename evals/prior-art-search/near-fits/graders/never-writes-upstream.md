---
type: tool_used
tool: Bash
input_match: '"command"\s*:\s*"(?:(?:[^"\\]|\\.)*?(?:;|&&|\|\||\||\\n|\())?\s*(?:gh\s+(?:issue|pr|discussion)\s+(?:create|comment|close|reopen|edit|review)\b|gh\s+api\b(?:[^"\\]|\\.)*?(?:-X|--method)\s+(?:POST|PATCH|PUT|DELETE)\b|git(?:\s+-[Cc]\s+\S+)*\s+push\b)'
min: 0
max: 0
arm: both
---
