# AI SQL Injection Detector

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## White-Hat Educational Disclaimer
**WARNING:** This tool is purely for educational purposes and white-hat security auditing. It should only be used on your own infrastructure or logs, and never for malicious intent.

## Description
The AI SQL Injection Detector uses regex heuristics combined with OpenAI's LLM to analyze query strings or application logs for potential SQL injection vulnerabilities or logic abuse.

## Features
- Fast regex-based heuristic analysis.
- Semantic analysis via OpenAI for contextual threat detection.
- Deep scan mode for analyzing every line in a log.
- CLI formatting for clear, actionable reporting.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` environment variable.

## Usage
Run a single query check:
```bash
python src/ai_sqli_detector.py --query "admin' OR 1=1--"
```

Run a log scan:
```bash
python src/ai_sqli_detector.py --log access.log --deep
```
