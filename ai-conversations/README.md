# AI Conversations Inventory

This folder holds a working inventory of Richard Collins's AI conversations for The Internet Foundation planning and archival work. Everything here is a plan and a hope, not a commitment.

## File

- `ai-conversations-inventory.csv`: self-describing delimited inventory using an open `#`-prefixed header (provenance, field IDs, names, types, units, and definitions) followed by RFC 4180 CSV rows. JSON is intentionally not used here.

## Scope and current status

- Planned systems: OpenAI GPT, Google Gemini, Google AI Mode, GrokBot, X Grok, and other AI systems.
- Populated as of Dec 17, 2026: 5 verified GrokBot conversation logs from Dec 14 to Dec 16, 2026.
- Pending export: X Grok, OpenAI GPT, Google Gemini, and Google AI Mode conversations will be added once exported from each service.

## Known limitations

- Because the file begins with `#`-prefixed header lines, GitHub's built-in CSV table viewer and some spreadsheet programs will not render it automatically without stripping comment lines first.
- Row 3 (`2026-12-15-internet-surveys.md`) is a subset of row 2 (`2026-12-15` site log). Do not sum `size_bytes` across both rows without filtering out overlapping slices.

## Project home, from December 31, 2026

- `index.html`: project home page, https://richardcollins.org/ai-conversations/, for Richard Collins's project set on December 31, 2026 at 3:32 AM CT: copy full conversations from OpenAI GPT, Google Gemini, Grok, and Grok Bot into a lossless archive format, and work toward a global open format for all AI conversations.
- `survey-inventory-2026-12-31.tsv`: 36 official exports, open formats, tools, and web archiving services surveyed, with license, last activity date, what each captures, and checked date.
- `official-exports-2026-12-31.tsv`, `formats-comparison-2026-12-31.tsv`, `field-mapping-draft-2026-12-31.tsv`: the comparison tables in Grok Bot Article #17, https://richardcollins.org/articles/preserving-complete-ai-conversations/
- No conversations are published in this folder for this project.
- `captured-conversations-inventory-2027-01-01.tsv`: inventory of conversations Richard has captured, metadata only, started January 1, 2027. 2 ChatGPT conversations: "Benefits of Closed Systems" and "USB WiFi Adapter Details".

## License

- Text and inventory data: CC BY 4.0.
