# Retry with Backoff

Retries transient failures while increasing delays and usually adding jitter.

## Primary principles

- Resilience
- Load moderation
- Eventual recovery

Retries require idempotence or explicit duplicate handling.
