# AI SQL Injection Detector: Five Patterns, Honest Limits

A small Python teaching example that checks one query string or each line of a log file against five regex heuristics, then optionally asks a model for a second opinion on suspicious lines, or every line in deep mode. It does not block, connect to a database, or prove input safe. Parameterized queries are the defence; this is log triage only.

Full write-up: https://muhammadrauf.com/ai-sql-injection-detector-python-regex/

## Honest scope, read first

Checked on 2026-12-27 with synthetic probes and both unit tests, no live model call. UNION ALL SELECT, comment separated keywords, quoted and spaced tautologies, time based shapes, stacked SELECT, and percent encoded payloads are missed, because there is no decoding, normalisation, or SQL parser. Prose containing the drop table phrase and any line ending in two hyphens are flagged. Log mode treats each line as one query, with no parameter extraction, grouping, or outcome correlation. The raw line is echoed to the console and, in deep or suspicious mode, sent unredacted to the model with no untrusted data boundary, although the PRD warns about exactly that. Replies are printed unvalidated, missing library or key and API errors still exit zero, and flagged lines exit zero too, so CI cannot gate on it. Deep mode makes one external call per line with no batching, cache, timeout, or cost cap.

## Features

- Five regex heuristics: UNION SELECT, OR numeric tautology, trailing comment, DROP TABLE, semicolon EXEC
- Single query mode and line by line log mode
- Optional model deep scan with fifty token reply cap
- Two unit tests covering benign and classic payload shapes

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-SQL-Injection-Detector.git
cd AI-SQL-Injection-Detector
pip install -r requirements.txt
python src/ai_sqli_detector.py --query "admin' OR 1=1--"
```

Python 3.9 or newer. Use synthetic or sanitised logs for learning. Do not run deep mode on production logs without approval for external processing, because raw lines leave the machine unredacted.

## Real defence order

1. Parameterize every query with prepared statements and bound parameters.
2. Allowlist table names, columns, sort direction, and operators from fixed code maps.
3. Use least privilege database accounts.
4. Log structured, redacted events and alert on probing across time, address, and session.
5. Keep a tuned WAF as backstop telemetry, and use detectors like this only for triage.

## Testing

```bash
python -m unittest discover -s tests -v
```

Two tests pass. Needed coverage: UNION ALL, comment separation, quoted and spaced tautologies, time based shapes, encoded payloads, prose false positives, log parsing, planted instruction lines, and model failure replies.

## Limitations

- Five spelling patterns, no decoding, parser, dialect, or measured precision and recall
- Whole log lines judged and echoed, no parameter extraction or correlation
- Model input unredacted without data boundary, reply unvalidated, one call per line in deep mode
- Flagged lines, skipped scans, and model errors all exit zero

## Contributing

See CONTRIBUTING.md. Synthetic payloads only, evidence and honest coverage before new pattern claims.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
