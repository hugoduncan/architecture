"""Reusable real-repository scenarios for read-only viewer acceptance."""


def exploration_model():
    """Overlapping facets, isolation, parallel kinds, and a dependency cycle."""
    return {
        "R1": {"title": "Parent need"},
        "R2": {"title": "Child need", "entity": "other",
               "links": [("Refines", "R1", "R1")]},
        "R8": {"title": "Retired need", "archived": True, "entity": "other"},
        "R9": {"title": "Isolated beacon"},
        "Q1": {"title": "Latency", "kind": "qualities", "entity": "other"},
        "D0": {"kind": "decisions", "links": [("Depends on", "D1@1", "D1")]},
        "D1": {"kind": "decisions", "links": [
            ("Depends on", "D0@1", "D0"), ("Related to", "D0", "D0"),
            ("Addresses", "R1@1", "R1")]},
    }


def stage_exploration_changes(repo, records):
    """Leave R1 index-only, D1 dual-pending, and NEW without a committed basis."""
    records["R1"]["body"] = "Staged parent text."
    records["D1"]["body"] = "Staged decision text."
    repo.write(records)
    repo.git("add", "--all")
    del records["R1"]["body"]
    records["D1"]["body"] = "Working decision text."
    records["NEW"] = {"title": "New uncommitted need", "entity": "other"}
    repo.write(records)
