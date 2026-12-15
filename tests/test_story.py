"""Story planning, reading views and rendered order are independent of artwork."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_story as story


class StoryTests(unittest.TestCase):
    def setUp(self):
        self.rows = [
            dict(id="p", role="purpose", beat="test", title="要測哪個位置？",
                 screen="清單或詳情", say="今天只選原型"),
            dict(id="e", role="evidence", beat="location", title="4 個人先看清單",
                 screen="6 個人中有 4 個人先看清單", say="請先看第一欄", source="觀察紀錄 1–6"),
            dict(id="r", role="recommendation", beat="test", title="建議先測清單",
                 screen="測試清單版", say="先不排上線時間", basedOn=["e"]),
        ]
        self.brief = dict(
            outcome="選一個原型", audiences=[dict(who="產品團隊", need="選位置", mode="live")],
            beats=dict(location="說明觀察", test="決定測試位置"),
            success=[dict(check="能選定一版", at="r")],
        )
        self.plan = dict(brief=self.brief, slides=self.rows)

    def test_outline_needs_no_art_or_html(self):
        story.validate(self.plan)

    def test_mixed_delivery_still_needs_live_cues(self):
        self.brief["audiences"].insert(0, dict(who="主管", need="預讀", mode="read"))
        self.rows[1]["say"] = None
        with self.assertRaisesRegex(ValueError, "e needs a speaker cue"):
            story.validate(self.plan)
        self.brief["audiences"].pop()
        story.validate(self.plan)

    def test_main_slide_cannot_disappear_into_backup_or_navigation(self):
        self.rows[2].pop("basedOn")
        self.rows[2]["role"] = "ask"
        for role in ["appendix", "purpose", "structure"]:
            with self.subTest(role=role), self.assertRaisesRegex(ValueError, "main story: location"):
                self.rows[1]["role"] = role
                story.validate(self.plan)

    def test_orphan_slide(self):
        self.rows[1]["beat"] = "extra"
        with self.assertRaisesRegex(ValueError, "e has no matching content goal"):
            story.validate(self.plan)

    def test_success_needs_a_real_main_page(self):
        for key in ("p", "gone"):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "success check 1"):
                self.brief["success"][0]["at"] = key
                story.validate(self.plan)

    def test_advice_cannot_rely_on_future_or_unrelated_pages(self):
        for refs in ([], ["p"], ["r"], ["lost"], ["e", "p"]):
            with self.subTest(refs=refs), self.assertRaisesRegex(ValueError, "r needs"):
                self.rows[2]["basedOn"] = refs
                story.validate(self.plan)
        self.rows[2]["basedOn"] = ["e"]
        self.rows.reverse()
        with self.assertRaisesRegex(ValueError, "earlier evidence"):
            story.validate(self.plan)

    def test_finding_can_link_to_previous_evidence(self):
        self.rows.insert(2, dict(self.rows[2], id="f", role="finding"))
        self.rows[-1]["basedOn"] = ["f"]
        story.validate(self.plan)
        self.rows[1]["source"] = " "
        with self.assertRaisesRegex(ValueError, "e needs a source"):
            story.validate(self.plan)

    def test_standalone_recommendation_requires_same_page_source(self):
        self.brief["beats"].pop("location")
        del self.rows[:2]
        self.rows[0].pop("basedOn")
        with self.assertRaisesRegex(ValueError, "r needs"):
            story.validate(self.plan)
        self.rows[0]["source"] = "觀察紀錄"
        story.validate(self.plan)

    def test_repeated_ids_and_malformed_inputs(self):
        self.rows[1]["id"] = "p"
        with self.assertRaisesRegex(ValueError, "duplicate"):
            story.validate(self.plan)
        for bad in (None, [], {}, dict(brief=self.brief, slides=[None]),
                    dict(brief=self.brief, slides=[dict(self.rows[0], role=[])])):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                story.validate(bad)

    def test_reading_views_keep_the_speaker_out_of_the_room(self):
        self.brief["assumptions"] = ["待補時程"]
        self.rows[1]["say"] = "講者資料 | 限內部"
        for view in ("titles", "map", "reader"):
            with self.subTest(view=view), redirect_stdout(StringIO()) as output:
                story.review(self.plan, view)
                result = output.getvalue()
                self.assertLess(result.index("要測哪個位置"), result.index("建議先測清單"))
                self.assertEqual("清單或詳情" in result, view != "titles")
                for private in ("待補時程", "決定測試位置", r"講者資料 \| 限內部"):
                    self.assertEqual(private in result, view == "map")

    def test_html_order_and_title_changes_in_one_deck(self):
        with tempfile.TemporaryDirectory() as tmp:
            deck = Path(tmp) / "deck.html"
            deck.write_text(''.join(f'<main class="slide" id="{r["id"]}"><h1>{r["title"]}</h1></main>'
                                    for r in self.rows), encoding="utf-8")
            story.check_html(self.rows, deck)
            with self.assertRaisesRegex(ValueError, "order"):
                story.check_html(self.rows[::-1], deck)
            self.rows[1]["title"] = "改過的標題"
            with self.assertRaisesRegex(ValueError, "e title changed"):
                story.check_html(self.rows, deck)

    def test_markup_line_breaks_marked_titles_and_hidden_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            deck = Path(tmp) / "01.html"
            deck.write_text('<main class="slide" id="p"><h1>收據</h1>'
                            '<p data-story-title>要測<br><em>哪個位置？</em><i hidden>舊版</i></p></main>',
                            encoding="utf-8")
            story.check_html(self.rows[:1], Path(tmp))
            self.rows[0]["title"] = "收據"
            with self.assertRaisesRegex(ValueError, "p title changed"):
                story.check_html(self.rows[:1], deck)

    def test_hidden_parent_is_not_a_delivered_slide(self):
        with tempfile.TemporaryDirectory() as tmp:
            deck = Path(tmp) / "01.html"
            deck.write_text('<div hidden><main class="slide" id="p">要測哪個位置？</main></div>',
                            encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "no visible slides"):
                story.check_html(self.rows[:1], deck)

    def test_legacy_illustration_only_file_cannot_claim_story_coverage(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/validate_story.py"),
             str(ROOT / "specs/editorial-explainer-plan.example.json")],
            capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("brief", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
