"""Run with: python3 tests/test_toolkit.py"""
import copy
import csv
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARED, EXAMPLES, SKILLS = ROOT / "shared", ROOT / "examples", ROOT / "skills"
SKILL = SKILLS / "marketo-operator"
sys.path[:0] = [str(SHARED), str(ROOT)]
sys.dont_write_bytecode = True
from check_spec import check_spec  # noqa: E402

GOOD = json.loads((EXAMPLES / "handoff-after.json").read_text(encoding="utf-8"))


def run(script, *args, code=0):
    done = subprocess.run([sys.executable, "-B", str(SKILL / "scripts" / script), *map(str, args)], capture_output=True, text=True)
    assert done.returncode == code, f"exit {done.returncode}: {done.stdout}{done.stderr}"
    assert "Traceback" not in done.stderr, done.stderr
    return done.stdout + done.stderr


def one(purpose="marketing", expected=100, shown=100, records=None, **campaign):
    """A clean one-campaign spec with the given parts changed."""
    base = {"name": "C", "starts": "trigger", "trigger": "Fills Out Form", "filters": ["Country is Canada"], "runs": "every time",
            "flow": [{"action": "Add to List", "target": "Guide"}]}
    base.update(campaign)
    spec = {"purpose": purpose, "expected_people": expected, "shown_people": shown, "way_back": "Deactivate", "campaigns": [base]}
    if records is not None:
        spec["new_salesforce_records"] = records
    return spec


def problems(spec, level=None):
    return " | ".join(f[2] for f in check_spec(spec) if level in (None, f[0]))


class Spec(unittest.TestCase):
    def test_clean_specs_pass(self):
        self.assertEqual(check_spec(GOOD), [])
        self.assertEqual(check_spec(one()), [])

    def test_examples(self):
        self.assertIn("STOP. 10 to fix", run("check_spec.py", EXAMPLES / "handoff-before.json", code=1))
        self.assertIn("no known problem found", run("check_spec.py", EXAMPLES / "handoff-after.json"))

    def test_audience(self):
        self.assertEqual(problems(one(expected=100, shown=110)), "")
        self.assertIn("Marketo shows 111", problems(one(expected=100, shown=111), "STOP"))
        self.assertIn("not filled in yet", problems(one(shown=None), "LOOK"))
        batch = one(expected=None, starts="batch", trigger="")
        self.assertIn("expected number of people is missing", problems(batch, "STOP"))

    def test_how_it_starts(self):
        self.assertIn("trigger is not named", problems(one(trigger="")))
        self.assertIn("cannot have a trigger", problems(one(starts="batch")))
        self.assertIn("how often", problems(one(runs="")))
        self.assertIn("nobody is left out", problems(one(starts="batch", trigger="", filters=[]), "STOP"))
        self.assertIn("nobody is left out", problems(one(filters=[]), "LOOK"))

    def test_score_race(self):
        self.assertIn("old score may be read", problems(one(filters=["Interest Score is at least 60"])))
        self.assertEqual(problems(one(trigger="Score is Changed", filters=["Interest Score is at least 60"])), "")

    def test_operational_email(self):
        email = [{"action": "Send Email", "target": "Hi", "operational": True}]
        self.assertIn("unsubscribed", problems(one(flow=email)))
        self.assertEqual(problems(one("operational", flow=email)), "")

    def test_contacts_never_go_to_a_lead_queue(self):
        sync = [{"action": "Sync Person to SFDC", "target": "Inbound queue"}]
        full = ["Last Name is not empty", "Company is not empty"]
        self.assertIn("duplicate lead", problems(one(records=5, filters=full, flow=sync)))
        for guard in ("SFDC Type is not Contact", "SFDC Type is Lead"):
            self.assertEqual(problems(one(records=5, filters=full + [guard], flow=sync)), "")
        self.assertIn("without a last name", problems(one(records=5, filters=["SFDC Type is Lead"], flow=sync)))

    def test_new_salesforce_records_are_counted(self):
        for action in ("Create Task", "Add to SFDC Campaign", "Convert Person"):
            self.assertIn("does not say how many", problems(one(flow=[{"action": action}])))
        self.assertEqual(problems(one(records=0, flow=[{"action": "Create Task"}])), "")

    def test_pause_and_execute(self):
        pause = [{"action": "Change Engagement Program Cadence", "target": "Nurture", "value": "Paused"}]
        self.assertIn("adds them to it", problems(one(flow=pause)))
        self.assertEqual(problems(one(filters=["Member of Engagement Program is Nurture"], flow=pause)), "")
        spec = one(flow=[{"action": "Execute Campaign", "target": "Slow"}])
        slow = copy.deepcopy(spec["campaigns"][0])
        slow.update(name="Slow", flow=[{"action": "Wait", "value": "1 day"}])
        spec["campaigns"].append(slow)
        self.assertIn("not supported", problems(spec))

    def test_stage_changes(self):
        stage = [{"action": "Change Data Value", "target": "Lifecycle Stage", "value": "Customer"}]
        self.assertIn("outside the lifecycle program", problems(one(filters=["Lifecycle Stage is Engaged"], flow=stage)))
        self.assertIn("without checking the current one", problems(one("lifecycle", flow=stage)))
        self.assertIn("only once per person", problems(one("lifecycle", filters=["Lifecycle Stage is Engaged"], runs="once", flow=stage)))

    def test_loops_deletes_and_unknown_steps(self):
        self.assertIn("start itself again", problems(one(trigger="Score is Changed", flow=[{"action": "Change Score", "target": "Interest Score"}])))
        self.assertIn("deletes records", problems(one(flow=[{"action": "Delete Person"}]), "STOP"))
        self.assertIn("not an action", problems(one(flow=[{"action": "Teleport"}]), "LOOK"))

    def test_bad_files_get_a_plain_message(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "s.json"
            for text, message in (("{", "not valid JSON"), ("[]", "needs a list called campaigns"),
                                  (json.dumps({"campaigns": [{"starts": "trigger", "flow": []}]}), "needs a flow"),
                                  (json.dumps(one(starts="later")), "trigger or batch"),
                                  (json.dumps(one(shown="many")), "must be a number")):
                path.write_text(text, encoding="utf-8")
                self.assertIn(message, run("check_spec.py", path, code=1))
        self.assertIn("Cannot read", run("check_spec.py", "missing.json", code=1))


class Tables(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)

    def write(self, name, rows):
        path = Path(self.folder.name) / name
        with open(path, "w", newline="", encoding="utf-8") as handle:
            csv.writer(handle).writerows(rows)
        return path

    def fields(self, *rows, code=0):
        head = ["field", "object", "owner", "marketo_writes", "salesforce_writes", "reason", "first_touch", "blocked"]
        return run("check_fields.py", self.write("f.csv", [head, *rows]), code=code)

    def test_fields(self):
        text = run("check_fields.py", EXAMPLES / "fields.csv", code=1)
        self.assertIn("6 to fix before syncing, 1 to agree on", text)
        self.assertIn("No known problem", self.fields(["Region", "lead", "Ana", "yes", "no", "Routing", "", ""]))
        self.assertIn("looks the same", self.fields(["Region", "lead", "Ana", "yes", "no", "x", "", ""], ["region__c", "lead", "Ana", "yes", "no", "x", "", ""], code=1))
        # The same field on lead and contact is normal in Salesforce.
        self.assertIn("No known problem", self.fields(["Region", "lead", "Ana", "yes", "no", "x", "", ""], ["Region", "contact", "Ana", "yes", "no", "x", "", ""]))
        self.assertIn("write yes or no", self.fields(["Region", "lead", "Ana", "maybe", "no", "x", "", ""], code=2))
        self.assertIn("object must be", self.fields(["Region", "person", "Ana", "yes", "no", "x", "", ""], code=2))

    def test_threshold_matches_the_playbook(self):
        text = run("score_threshold.py", EXAMPLES / "scores.csv", "--months", 6, "--capacity", 120, "--step", 20)
        self.assertRegex(text, r"60 +110 +65% +13\.6%  <- lowest that fits")
        self.assertIn("Use 60.", text)

    def test_threshold_from_one_row_per_person(self):
        rows = [["score", "deal", "fit"]] + [[80, "yes", 40]] * 60 + [[80, "no", 40]] * 40 + [[10, "no", 40]] * 900 + [[90, "yes", 0]] * 5
        path = self.write("p.csv", rows)
        text = run("score_threshold.py", path, "--months", 1, "--capacity", 100, "--fit-gate", 30)
        self.assertIn("5 people below the fit gate", text)
        self.assertIn("Use 80.", text)
        self.assertIn("No threshold fits", run("score_threshold.py", path, "--months", 1, "--capacity", 3))

    def test_threshold_refuses_thin_or_bad_data(self):
        path = self.write("p.csv", [["score", "people", "deals"], [50, 100, 49]])
        self.assertIn("Cannot set a threshold", run("score_threshold.py", path, "--months", 1, "--capacity", 9))
        path = self.write("p.csv", [["score", "people", "deals"], [50, 10, 11]])
        self.assertIn("deals cannot be more", run("score_threshold.py", path, "--months", 1, "--capacity", 9, code=2))
        self.assertIn("above zero", run("score_threshold.py", path, "--months", 0, "--capacity", 9, code=2))

    def test_threshold_warns_when_points_are_upside_down(self):
        path = self.write("p.csv", [["score", "people", "deals"], [80, 500, 5], [40, 500, 100]])
        self.assertIn("buy more often", run("score_threshold.py", path, "--months", 1, "--capacity", 600))

    def test_lead_trace_matches_the_playbook(self):
        text = run("lead_trace.py", EXAMPLES / "leads.csv", "--spend", EXAMPLES / "spend.csv")
        self.assertRegex(text, r"Search \| Buyers guide +10,000 +50 +200 +18 +556 +10 +1,000")
        self.assertRegex(text, r"Search \| Free template +10,000 +200 +50\.00 +14 +714 +5 +2,000")
        self.assertIn("not the same campaign", text)

    def test_lead_trace_edges(self):
        head = ["lead_id", "created", "campaign", "source", "accepted", "deal_id", "deal_source"]
        path = self.write("l.csv", [head, ["1", "2027-01-05", "", "", "no", "", ""]])
        self.assertIn("(no campaign)", run("lead_trace.py", path))
        self.assertIn("needs --today", run("lead_trace.py", path, "--cycle-days", 30, code=2))
        path = self.write("l.csv", [head] + [["1", "2027-01-05", "A", "", "no", "", ""]] * 2)
        self.assertIn("Repeated: 1", run("lead_trace.py", path, code=2))
        self.assertIn("missing columns", run("lead_trace.py", self.write("l.csv", [["lead_id"], ["1"]]), code=2))

    def test_help(self):
        for script in ("check_spec.py", "check_fields.py", "score_threshold.py", "lead_trace.py", "growth_log.py"):
            self.assertTrue(run(script, "--help"))


class Text(unittest.TestCase):
    pages = [p for p in ROOT.rglob("*.md")]

    def test_copies_are_up_to_date(self):
        sync = __import__("sync-shared")
        for name, text in sync.packs().items():
            self.assertEqual((SKILL / "references" / name).read_text(encoding="utf-8"), text, name)
        for name in sync.SCRIPTS:
            self.assertEqual((SKILL / "scripts" / name).read_bytes(), (SHARED / name).read_bytes(), name)
        for path in [*(ROOT / "templates").glob("*.md"), SHARED / "form-tools.md", SHARED / "campaign-id.md", SHARED / "evidence-and-risk.md"]:
            self.assertEqual((SKILL / "references" / path.name).read_bytes(), path.read_bytes(), path.name)
        done = subprocess.run([sys.executable, "-B", str(ROOT / "build-zips.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)

    def test_local_links_and_anchors(self):
        def anchors(path):
            heads = re.findall(r"^#+ (.+)$", path.read_text(encoding="utf-8"), re.M)
            return {re.sub(r"[^\w\- ]", "", h.lower()).strip().replace(" ", "-") for h in heads}
        for page in self.pages:
            text = re.sub(r"```.*?```", "", page.read_text(encoding="utf-8"), flags=re.S)
            links = re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r"^\[\w+\]: (\S+)$", text, re.M) + re.findall(r'href="([^"]+)"', text)
            for link in links:
                if link.startswith("http"):
                    continue
                name, _, anchor = link.partition("#")
                target = page.parent / name if name else page
                self.assertTrue(target.exists(), f"{page.name}: {link}")
                if anchor:
                    self.assertIn(anchor, anchors(target), f"{page.name}: {link}")
            used = set(re.findall(r"\]\[(\w+)\]", text))
            self.assertEqual(used - set(re.findall(r"^\[(\w+)\]: ", text, re.M)), set(), page.name)

    def test_files_named_in_the_skill_exist(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for name in re.findall(r"`([\w-]+\.md)`", text):
            self.assertTrue(name == "about-business.md" or (SKILL / "references" / name).exists(), name)
        for name in re.findall(r"SKILL/(scripts/\w+\.py)", text) + re.findall(r"`(references/[\w-]+\.md)`", text):
            self.assertTrue((SKILL / name).exists(), name)

    def test_style(self):
        for page in self.pages:
            text = re.sub(r"```.*?```|`[^`]*`", "", page.read_text(encoding="utf-8"), flags=re.S)
            self.assertNotRegex(text, "[\u2013\u2014]", page.name)
            self.assertNotRegex(re.sub(r"^\|[-:|]+\|$|^---$|https?://\S+", "", text, flags=re.M), r"--", page.name)


if __name__ == "__main__":
    unittest.main()
