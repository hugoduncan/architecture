# Standalone mechanistic specification

The protocol representation (`systura.md` and `systura-protocol/`) must be usable
outside its originating repository. Specify the terms, records, formats,
operations, preconditions, state transitions, validation rules, outcomes, and
limits needed to apply it. Do not rely on originating-repository development
records, tasks, working memory, conversations, scripts, or Git history to supply
missing rules or meanings.

Supporting documents may reside within the protocol representation. State
prerequisites explicitly. Prescribed storage paths are relative to the adopting
repository; Git operations use that repository's history. Tools and examples must
not substitute for a specification of required behavior.

Describe mechanisms without explaining their selection rationale, evaluating
alternatives, arguing trade-offs, or recounting development history. This restriction
applies to protocol exposition, not to proposition content: continue to specify
required rationale fields and their meaning.

Validate this constraint by reading the representation in isolation, checking its
references and behavioral completeness, and reviewing all exposition for excluded
content. Keep implementation-status reports and development history outside the protocol
representation. Recording this constraint does not itself establish conformance.
