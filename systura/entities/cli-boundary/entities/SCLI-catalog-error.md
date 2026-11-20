# SCLI-catalog-error Structured catalog failure

## Definition

A failure abstraction carrying a code, message, and detail mapping. Its diagnostic
operation produces the common catalog diagnostic with error severity and selected
location/identity fields. The CLI uses both the detail mapping and this diagnostic
when constructing a failure response.

## Boundary

Groups CatalogError data and diagnostic behavior. Excludes the full catalog validator,
all possible error codes, and exception instances. Its role does not imply that every
error detected by the CLI is a CatalogError.

## Identity rationale

This shared failure representation crosses the collaborator-to-reporting boundary.

## Kind labels

- value-contract
- collaborator

## Source locators

- scripts/systura_catalog.py — CatalogError, diagnostic
