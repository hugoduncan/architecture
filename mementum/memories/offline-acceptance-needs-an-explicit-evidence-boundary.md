🔁 Separate offline application operation from browser-wide network silence.

Task 014 repeatedly passed isolated viewer exploration and repository preservation, but investigation continued into browser background requests and resolver probes. The final user-defined boundary required operation without external networking, packaged assets, local CLI reads, and unchanged repository state. Browser-wide silence was excluded, not proved.

For future local-browser work, state the required claim before selecting evidence. Page request capture does not cover browser background traffic. A denied connection attempt does not prove data transmission. Zero external URL jobs does not prove zero external network attempts.

Hostile model content is a separate safety boundary: retain page-request evidence across initial rendering, errors, reload, and recovery, including failed requests. Reload discards the prior document's performance timeline.

Reuse evidence that meets the agreed criterion. Start another investigation only for a concrete acceptance gap; do not expand scope merely because more behavior can be inspected.

Evidence: task 014 `implementation.md`, “User-directed prototype acceptance boundary”, “Bounded offline acceptance complete”, and “Test re-review follow-up”; commits `f06e0f2` and `0657da7`.
