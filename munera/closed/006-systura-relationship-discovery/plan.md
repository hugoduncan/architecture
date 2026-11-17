# Approach

1. Specify a small exact Markdown relationship grammar and headerless TSV edge
   schema, keeping the main protocol under 1,000 words with linked detail.
2. Add R3 (bidirectional discovery), R4 (integrity/lifecycle), D4 (typed source
   links), and D5 (derived index); link existing D1/D2/R2 assertions.
3. Implement a Python 3 standard-library CLI under scripts/ with build/check
   operations. Validate proposition indexes and source links before replacing
   output. Derive both active and archived edges; resolve status via proposition
   indexes, not duplicate status columns.
4. Test parsing, real filesystem/index validation, lifecycle transitions, and CLI
   freshness/failure behavior; run against this repository.

Python avoids new dependencies. A deliberately narrow relationship section is
not a general Markdown parser. Enforce documented syntax rather than silently
losing malformed assertions. Do not migrate unrelated decision/quality fields.
