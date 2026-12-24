![Business Impact Analysis Scorer banner](assets/banner.png)

# Business Impact Analysis Scorer

Scores business impact analysis (BIA) inputs - recovery time objective, recovery point objective, revenue impact per hour and regulatory exposure - to tier systems for disaster recovery and ISO 22301 business continuity planning.

![Cyber Legends logo](assets/cyber-legends-logo.png)

**Cyber Legends** - Imagin The Possibility - https://cyberlegends.org - info@cyberlegends.org
Author: Sajid Hussain Raza, Co-founder and Director, Cyber Legends, Lahore.
Domain: GRC / Resilience | Topics: `bia` `business-continuity` `disaster-recovery` `grc` `resilience` `iso22301` `python`

## Sample output chart

![Sample chart](assets/chart.png)

## Quick start

No dependencies. Python 3.9+.

```bash
git clone https://github.com/sajidhussainraza/business-impact-analysis-scorer.git
cd business-impact-analysis-scorer
python3 src/business_impact_analysis_scorer/cli.py --demo
python3 src/business_impact_analysis_scorer/cli.py examples/sample.json --output report.json
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Input format

See `examples/sample.json`. The CLI accepts a JSON file in that shape and prints a JSON report. Use `--output report.json` to save it for audit evidence or GRC tooling.

## Standards mapping

- **ISO 22301:2019** - Business continuity management systems
- **ISO/IEC 27001:2022 A.5.29 / A.5.30** - Disruption readiness and ICT continuity
- **NIST SP 800-34 Rev. 1** - Contingency planning guide

Full table: [docs/standards-mapping.md](docs/standards-mapping.md)

## Why this exists

Security, GRC and audit teams repeat this analysis in spreadsheets before every assessment. This tool makes it repeatable, testable and evidence-friendly: same input, same output, every time.

## Responsible use

Use only on systems and data you own or are authorized to assess. This tool performs no scanning and makes no network calls. Outputs support professional judgement; they do not replace a certified auditor, assessor or legal advice.

## License

MIT - see [LICENSE](LICENSE). Security reports: [SECURITY.md](SECURITY.md).
