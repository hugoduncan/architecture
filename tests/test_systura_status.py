"""Freshness-status family (task 012 S3): real Git repositories, subprocess CLI; no mocks."""

import unittest

from tests.systura_fixtures import RepoFixture, chain


class Fixture(RepoFixture):
    def status(self, *args):
        result = self.repo.cli("status", *args)
        self.assertEqual(("relationship-freshness", "read"), (result["scope"], result["effect"]))
        self.assertEqual(self.repo.git("rev-parse", "HEAD"), result["head"])
        for forbidden in ("clean", "approved", "valid"):
            self.assertNotIn(forbidden, result)
        return result

    def statuses(self, *args):
        result = self.status(*args)
        return {(e["source"], e["kind"], e["target"]): e["status"]
                for e in result["dependencies"] + result["addresses"]}

    def error(self, *args):
        payload = self.repo.cli("status", *args, code=2)
        self.assertNotIn("dependencies", payload)
        self.assertEqual([], payload["pending"])
        return payload["error"]


class PropagationTests(Fixture):
    def test_direct_staleness_stops_and_material_revision_propagates(self):
        dep = "depends-on"
        self.repo.commit("one", chain())
        self.assertEqual({("B", dep, "A"): "fresh", ("C", dep, "B"): "fresh"}, self.statuses("--all"))
        self.repo.commit("advance A", chain(a=2))
        self.assertEqual({("B", dep, "A"): "stale", ("C", dep, "B"): "fresh"}, self.statuses("--all"))
        self.repo.write(chain(a=2, pin_b="A@2"))
        self.assertEqual({("B", dep, "A"): "pending", ("C", dep, "B"): "pending"}, self.statuses("--all"))
        head = self.status("--all", "--state", "head")["dependencies"]
        self.assertEqual([(1, "mismatch", "pending"), (1, "match", "pending")],
                         [(e["pin"], e["comparison"], e["status"]) for e in head])
        self.repo.commit("reconcile B non-materially")
        self.assertEqual({("B", dep, "A"): "fresh", ("C", dep, "B"): "fresh"}, self.statuses("--all"))
        self.repo.commit("materially revise B", chain(a=2, b=2, pin_b="A@2"))
        self.assertEqual({("B", dep, "A"): "fresh", ("C", dep, "B"): "stale"}, self.statuses("--all"))

    def test_entry_fields_and_selected_versus_committed_revisions(self):
        self.repo.commit("one", chain())
        self.repo.write(chain(a=2))
        entry = self.status("B")["dependencies"][0]
        self.assertEqual({"source": "B", "target": "A", "kind": "depends-on", "pin": 1, "reviewable": True,
                          "source_revision": 1, "target_revision": 2, "source_committed_revision": 1,
                          "target_committed_revision": 1, "source_lifecycle": "active",
                          "target_lifecycle": "active", "source_pending": False, "target_pending": True,
                          "status": "pending", "comparison": "match"},
                         {k: v for k, v in entry.items() if k != "reason"})
        self.assertEqual(["A"], self.status("B")["pending"])

    def test_higher_valid_pin_and_current_marker_rollback_are_stale(self):
        self.repo.commit("one", chain())
        self.repo.commit("advance", chain(a=2, pin_b="A@2"))
        self.repo.commit("rollback marker", chain(a=1, pin_b="A@2"))
        entry = self.status("B")["dependencies"][0]
        self.assertEqual(("stale", "mismatch", 1), (entry["status"], entry["comparison"],
                                                    entry["target_committed_revision"]))

    def test_unretained_future_pin_is_edge_identifying_error(self):
        self.repo.commit("one", chain(pin_b="A@3"))
        error = self.error("--all")
        self.assertEqual("revision-unavailable", error["code"])
        self.assertEqual({"source": "B", "kind": "depends-on", "target": "A", "line": 9,
                          "location": "systura/ex/requirements/B-record.md"},
                         {k: error["detail"][k] for k in ("source", "kind", "target", "line", "location")})

    def test_error_precedes_pending(self):
        self.repo.commit("one", chain())
        self.repo.write(chain(b=2, pin_b="A@5"))
        self.assertEqual("revision-unavailable", self.error("B")["code"])

    def test_prepared_pending_target_revision_is_pending_not_error(self):
        self.repo.commit("one", chain())
        self.repo.write(chain(a=2, pin_b="A@2"))
        entry = self.status("B")["dependencies"][0]
        self.assertEqual(("pending", "mismatch"), (entry["status"], entry["comparison"]))
        head = self.status("B", "--state", "head")["dependencies"][0]
        self.assertEqual((1, "pending", "match"), (head["pin"], head["status"], head["comparison"]))


class KindAndLifecycleTests(Fixture):
    def records(self, pin="R1@1", archived_source=False, archived_target=False, target=1, source=1):
        return {"R1": {"archived": archived_target, "revision": target},
                "R2": {"links": [("Depends on", pin, "R1")]},
                "D1": {"kind": "decisions", "archived": archived_source, "revision": source,
                       "links": [("Addresses", pin, "R1")]}}

    def lifecycle(self, *args):
        """(source, status, source_lifecycle, target_lifecycle) per entry."""
        result = self.status("--all", *args)
        return [(e["source"], e["status"], e["source_lifecycle"], e["target_lifecycle"])
                for e in result["dependencies"] + result["addresses"]]

    def test_both_kinds_reported_separately(self):
        self.repo.commit("one", self.records())
        result = self.status("--all")
        self.assertEqual([("R2", "R1")], [(e["source"], e["target"]) for e in result["dependencies"]])
        self.assertEqual([("D1", "R1")], [(e["source"], e["target"]) for e in result["addresses"]])
        self.assertEqual([], self.status("R1")["dependencies"])

    def test_missing_pins_unassessed_with_incomplete_diagnostics(self):
        self.repo.commit("one", self.records(pin="R1"))
        result = self.status("--all")
        entries = result["dependencies"] + result["addresses"]
        self.assertEqual({("unassessed", "missing")}, {(e["status"], e["comparison"]) for e in entries})
        self.assertEqual(["incomplete-pin"] * 2, [d["code"] for d in result["diagnostics"]])
        self.assertEqual(["D1"], [d["source"] for d in self.status("D1")["diagnostics"]])

    def test_retired_endpoints_are_lifecycle_not_status(self):
        self.repo.commit("one", self.records(archived_source=True, archived_target=True))
        result = self.status("--all")
        entries = result["dependencies"] + result["addresses"]
        self.assertEqual({"fresh"}, {e["status"] for e in entries})
        self.assertEqual({"retired"}, {e["target_lifecycle"] for e in entries})
        self.assertEqual("retired", result["addresses"][0]["source_lifecycle"])

    def test_committed_retire_allocation_makes_incoming_pins_stale(self):
        self.repo.commit("one", self.records())
        self.repo.commit("retire R1 and D1", self.records(archived_source=True, archived_target=True,
                                                         target=2, source=2))
        self.assertEqual([("R2", "stale", "active", "retired"), ("D1", "stale", "retired", "retired")],
                         self.lifecycle())
        entry = self.status("R2")["dependencies"][0]
        self.assertEqual((1, 2, "mismatch"), (entry["pin"], entry["target_committed_revision"],
                                              entry["comparison"]))

    def test_unpinned_edges_with_retired_endpoints_are_unassessed(self):
        self.repo.commit("one", self.records(pin="R1", archived_source=True, archived_target=True))
        self.assertEqual([("R2", "unassessed", "active", "retired"), ("D1", "unassessed", "retired", "retired")],
                         self.lifecycle())

    def test_pending_retire_is_pending_until_committed(self):
        self.repo.commit("one", self.records())
        self.repo.write(self.records(archived_source=True, archived_target=True, target=2, source=2))
        self.assertEqual([("R2", "pending", "active", "retired"), ("D1", "pending", "retired", "retired")],
                         self.lifecycle())
        self.assertEqual([("R2", "pending", "active", "active"), ("D1", "pending", "active", "active")],
                         self.lifecycle("--state", "head"))
        entry = self.status("D1")["addresses"][0]
        self.assertEqual((True, True, 1), (entry["source_pending"], entry["target_pending"],
                                           entry["target_committed_revision"]))

    def test_new_uncommitted_endpoints_are_pending(self):
        self.repo.commit("one", self.records())
        self.repo.write({**self.records(), "R3": {"links": [("Depends on", "R1", "R1")]},
                         "R4": {"links": [("Depends on", "R3@1", "R3")]}})
        result = self.status("--all")
        by_source = {e["source"]: e for e in result["dependencies"]}
        self.assertEqual(("pending", "missing", None), (by_source["R3"]["status"], by_source["R3"]["comparison"],
                                                        by_source["R3"]["source_committed_revision"]))
        self.assertEqual(("pending", "no-committed-target"), (by_source["R4"]["status"],
                                                              by_source["R4"]["comparison"]))
        self.assertEqual("unknown-id", self.error("R3", "--state", "head")["code"])

    def test_dependency_cycles_are_reported_directly(self):
        self.repo.commit("one", {"R1": {"links": [("Depends on", "R2", "R2")]},
                                 "R2": {"links": [("Depends on", "R1", "R1")]}})
        self.repo.commit("pin", {"R1": {"links": [("Depends on", "R2@1", "R2")]},
                                 "R2": {"links": [("Depends on", "R1@1", "R1")]}})
        self.assertEqual({"fresh"}, set(self.statuses("--all").values()))


class BoundaryTests(Fixture):
    def test_adverse_prose_is_not_interpreted_and_no_mutation(self):
        self.repo.commit("one", chain(note="This conflicts with B; rejected; not approved."))
        before = (self.repo.git("status", "--porcelain=v1", "--untracked-files=all"),
                  (self.repo.root / ".git" / "index").read_bytes())
        self.assertEqual("fresh", self.status("C")["dependencies"][0]["status"])
        self.assertEqual(before, (self.repo.git("status", "--porcelain=v1", "--untracked-files=all"),
                                  (self.repo.root / ".git" / "index").read_bytes()))

    def test_historical_event_files_do_not_affect_freshness(self):
        self.repo.commit("one", chain())
        self.repo.commit("advance A", chain(a=2))
        self.repo.write(chain(a=2, b=2))

        def without_head(*args):
            return {k: v for k, v in self.status(*args).items() if k != "head"}

        states = (("--all", "--state", "head"), ("--all", "--state", "working"))
        expected = [without_head(*args) for args in states]
        event = self.repo.root / "systura" / "assessments" / "old.json"
        event.parent.mkdir(parents=True)
        content = b'{"assessment": "fresh", "source": "B", "target": [unterminated\n'
        event.write_bytes(content)
        self.repo.git("add", "systura/assessments/old.json")
        self.repo.git("commit", "-q", "-m", "malformed historical event")
        self.assertEqual(expected, [without_head(*args) for args in states])
        self.assertEqual(content, event.read_bytes())
        self.assertEqual("", self.repo.git("status", "--porcelain=v1", "--untracked-files=all",
                                           "systura/assessments"))

    def test_usage_and_unknown_errors_exit_2(self):
        self.repo.commit("one", chain())
        self.assertEqual("usage", self.error()["code"])
        self.assertEqual("usage", self.error("B", "--all")["code"])
        self.assertEqual("usage", self.error("--all", "--state", "index")["code"])
        self.assertEqual("unknown-id", self.error("Z9")["code"])


if __name__ == "__main__":
    unittest.main()
