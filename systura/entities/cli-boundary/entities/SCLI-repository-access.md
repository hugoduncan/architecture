# SCLI-repository-access Repository identity access

## Definition

Validates that a requested root is exactly a Git worktree top level and obtains the
full HEAD commit ID. worktree_root resolves the path and checks the Git top level;
repository repeats root validation and verifies HEAD as a commit. Failures use
CatalogError with usage or invalid-catalog classification as appropriate.

## Boundary

Groups worktree_root and repository by their shared repository-identity responsibility.
Excludes catalog parsing, snapshot capture, ref traversal, and Git subprocess internals.
These operations do not supply the shared operation lock.

## Identity rationale

The invocation boundary relies on this cohesive service before and during locked work.

## Kind labels

- collaborator

## Source locators

- scripts/systura_catalog.py — worktree_root, repository
