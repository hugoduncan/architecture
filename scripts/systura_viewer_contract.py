"""Viewer-owned validation of public CLI read results.

No CLI implementation imports. Validate before converting integers to decimal
strings for browser transport; bool and null retain their JSON types.
"""

import json
import re


class IncompatibleOutput(ValueError):
    """The bundled CLI did not return the supported read contract."""


def require(condition, field):
    if not condition:
        raise IncompatibleOutput(f"Invalid or missing CLI field: {field}")


def fields(value, names, label):
    require(isinstance(value, dict), label)
    require(set(names.split()) <= value.keys(), label)


def text(value, label, nullable=False):
    require((nullable and value is None) or isinstance(value, str), label)


def revision(value, label, nullable=False):
    require((nullable and value is None) or
            (type(value) is int and 0 < value < 10**100), label)


def strings(value, label):
    require(isinstance(value, list) and all(isinstance(v, str) for v in value), label)


def node(value):
    fields(value, "id model type title revision lifecycle location committed_revision "
           "committed_reference pending pending_states", "node")
    require("entity" not in value, "node.entity")
    for key in ("id", "model", "title", "location"):
        text(value[key], key)
    require(value["type"] in ("requirements", "decisions", "qualities"), "type")
    require(value["lifecycle"] in ("active", "retired"), "lifecycle")
    revision(value["revision"], "revision")
    revision(value["committed_revision"], "committed_revision", True)
    expected = (None if value["committed_revision"] is None else
                f'{value["id"]}@{value["committed_revision"]}')
    require(value["committed_reference"] == expected, "committed_reference")
    require(type(value["pending"]) is bool, "pending")
    strings(value["pending_states"], "pending_states")
    require(set(value["pending_states"]) <= {"index", "working"}, "pending_states")


def edge(value):
    fields(value, "source target kind pin reviewable", "edge")
    for key in ("source", "target"):
        text(value[key], key)
    require(value["kind"] in ("addresses", "depends-on", "affects", "refines",
                              "related-to", "replaces"), "kind")
    require(type(value["reviewable"]) is bool and
            value["reviewable"] == (value["kind"] in ("addresses", "depends-on")),
            "reviewable")
    revision(value["pin"], "pin", True)
    require(value["reviewable"] or value["pin"] is None, "pin")


def array(value, validator, label):
    require(isinstance(value, list), label)
    for item in value:
        validator(item)


def diagnostic(value):
    fields(value, "code severity message id source kind target location line commit", "diagnostic")
    for key in ("code", "message"):
        text(value[key], key)
    for key in ("id", "source", "kind", "target", "location", "commit"):
        text(value[key], key, True)
    require(value["severity"] in ("incomplete", "error"), "severity")
    require(value["line"] is None or
            (type(value["line"]) is int and value["line"] > 0), "line")


def freshness_entry(value):
    edge(value)
    fields(value, "source_revision target_revision source_committed_revision "
           "target_committed_revision source_lifecycle target_lifecycle "
           "source_pending target_pending status comparison reason", "freshness entry")
    for endpoint in ("source", "target"):
        revision(value[f"{endpoint}_revision"], f"{endpoint}_revision")
        revision(value[f"{endpoint}_committed_revision"],
                 f"{endpoint}_committed_revision", True)
        require(value[f"{endpoint}_lifecycle"] in ("active", "retired"), "lifecycle")
        require(type(value[f"{endpoint}_pending"]) is bool, "pending")
    require(value["status"] in ("fresh", "stale", "unassessed", "pending"), "status")
    require(value["comparison"] in ("missing", "match", "mismatch", "no-committed-target"),
            "comparison")
    text(value["reason"], "reason")


def occurrence(value, ident, number, content):
    fields(value, "id revision commits metadata outgoing exact_available", "occurrence")
    require(value["id"] == ident, "occurrence identity")
    revision(value["revision"], "occurrence revision")
    require(number is None or value["revision"] == number, "selected revision")
    strings(value["commits"], "commits")
    require(bool(value["commits"]) and all(
        re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", commit)
        for commit in value["commits"]), "commits")
    metadata = value["metadata"]
    fields(metadata, "model type title lifecycle location", "metadata")
    require("entity" not in metadata, "metadata.entity")
    for key in ("model", "title", "location"):
        text(metadata[key], key)
    require(metadata["type"] in ("requirements", "decisions", "qualities"), "type")
    require(metadata["lifecycle"] in ("active", "retired"), "lifecycle")
    require(type(value["exact_available"]) is bool, "exact_available")
    array(value["outgoing"], edge, "outgoing")
    require(all(e["source"] == ident for e in value["outgoing"]), "outgoing")
    if content:
        text(value.get("content"), "content")


def validate(payload, operation, repository, ident=None, returncode=0,
             state="working", number=None):
    """Return the unchanged envelope, or raise; CLI errors remain envelopes."""
    require(operation in ("graph", "node", "history", "resolve", "validate", "status"), "operation")
    fields(payload, "format repository head state scope effect pending diagnostics", "envelope")
    require(payload["format"] == "systura/2", "format")
    failed = "error" in payload
    require(returncode == (2 if failed else 0), "exit status")
    require(payload["repository"] == str(repository) or
            (failed and payload["repository"] is None), "repository")
    require((failed and payload["head"] is None) or
            (isinstance(payload["head"], str) and
             re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", payload["head"]) is not None), "head")
    expected_state = "retained" if operation in ("history", "resolve") else state
    if failed:
        fields(payload["error"], "code message detail", "error")
        require(isinstance(payload["error"]["detail"], dict), "error.detail")
        expected_state = payload["error"]["detail"].get("input_state", expected_state)
    require(payload["state"] == expected_state or
            (failed and payload["state"] is None), "state")
    require(payload["scope"] == (None if failed else
            "complete" if operation == "graph" else
            "relationship-freshness" if operation == "status" else operation), "scope")
    require(payload["effect"] == "read", "effect")
    strings(payload["pending"], "pending")
    array(payload["diagnostics"], diagnostic, "diagnostics")
    if failed:
        fields(payload["error"], "code message detail", "error")
        text(payload["error"]["code"], "error.code")
        text(payload["error"]["message"], "error.message")
        require(isinstance(payload["error"]["detail"], dict), "error.detail")
        require(not {"nodes", "edges", "node", "content", "incoming", "outgoing",
                     "occurrences", "pre_numbering_commits", "revision", "dependencies",
                     "addresses", "node_count", "edge_count", "reviewable_count",
                     "incomplete_count"} & payload.keys(),
                "error payload")
    elif operation == "validate":
        counts = "node_count edge_count reviewable_count incomplete_count"
        fields(payload, counts, "validate result")
        for key in counts.split():
            require(type(payload[key]) is int and payload[key] >= 0, key)
    elif operation == "status":
        fields(payload, "id dependencies addresses", "status result")
        require(payload["id"] == ident, "selected identity")
        for group, kind in (("dependencies", "depends-on"), ("addresses", "addresses")):
            array(payload[group], freshness_entry, group)
            require(all(e["kind"] == kind and (ident is None or e["source"] == ident)
                        for e in payload[group]), group)
    elif operation == "graph":
        fields(payload, "nodes edges reviewable_kinds", "graph")
        array(payload["nodes"], node, "nodes")
        array(payload["edges"], edge, "edges")
        # Each edge comes from the record of one catalog node, so its source is a node.
        ids = {n["id"] for n in payload["nodes"]}
        require(all(e["source"] in ids for e in payload["edges"]), "edge source")
        require(payload["reviewable_kinds"] == ["addresses", "depends-on"], "reviewable_kinds")
    elif operation in ("history", "resolve"):
        fields(payload, "id occurrences", "retained result")
        require(payload["id"] == ident, "selected identity")
        if operation == "resolve":
            fields(payload, "revision selector_commit", "resolve")
            revision(payload["revision"], "revision")
            require(payload["revision"] == number, "selected revision")
            require(payload["selector_commit"] is None, "selector_commit")
        else:
            fields(payload, "pre_numbering_commits", "history")
            strings(payload["pre_numbering_commits"], "pre_numbering_commits")
        array(payload["occurrences"],
              lambda item: occurrence(item, ident, number, operation == "resolve"),
              "occurrences")
    else:
        fields(payload, "node incoming outgoing content", "node result")
        node(payload["node"])
        require(payload["node"]["id"] == ident, "selected identity")
        text(payload["content"], "content")
        for direction, endpoint in (("incoming", "target"), ("outgoing", "source")):
            array(payload[direction], edge, direction)
            require(all(e[endpoint] == ident for e in payload[direction]), direction)
    return payload


def browser_value(value):
    """Convert every JSON integer, including diagnostic details, without rounding."""
    if type(value) is int:
        return str(value)
    if isinstance(value, list):
        return [browser_value(item) for item in value]
    if isinstance(value, dict):
        return {key: browser_value(item) for key, item in value.items()}
    return value


def decode(output, **context):
    """Decode strict JSON then validate the supported public read envelope."""
    def reject_constant(value):
        raise IncompatibleOutput(f"Invalid JSON constant: {value}")

    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"duplicate key {key}")
            result[key] = value
        return result

    try:
        payload = json.loads(output, parse_constant=reject_constant,
                             object_pairs_hook=unique_object)
    except (ValueError, RecursionError) as exc:
        raise IncompatibleOutput(f"Invalid CLI JSON: {exc}") from exc
    return validate(payload, **context)
