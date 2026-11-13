# Security Policy - Universal AI Songwriter (UAS)

---

## 1. Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |

---

## 2. Reporting Security Vulnerabilities

If you discover a security vulnerability in UAS or its MCP server implementation, please report it privately:

- **Email**: security@universal-ai-songwriter.com
- Do NOT open a public GitHub issue for sensitive security vulnerabilities.
- We will acknowledge receipt within 48 hours and provide a coordinated disclosure timeline.

---

## 3. Zero Credential Principle

- **No Hardcoded Secrets**: UAS contains zero hardcoded API keys, tokens, or credentials.
- **Isolated Execution**: Local CLI and MCP commands run in standard sandboxed terminal environments with zero network listening requirements by default.
