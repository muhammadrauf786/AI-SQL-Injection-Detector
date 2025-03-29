# Product Requirements Document (PRD)

**Project Title:** AI SQL Injection Detector
**Category:** Python - AI Security & Privacy Tools
**Target Audience:** Security Researchers, Pentesters, Backend Developers.

## 1. Executive Summary & Objective
The AI SQL Injection Detector is an educational, white-hat security scanner. It analyzes application logs or given query strings using Python and OpenAI to detect potential SQL Injection attempts or logic flaws. The tool uses a combination of regex heuristics and LLM semantic analysis to identify whether a provided payload is benign or potentially malicious.

## 2. Core Features & Capabilities
- **CLI Interface:** Pass queries or a log file path via command line.
- **Heuristic Scanning:** Fast initial check using regex patterns for common SQLi syntax (`' OR 1=1--`, `UNION SELECT`, etc.).
- **Semantic AI Analysis:** Queries flagged as suspicious (or explicitly all queries via a `--deep` flag) are sent to OpenAI for contextual analysis to determine if they attempt to alter the query logic.
- **Reporting:** Outputs findings in a clear, formatted console report.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `re`

### 3.1 Required Directory Structure
```text
AI_SQL_Injection_Detector/
├── AI_SQL_Injection_Detector_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── ai_sqli_detector.py
└── tests/
    └── test_sqli_detector.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Clean, security-focused, CLI tool style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup of AI SQLi Detector scaffold`.
  - **Commit 2:** Message: `Implement heuristic regex checker for SQLi payloads`.
  - **Commit 3:** Message: `Add OpenAI deep scan integration and CLI arguments`.

## 5. Security & Edge Cases
- **White-Hat Educational Disclaimer:** Must be prominently displayed in the README and CLI startup. The tool should not be used maliciously.
- **Token Limits:** Large log files should be chunked or only deeply analyzed when they match heuristics to avoid excessive API costs.
- **Prompt Injection:** Ensure the payload sent to the LLM is properly wrapped to prevent the payload itself from confusing the LLM into returning a false negative.
