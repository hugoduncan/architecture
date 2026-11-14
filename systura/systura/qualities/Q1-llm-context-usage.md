# Q1 LLM Context Usage

Revision: 1

## Subject

Retrieval of recorded Systura development information by an LLM reader.

## Characteristic

Cumulative tokens in tool responses presented to the reader while discovering
and reading propositions for a question. This is not peak context occupancy,
billing usage, or the size of the complete repository.

## Assessment method

For a comparison, freeze the repository revision, questions, expected answer
facts, and retrieval procedure before running either alternative. Start each
question without conversation history. Record the model and tokenizer names and
versions; use the same tokenizer and conditions for both alternatives.

Count all tool-response text from the first discovery query through the last
read used to answer, including repeated output, paths, metadata, and errors.
Exclude prompts and generated answers. Report tokens and answer adequacy per
question; compare token efficiency only when both answers contain the expected
facts without unsupported claims. An incomplete answer is not a token saving.
Report tool-call counts separately, not as tokens.

A minimal retrieval question is: "What choice does D5 make, which requirements
does it address, and which decision does it depend on?" Expected facts are the
chosen alternative and explicit Addresses/Depends on endpoints in the frozen D5
record. Compare index-led selective reads with reading all proposition definitions.
This checks retrieval of recorded facts, not discovery of all constraints relevant
to an arbitrary proposed change.

## Preferred direction

Fewer tokens for equally adequate answers under the same conditions.

## Assessment evidence

Unknown: no comparison has been run. Concrete model/tokenizer versions and a
repository revision must be selected and recorded when an assessment is performed.
No numeric target or achieved improvement is claimed.
