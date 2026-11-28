"""Whole-inventory reconciliation and independent failure inputs for public facts."""

import copy
import json
import struct
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from fau_tools.att import merge, parse
from fau_tools.catalog import (
    apply_reviewed_update,
    build_complete,
    merge_reviewed_additions,
    read_inputs,
    reviewed_additions,
    reviewed_categories,
    reviewed_partial_rewards,
    reviewed_updates,
    validate_complete,
)
from fau_tools.html import quest_detail, quest_index
from fau_tools.importer import native_ids

ROOT = Path(__file__).resolve().parents[1]


def page(body="", quest=9, extra="", label="Forever"):
    return (
        '<html><body><a href="https://www.wowhead.com/forever/quest='
        + str(quest)
        + '">Quest</a>'
        + extra
        + '<section><div class="label">'
        + label
        + '</div><div class="wow-tt"><div class="font-semibold">Exact quest</div><div>Level 20</div>'
        + body
        + "</div></section></body></html>"
    )


def item(group="You will receive:", domain="forever", quantity=""):
    return (
        "<div><div>"
        + group
        + '</div><div><a href="/items/123" data-wowhead="item=123&amp;domain='
        + domain
        + '"><span>Item</span><span>'
        + quantity
        + "</span></a></div></div>"
    )


class CompleteCatalogTests(unittest.TestCase):
    def test_website_review_changes_only_receipted_quests_and_preserves_original_sources(
        self,
    ):
        provenance, inputs = read_inputs(ROOT)
        original = copy.deepcopy(inputs)
        source, report = build_complete(ROOT)
        without_review = {
            key: value for key, value in inputs.items() if key != "reviewed"
        }
        with mock.patch(
            "fau_tools.catalog.read_inputs", return_value=(provenance, without_review)
        ):
            baseline, _ = build_complete(ROOT)
        before = {row["id"]: row for row in baseline["quests"]}
        after = {row["id"]: row for row in source["quests"]}
        self.assertEqual(
            after.keys() - before.keys(),
            {
                79677,
                79946,
                82084,
                89013,
                91608,
                92914,
                93161,
                93404,
                93443,
                93521,
                93644,
                94613,
                94614,
                94615,
                94617,
                94618,
                94678,
                94679,
                94829,
                94841,
                94842,
                94843,
                94857,
                94877,
                94879,
                94881,
                94885,
                94886,
                94887,
                94888,
                94889,
                94890,
                94907,
                94923,
                94924,
                94925,
                94926,
                94927,
                94928,
                94931,
                94961,
                94963,
                94981,
                94982,
                94983,
                94984,
                94992,
                94999,
                95059,
                95064,
                95118,
                95119,
                95120,
                95121,
                95122,
                95123,
                95144,
                95156,
                95184,
                95219,
                95254,
                95260,
                95261,
                95267,
                95288,
                95293,
                95295,
                95296,
                95312,
                95315,
                95321,
                95325,
                95326,
                95329,
                95330,
                95426,
                95561,
                95603,
                95615,
                95642,
                95643,
                95789,
                95791,
                95792,
                95799,
                95912,
                95913,
                95934,
                95943,
                95951,
                95961,
                95975,
                95982,
                95983,
                95984,
                95986,
                95988,
                95991,
                96009,
                96010,
                96015,
                96063,
                96081,
                96084,
                96085,
                96125,
                96438,
                96609,
                96770,
                96771,
                96773,
                97018,
                97130,
                97270,
                97332,
                97405,
                97617,
                98233,
                99233,
                99234,
            },
        )
        self.assertEqual(before.keys() - after.keys(), set())
        self.assertEqual(
            {quest for quest in before if before[quest] != after[quest]},
            {
                4561,
                4661,
                7704,
                92841,
                92844,
                92846,
                93176,
                95816,
                95819,
                11,
                224,
                474,
                565,
                5151,
                91751,
                91740,
                91723,
                91724,
                91746,
                91732,
                88756,
                968,
                303,
                421,
                600,
                628,
                673,
                971,
                79361,
                79363,
                86757,
                87491,
                92597,
                95189,
                95195,
                95204,
                95216,
                95250,
                96137,
                96138,
                96139,
                96222,
                96241,
                96243,
                96259,
                96260,
                96261,
                96783,
                96784,
                96822,
                97223,
                97253,
                97282,
                97288,
                97289,
                97290,
                97291,
                97292,
                98027,
                98069,
                98070,
                98155,
                98156,
                98251,
                98252,
                98417,
                99048,
                99049,
                99051,
                99052,
                99053,
                99080,
                99082,
                99156,
                414,
                648,
                697,
                836,
                1156,
                1425,
                2987,
                79358,
                82208,
                92847,
                92873,
                92893,
                92894,
                93034,
                93035,
                93037,
                93041,
                93044,
                93045,
                93058,
                93062,
                93066,
                96785,
                96786,
                630,
                646,
                762,
                1139,
                1172,
                3062,
                5668,
                5669,
                5670,
                5671,
                7701,
                8554,
                93072,
                93122,
                93125,
                93128,
                93129,
                93188,
                93196,
                206,
                608,
                611,
                1166,
                8551,
                98025,
                98093,
                614,
                2994,
                3463,
                3518,
                4491,
                5214,
                2039,
                7201,
                7741,
                7790,
                7840,
                7847,
                7850,
                7861,
                7862,
                8152,
                8283,
                17,
                1199,
                1446,
                2202,
                2240,
                2768,
                2846,
                3341,
                3528,
                3636,
                4126,
                4134,
                4201,
                5282,
                7489,
                8224,
                8249,
                8413,
                8418,
                8425,
                79442,
                618,
                2058,
                4242,
                5047,
                5383,
                5685,
                5686,
                5687,
                6163,
                7441,
                7488,
                7507,
                8232,
                8236,
                8253,
                8257,
                8282,
                8422,
                9053,
                4132,
                6003,
                8258,
                95161,
                8121,
                402,
                2756,
                3384,
                3425,
                5532,
                5698,
                5699,
                5700,
                5701,
                5702,
                5703,
                6842,
                7141,
                7142,
                8114,
                8271,
                8272,
                9030,
                9031,
                79365,
            },
        )
        self.assertEqual(before[8121]["minimum"], 60)
        self.assertEqual(after[8121]["minimum"], 50)
        unchanged_metadata = copy.deepcopy(after[8121])
        unchanged_metadata["minimum"] = before[8121]["minimum"]
        self.assertEqual(unchanged_metadata, before[8121])
        self.assertEqual(
            after[93176]["items"],
            [
                {
                    "itemID": 280456,
                    "name": "Weevil K. Neevil",
                    "quantity": 1,
                    "group": "guaranteed",
                    "slot": 1,
                }
            ],
        )
        for quest, name in (
            (4561, "Un'Goro Tested Sample"),
            (4661, "Corrupt Tested Sample"),
            (7704, "Evonice's Landin' Pilla"),
        ):
            self.assertEqual(after[quest]["items"][0]["name"], name)
        for quest in (92841, 92844, 92846):
            self.assertEqual(after[quest]["minimum"], 35)
        for quest in (95816, 95819):
            self.assertEqual(after[quest]["items"], [])
            self.assertEqual(after[quest]["itemState"], "unknown")
            self.assertEqual(after[quest]["fieldStates"]["items"], "unknown")
            self.assertEqual(
                after[quest]["confirmation"], before[quest]["confirmation"]
            )
            self.assertEqual(
                after[quest]["rewardValues"], before[quest]["rewardValues"]
            )
        self.assertEqual(inputs, original)
        self.assertEqual(report["reviewedUpdates"], inputs["reviewed"])
        ancient = after[93161]
        self.assertEqual(
            (ancient["title"], ancient["level"], ancient["minimum"]),
            ("The Ancient Hilt", 60, 1),
        )
        self.assertEqual(
            ancient["items"],
            [
                {
                    "itemID": 282315,
                    "name": "Ancient Hilt",
                    "quantity": 1,
                    "group": "guaranteed",
                    "slot": 1,
                }
            ],
        )
        self.assertTrue(ancient["eligibilityUnknown"])
        for key in ("faction", "locations", "classTokens", "rewardValues"):
            self.assertNotIn(key, ancient)
        self.assertEqual(report["counts"]["reviewedWebsiteIdentities"], 120)
        self.assertEqual(len(after), 5792)
        noise = after[97405]
        self.assertEqual(
            (noise["title"], noise["level"], noise["minimum"], noise["confirmation"]),
            ("Noise Complaints", 44, 38, "unconfirmed"),
        )
        self.assertEqual(
            noise["itemGroupStates"], {"guaranteed": "unknown", "choice": "published"}
        )
        self.assertEqual(
            [
                (item["itemID"], item["quantity"], item["group"])
                for item in noise["items"]
            ],
            [(277979, 1, "choice"), (277980, 1, "choice"), (277981, 1, "choice")],
        )
        self.assertEqual(
            noise["recordedCategory"],
            {"sourceZoneID": 33, "name": "Stranglethorn Vale"},
        )
        self.assertTrue(noise["eligibilityUnknown"])
        for field in (
            "faction",
            "classTokens",
            "races",
            "prerequisites",
            "chain",
            "locations",
            "relatedLocations",
            "maximum",
            "moneyCost",
            "rewardValues",
        ):
            self.assertNotIn(field, noise)
        without_noise = copy.deepcopy(inputs["reviewed"])
        for collection in ("additions", "nativeRewardUpdates", "categoryUpdates"):
            without_noise[collection] = [
                entry
                for entry in without_noise[collection]
                if entry.get("id", entry.get("record", {}).get("id")) != 97405
            ]
        with mock.patch(
            "fau_tools.catalog.read_inputs",
            return_value=(provenance, {**inputs, "reviewed": without_noise}),
        ):
            prior, _ = build_complete(ROOT)
        previous_rows = {q["id"]: q for q in prior["quests"] if q["id"] != 97405}
        self.assertEqual(len(previous_rows), 5791)
        self.assertEqual(
            {qid: row for qid, row in after.items() if qid != 97405}, previous_rows
        )

    def test_recovered_cached_metadata_preserves_unconfirmed_identity_and_unknown_rewards(
        self,
    ):
        source, _ = build_complete(ROOT)
        row = next(q for q in source["quests"] if q["id"] == 1156)
        self.assertEqual(row["title"], "<NYI> <TXT> speak to alchemist pestlezugg")
        self.assertEqual((row["level"], row["minimum"]), (58, 25))
        self.assertEqual(row["confirmation"], "unconfirmed")
        self.assertEqual((row["items"], row["itemState"]), ([], "unknown"))
        for key in ("title", "level", "minimum"):
            self.assertEqual(row["fieldStates"][key], "recorded")
        for key in ("faction", "locations", "rewardValues", "recordedCategory"):
            self.assertNotIn(key, row)
        _, inputs = read_inputs(ROOT)
        update = reviewed_updates(inputs["reviewed"])[1156]
        current = {"id": 1156, **update["expected"]}
        apply_reviewed_update(current, update)
        apply_reviewed_update(current, update)
        for fields in ({"title": "Different"}, {"minimum": 1}):
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                apply_reviewed_update({**current, **fields}, update)
        for mutation in ("no-native", "null-after", "bad-label"):
            doc = copy.deepcopy(inputs["reviewed"])
            record = next(q for q in doc["records"] if q["id"] == 1156)
            if mutation == "no-native":
                record.pop("nativeObservation")
            elif mutation == "null-after":
                record["changes"]["level"] = None
            else:
                record["title"] = "Different label"
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                reviewed_updates(doc)

    def test_recorded_categories_do_not_rewrite_primary_status_or_coordinates(self):
        provenance, inputs = read_inputs(ROOT)
        source, _ = build_complete(ROOT)
        records = {q["id"]: q for q in source["quests"]}
        self.assertEqual(
            records[414]["recordedCategory"], {"sourceZoneID": 38, "name": "Loch Modan"}
        )
        self.assertEqual(
            records[93161]["recordedCategory"],
            {"sourceZoneID": 16593, "name": "Zephras Isle"},
        )
        self.assertEqual(
            records[95161]["recordedCategory"], {"sourceZoneID": 10, "name": "Duskwood"}
        )
        self.assertEqual(records[95161]["locations"][0]["mapID"], 1453)
        doc = copy.deepcopy(inputs["reviewed"])
        doc.pop("categoryUpdates")
        with mock.patch(
            "fau_tools.catalog.read_inputs",
            return_value=(provenance, {**inputs, "reviewed": doc}),
        ):
            baseline, _ = build_complete(ROOT)
        originals = {q["id"]: q for q in baseline["quests"]}
        for qid in (414, 93161, 95161):
            observed = dict(records[qid])
            observed.pop("recordedCategory")
            self.assertEqual(observed, originals[qid])
        primary = json.loads((ROOT / "data/primary-statuses.json").read_bytes())
        self.assertEqual(
            next(q for q in primary["quests"] if q["id"] == 414)["zoneId"], 1
        )
        self.assertNotIn(93161, {q["id"] for q in primary["quests"]})
        self.assertEqual(
            next(q for q in primary["quests"] if q["id"] == 95161)["zoneId"], 16591
        )

    def test_recorded_categories_reject_conflicts_unmapped_areas_and_unbound_receipts(
        self,
    ):
        _, inputs = read_inputs(ROOT)
        for mutation in (
            "prior",
            "target",
            "name",
            "duplicate",
            "no-native",
            "no-changelog",
            "missing-prior",
        ):
            doc = copy.deepcopy(inputs["reviewed"])
            update = doc["categoryUpdates"][0]
            if mutation == "prior":
                update["expected"] = {"sourceZoneID": 36, "name": "Alterac Mountains"}
            elif mutation == "target":
                update["changes"]["sourceZoneID"] = 999999
            elif mutation == "name":
                update["changes"]["name"] = "Wrong name"
            elif mutation == "duplicate":
                doc["categoryUpdates"].append(copy.deepcopy(update))
            elif mutation == "no-native":
                update.pop("nativeObservation")
            elif mutation == "no-changelog":
                update["evidence"] = ["nativeCatalogNovember7"]
            else:
                update.pop("expected")
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                reviewed_categories(doc, ROOT)

    def test_recorded_categories_accept_already_adopted_primary_and_reject_third_category(
        self,
    ):
        _, inputs = read_inputs(ROOT)
        primary = json.loads((ROOT / "data/primary-statuses.json").read_bytes())
        quest = next(q for q in primary["quests"] if q["id"] == 414)
        quest["zoneId"], quest["zone"] = 38, "Loch Modan"
        with mock.patch("fau_tools.catalog.json.loads", return_value=primary):
            self.assertIn(414, reviewed_categories(inputs["reviewed"], ROOT))
        quest["zoneId"], quest["zone"] = 36, "Alterac Mountains"
        with mock.patch("fau_tools.catalog.json.loads", return_value=primary):
            with self.assertRaisesRegex(ValueError, "primary conflict"):
                reviewed_categories(inputs["reviewed"], ROOT)

    def test_reviewed_title_changes_are_exact_idempotent_and_reject_primary_conflicts(
        self,
    ):
        provenance, inputs = read_inputs(ROOT)
        update = reviewed_updates(inputs["reviewed"])[92597]
        row = {"id": 92597, "title": "Reading the Ley Lines"}
        apply_reviewed_update(row, update)
        self.assertEqual(row["title"], "Reading the Leylines")
        apply_reviewed_update(row, update)
        for changed in ({"title": "A different quest"}, {"id": 92598}):
            with (
                self.subTest(changed=changed),
                self.assertRaisesRegex(ValueError, "identity"),
            ):
                apply_reviewed_update({**row, **changed}, update)
        for title in (
            "Reading the Ley Lines",
            "Reading the Leylines",
            "Unreviewed spelling",
        ):
            changed = copy.deepcopy(inputs)
            for record in changed["primary"]["records"]:
                if record["id"] == 92597:
                    record["title"] = title
                    break
            else:
                original = next(
                    r for r in changed["public"]["records"] if r["id"] == 92597
                )
                changed["primary"]["records"].append({**original, "title": title})
            with mock.patch(
                "fau_tools.catalog.read_inputs", return_value=(provenance, changed)
            ):
                if title == "Unreviewed spelling":
                    with self.assertRaisesRegex(ValueError, "primary conflict"):
                        build_complete(ROOT)
                else:
                    source, _ = build_complete(ROOT)
                    self.assertEqual(
                        next(q for q in source["quests"] if q["id"] == 92597)["title"],
                        "Reading the Leylines",
                    )

    def test_reviewed_title_and_native_observation_validation(self):
        _, inputs = read_inputs(ROOT)
        for mutation in (
            "unbound-title",
            "blank-title",
            "control-title",
            "native-hash",
            "native-source",
            "native-build",
        ):
            document = copy.deepcopy(inputs["reviewed"])
            row = next(r for r in document["records"] if r["id"] == 92597)
            if mutation == "unbound-title":
                row["expected"]["title"] = "Another identity"
            elif mutation == "blank-title":
                row["changes"]["title"] = ""
            elif mutation == "control-title":
                row["changes"]["title"] = "bad\nname"
            elif mutation == "native-hash":
                row["nativeObservation"]["payloadSha256"] = True
            elif mutation == "native-source":
                row["nativeObservation"]["source"] = "changelogNovember6Afternoon"
            else:
                row["nativeObservation"]["build"] = True
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                reviewed_updates(document)

    def test_additional_website_identity_rejects_unsupported_or_conflicting_evidence(
        self,
    ):
        _, inputs = read_inputs(ROOT)
        document = inputs["reviewed"]
        for mutation in (
            "duplicate",
            "overlap",
            "evidence",
            "field",
            "boolean",
            "item",
            "name",
        ):
            changed = copy.deepcopy(document)
            addition = changed["additions"][0]
            row = addition["record"]
            if mutation == "duplicate":
                changed["additions"].append(copy.deepcopy(addition))
            elif mutation == "overlap":
                row["id"] = 11
            elif mutation == "evidence":
                addition["evidence"] = ["missing"]
            elif mutation == "field":
                row["faction"] = "Alliance"
            elif mutation == "boolean":
                row["level"] = True
            elif mutation == "item":
                row["items"][0]["quantity"] = 0
            else:
                row["items"][0]["name"] = ""
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                reviewed_additions(changed)
        additions = reviewed_additions(document)
        public = {}
        merge_reviewed_additions(public, additions)
        merge_reviewed_additions(public, additions)
        public[93161]["minimum"] = 20
        with self.assertRaisesRegex(ValueError, "source conflict"):
            merge_reviewed_additions(public, additions)

    def test_new_primary_level_cannot_be_hidden_by_reviewed_website_correction(self):
        provenance, inputs = read_inputs(ROOT)
        inputs["primary"]["records"].append(
            {"id": 91751, "title": "Rough Wolf Pelts", "items": [], "level": 12}
        )
        with mock.patch(
            "fau_tools.catalog.read_inputs", return_value=(provenance, inputs)
        ):
            with self.assertRaisesRegex(ValueError, "primary conflict"):
                build_complete(ROOT)

    def test_additional_website_identity_rejects_primary_conflicts(self):
        for field, value in (
            ("title", "Another Quest"),
            ("level", 10),
            ("minimum", 5),
            ("items", []),
        ):
            provenance, inputs = read_inputs(ROOT)
            record = {
                "id": 93161,
                "title": "The Ancient Hilt",
                "level": 60,
                "minimum": 1,
                "items": [
                    {"itemID": 282315, "quantity": 1, "group": "guaranteed", "slot": 1}
                ],
            }
            record[field] = value
            inputs["primary"]["records"].append(record)
            with (
                self.subTest(field=field),
                mock.patch(
                    "fau_tools.catalog.read_inputs", return_value=(provenance, inputs)
                ),
            ):
                with self.assertRaisesRegex(ValueError, "conflict"):
                    build_complete(ROOT)

    def test_reviewed_updates_reject_missing_receipts_duplicate_ids_and_unsupported_fields(
        self,
    ):
        _, inputs = read_inputs(ROOT)
        document = inputs["reviewed"]
        for mutation in (
            "receipt",
            "duplicate",
            "field",
            "evidence",
            "quantity",
            "removal",
        ):
            with self.subTest(mutation=mutation):
                changed = copy.deepcopy(document)
                row = next(row for row in changed["records"] if row["id"] == 93176)
                if mutation == "receipt":
                    changed["sources"]["rewards"]["sha256"] = "broken"
                elif mutation == "duplicate":
                    changed["records"].append(copy.deepcopy(row))
                elif mutation == "field":
                    row["expected"]["confirmation"] = "unconfirmed"
                    row["changes"]["confirmation"] = "published"
                elif mutation == "evidence":
                    row["evidence"] = ["missing"]
                elif mutation == "quantity":
                    row["changes"]["items"][0]["quantity"] = True
                else:
                    row["expected"], row["changes"] = row["changes"], row["expected"]
                with self.assertRaises(ValueError):
                    reviewed_updates(changed)

    def test_partial_reward_groups_require_receipts_and_never_remove_identity_or_quantity(
        self,
    ):
        _, inputs = read_inputs(ROOT)
        document = inputs["reviewed"]
        for mutation in (
            "native",
            "changelog",
            "unknown",
            "prior",
            "removal",
            "quantity",
            "group",
            "unmarked",
        ):
            with self.subTest(mutation=mutation):
                changed = copy.deepcopy(document)
                row = next(
                    row for row in changed["partialRewardUpdates"] if row["id"] == 630
                )
                if mutation == "native":
                    row.pop("nativeObservation")
                elif mutation == "changelog":
                    row["evidence"].remove("changelogNovember8")
                elif mutation == "unknown":
                    row["changes"]["itemGroupStates"]["guaranteed"] = "published-empty"
                elif mutation == "prior":
                    row["expected"]["itemGroupStates"] = {"guaranteed": "published"}
                elif mutation == "removal":
                    row["changes"]["items"].pop(0)
                elif mutation == "quantity":
                    row["changes"]["items"][0]["quantity"] = 2
                elif mutation == "group":
                    row["changes"]["items"][0]["group"] = "guaranteed"
                else:
                    for fields in (row["expected"], row["changes"]):
                        fields.pop("itemGroupStates")
                with self.assertRaises(ValueError):
                    reviewed_partial_rewards(changed)

    def test_partial_groups_are_idempotent_and_preserve_other_facts_and_unknowns(self):
        _, inputs = read_inputs(ROOT)
        updates = reviewed_partial_rewards(inputs["reviewed"])
        source, _ = build_complete(ROOT)
        rows = {row["id"]: row for row in source["quests"]}
        for quest in (
            206,
            608,
            611,
            630,
            762,
            1139,
            1166,
            8551,
            8554,
            97282,
            98025,
            98093,
        ):
            update = updates[quest]
            row = {
                "id": quest,
                "title": update["title"],
                **copy.deepcopy(update["expected"]),
                "moneyCost": 123,
                "confirmation": "historical",
            }
            apply_reviewed_update(row, update)
            apply_reviewed_update(row, update)
            adopted = {
                "id": quest,
                "title": update["title"],
                **copy.deepcopy(update["changes"]),
            }
            adopted.pop("itemGroupStates")
            apply_reviewed_update(adopted, update)
            self.assertEqual(
                adopted["itemGroupStates"], update["changes"]["itemGroupStates"]
            )
            self.assertEqual(row["moneyCost"], 123)
            self.assertEqual(row["confirmation"], "historical")
            self.assertEqual(
                rows[quest]["itemGroupStates"],
                {"guaranteed": "unknown", "choice": "published"},
            )
            self.assertTrue(
                all(item["group"] == "choice" for item in rows[quest]["items"])
            )
            row["itemGroupStates"]["guaranteed"] = "published-empty"
            with self.assertRaisesRegex(ValueError, "source conflict"):
                apply_reviewed_update(row, update)
        for quest in (5668, 5669, 5670, 5671):
            self.assertEqual(rows[quest]["confirmation"], "unconfirmed")
            self.assertEqual(rows[quest]["itemState"], "unknown")
            self.assertEqual(rows[quest]["items"], [])
            self.assertEqual(rows[quest]["fieldStates"]["title"], "recorded")

    def test_guaranteed_only_additions_preserve_unknown_choices_and_separate_variants(
        self,
    ):
        _, inputs = read_inputs(ROOT)
        updates = reviewed_partial_rewards(inputs["reviewed"])
        source, _ = build_complete(ROOT)
        rows = {row["id"]: row for row in source["quests"]}
        for quest in (89013, 91608):
            row = rows[quest]
            self.assertEqual(
                (row["title"], row["level"], row["minimum"]), ("Gettin' Buzzed", 48, 45)
            )
            self.assertEqual(
                [(r["itemID"], r["quantity"], r["group"]) for r in row["items"]],
                [
                    (290333, 1, "guaranteed"),
                    (250999, 1, "guaranteed"),
                    (250955, 5, "guaranteed"),
                ],
            )
            self.assertEqual(
                row["itemGroupStates"], {"guaranteed": "published", "choice": "unknown"}
            )
            self.assertEqual(
                row["recordedCategory"], {"sourceZoneID": 16, "name": "Azshara"}
            )
            self.assertTrue(row["eligibilityUnknown"])
            for field in (
                "locations",
                "faction",
                "classTokens",
                "races",
                "moneyCost",
                "rewardValues",
            ):
                self.assertNotIn(field, row)
            update = updates[quest]
            adopted = {
                "id": quest,
                "title": row["title"],
                **copy.deepcopy(update["changes"]),
            }
            adopted.pop("itemGroupStates")
            apply_reviewed_update(adopted, update)
            self.assertEqual(adopted["itemGroupStates"], row["itemGroupStates"])
            for mutation in ("empty", "mixed", "quantity", "unbound"):
                changed = copy.deepcopy(inputs["reviewed"])
                entry = next(
                    r for r in changed["partialRewardUpdates"] if r["id"] == quest
                )
                if mutation == "empty":
                    entry["changes"]["itemGroupStates"]["choice"] = "published-empty"
                elif mutation == "mixed":
                    entry["changes"]["items"][0]["group"] = "choice"
                elif mutation == "quantity":
                    entry["changes"]["items"][-1]["quantity"] = 1
                else:
                    entry.pop("nativeObservation")
                with (
                    self.subTest(quest=quest, mutation=mutation),
                    self.assertRaises(ValueError),
                ):
                    reviewed_partial_rewards(changed)
        self.assertEqual(rows[614]["questKind"], "hidden-trigger")
        self.assertEqual(
            rows[614]["itemGroupStates"],
            {"guaranteed": "unknown", "choice": "published"},
        )

    def test_cached_identity_requires_native_receipt_and_cannot_claim_rewards_or_availability(
        self,
    ):
        _, inputs = read_inputs(ROOT)
        document = inputs["reviewed"]
        for mutation in (
            "no-observation",
            "unbound",
            "source",
            "hash",
            "published",
            "historical",
            "rewards",
            "empty",
            "restriction",
            "minimum",
        ):
            changed = copy.deepcopy(document)
            addition = next(
                r for r in changed["additions"] if r["record"]["id"] == 95951
            )
            row = addition["record"]
            if mutation == "no-observation":
                addition.pop("nativeObservation")
            elif mutation == "unbound":
                addition["evidence"] = ["changelogNovember9"]
            elif mutation == "source":
                addition["nativeObservation"]["source"] = "rewardsNovember9"
                addition["evidence"].append("rewardsNovember9")
            elif mutation == "hash":
                addition["nativeObservation"]["payloadSha256"] = True
            elif mutation in ("published", "historical"):
                row["confirmation"] = mutation
            elif mutation == "rewards":
                row["items"] = [
                    {
                        "itemID": 19065,
                        "name": "Emerald Circle",
                        "quantity": 1,
                        "group": "guaranteed",
                        "slot": 1,
                    }
                ]
            elif mutation == "empty":
                row["itemState"] = "published-empty"
            elif mutation == "restriction":
                row["faction"] = "Horde"
            else:
                row["minimum"] = True
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                reviewed_additions(changed)

    def test_cached_identity_and_recovered_metadata_preserve_unknowns_and_source_conflicts(
        self,
    ):
        _, inputs = read_inputs(ROOT)
        additions = reviewed_additions(inputs["reviewed"])
        public = {}
        merge_reviewed_additions(public, additions)
        merge_reviewed_additions(public, additions)
        self.assertEqual(public[95951]["confirmation"], "unconfirmed")
        public[95951]["confirmation"] = "published"
        with self.assertRaisesRegex(ValueError, "source conflict"):
            merge_reviewed_additions(public, additions)
        source, _ = build_complete(ROOT)
        rows = {r["id"]: r for r in source["quests"]}
        self.assertEqual(
            (rows[6003]["title"], rows[6003]["level"], rows[6003]["minimum"]),
            ("<nyi> <txt> Green With Envy", 39, 30),
        )
        self.assertEqual(
            (rows[6003]["confirmation"], rows[6003]["items"], rows[6003]["itemState"]),
            ("unconfirmed", [], "unknown"),
        )
        self.assertTrue(rows[6003]["eligibilityUnknown"])
        row = rows[95951]
        self.assertEqual(
            (row["title"], row["level"], row["minimum"]), ("Fetch 'n' Fletch", 38, 36)
        )
        self.assertEqual(
            (row["confirmation"], row["items"], row["itemState"]),
            ("unconfirmed", [], "unknown"),
        )
        for field in ("title", "level", "minimum"):
            self.assertEqual(row["fieldStates"][field], "recorded")
        for field in (
            "faction",
            "classTokens",
            "races",
            "locations",
            "recordedCategory",
            "rewardValues",
            "moneyCost",
        ):
            self.assertNotIn(field, row)
        for quest in (8152,):
            self.assertEqual(
                (
                    rows[quest]["confirmation"],
                    rows[quest]["items"],
                    rows[quest]["itemState"],
                ),
                ("unconfirmed", [], "unknown"),
            )
        self.assertEqual(rows[7741]["confirmation"], "unconfirmed")
        self.assertEqual(
            rows[7741]["items"],
            [
                {
                    "itemID": 19065,
                    "name": "Emerald Circle",
                    "quantity": 1,
                    "group": "guaranteed",
                    "slot": 1,
                }
            ],
        )
        self.assertEqual(
            rows[7741]["itemGroupStates"],
            {"guaranteed": "published", "choice": "unknown"},
        )
        self.assertEqual(
            (rows[7790]["confirmation"], rows[7790]["itemState"]),
            ("published", "published-empty"),
        )
        self.assertEqual(rows[7341]["items"][0]["quantity"], 200)
        self.assertEqual(rows[3911]["items"][0]["group"], "guaranteed")
        self.assertEqual([r["itemID"] for r in rows[7201]["items"]], [12038, 270119])
        self.assertEqual(
            rows[2039]["recordedCategory"], {"sourceZoneID": 38, "name": "Loch Modan"}
        )
        self.assertEqual(rows[2039]["locations"][0]["mapID"], 1455)

    def test_starter_only_additions_reject_metadata_reward_and_authority_inference(
        self,
    ):
        _, inputs = read_inputs(ROOT)
        document = inputs["reviewed"]
        for mutation in (
            "title",
            "level",
            "reward",
            "empty",
            "confirmation",
            "map",
            "npc",
            "multiple",
            "boolean",
            "name",
            "evidence",
            "source",
            "ordinary",
            "named",
            "partial",
            "category",
            "duplicate",
        ):
            changed = copy.deepcopy(document)
            addition = changed["starterAdditions"][0]
            row = addition["record"]
            starter = row["locations"][0]
            if mutation == "title":
                row["title"] = starter["name"]
            elif mutation == "level":
                row.update({"level": 60, "minimum": 55})
            elif mutation == "reward":
                row.update(
                    {
                        "itemState": "published",
                        "items": [
                            {
                                "itemID": starter["itemID"],
                                "name": starter["name"],
                                "quantity": 1,
                                "group": "guaranteed",
                                "slot": 1,
                            }
                        ],
                    }
                )
            elif mutation == "empty":
                row["itemState"] = "published-empty"
            elif mutation == "confirmation":
                row["confirmation"] = "published"
            elif mutation == "map":
                starter.update({"mapID": 1455, "x": 0.5, "y": 0.5})
            elif mutation == "npc":
                starter["npcID"] = starter.pop("itemID")
            elif mutation == "multiple":
                row["locations"].append(copy.deepcopy(starter))
            elif mutation == "boolean":
                starter["itemID"] = True
            elif mutation == "name":
                starter["name"] = "bad\nname"
            elif mutation == "evidence":
                addition["evidence"] = ["missing"]
            elif mutation == "source":
                addition["evidence"] = ["nativeCatalogNovember9Afternoon"]
            elif mutation == "ordinary":
                row["id"] = changed["records"][0]["id"]
            elif mutation == "named":
                row["id"] = changed["additions"][0]["record"]["id"]
            elif mutation == "partial":
                row["id"] = changed["partialRewardUpdates"][0]["id"]
            elif mutation == "category":
                row["id"] = changed["categoryUpdates"][0]["id"]
            else:
                changed["starterAdditions"].append(copy.deepcopy(addition))
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                reviewed_additions(changed)

    def test_starter_only_additions_preserve_unknowns_and_participate_in_identity_inventory(
        self,
    ):
        _, inputs = read_inputs(ROOT)
        additions = reviewed_additions(inputs["reviewed"])
        expected = {
            93521: (270301, "Ve'han's Research Notes"),
            97270: (277556, "Razza's Heart"),
            99233: (277557, "Skarr's Broken Gauntlet"),
            99234: (277558, "Mushgog's Crown of Thorns"),
        }
        self.assertTrue(expected.keys() <= additions.keys())
        public = {}
        merge_reviewed_additions(public, additions)
        merge_reviewed_additions(public, additions)
        source, _ = build_complete(ROOT)
        rows = {r["id"]: r for r in source["quests"]}
        observed_metadata = {
            93521: {"title": "Challenger of the Gods", "level": 60, "minimum": 57},
            97270: {"title": "Brawl at the Maul", "level": 60, "minimum": 55},
            99233: {"title": "Brawl at the Maul", "level": 60, "minimum": 55},
            99234: {"title": "Brawl at the Maul", "level": 60, "minimum": 55},
        }
        for quest, (item, name) in expected.items():
            row = rows[quest]
            self.assertEqual(row["locations"], [{"itemID": item, "name": name}])
            self.assertEqual(
                (row["confirmation"], row["itemState"], row["items"]),
                ("unconfirmed", "unknown", []),
            )
            self.assertTrue(row["eligibilityUnknown"])
            self.assertEqual(row["fieldStates"]["givers"], "recorded")
            self.assertTrue(
                all(
                    value
                    == (
                        "recorded"
                        if key in observed_metadata.get(quest, {})
                        else "unknown"
                    )
                    for key, value in row["fieldStates"].items()
                    if key != "givers"
                )
            )
            for field, value in observed_metadata.get(quest, {}).items():
                self.assertEqual(row[field], value)
            for field in (
                "title",
                "level",
                "minimum",
                "maximum",
                "faction",
                "classTokens",
                "races",
                "recordedCategory",
                "rewardValues",
                "moneyCost",
            ):
                if field not in observed_metadata.get(quest, {}):
                    self.assertNotIn(field, row)
        public[97270]["locations"] = [{"itemID": 277558, "name": "Other item"}]
        with self.assertRaisesRegex(ValueError, "source conflict"):
            merge_reviewed_additions(public, additions)

    def test_bound_native_metadata_refines_only_unknown_starter_identity_fields(self):
        document = json.loads(
            (ROOT / "data/catalog-reviewed-updates.json").read_bytes()
        )
        updates = reviewed_updates(document)
        additions = reviewed_additions(document)
        for quest, title, minimum in (
            (93521, "Challenger of the Gods", 57),
            (97270, "Brawl at the Maul", 55),
            (99233, "Brawl at the Maul", 55),
            (99234, "Brawl at the Maul", 55),
        ):
            row = copy.deepcopy(additions[quest])
            starter = copy.deepcopy(row["locations"])
            update = updates[quest]
            self.assertEqual(
                update["expected"], {"title": None, "level": None, "minimum": None}
            )
            self.assertNotIn("observedAt", update["nativeRecord"])
            apply_reviewed_update(row, update)
            apply_reviewed_update(row, update)
            self.assertEqual(
                (row["title"], row["level"], row["minimum"]), (title, 60, minimum)
            )
            self.assertEqual(row["locations"], starter)
            self.assertEqual(
                (row["confirmation"], row["itemState"], row["items"]),
                ("unconfirmed", "unknown", []),
            )
            self.assertFalse(
                {
                    "faction",
                    "classTokens",
                    "recordedCategory",
                    "moneyCost",
                    "availability",
                }
                & row.keys()
            )
            drifted = copy.deepcopy(row)
            drifted["minimum"] = minimum - 1
            with self.assertRaises(ValueError):
                apply_reviewed_update(drifted, update)

    def test_starter_metadata_overlap_rejects_unbound_or_additional_authority(self):
        original = json.loads(
            (ROOT / "data/catalog-reviewed-updates.json").read_bytes()
        )
        mutations = (
            "unbound",
            "observation",
            "record-name",
            "record-payload",
            "forged-time",
            "reward",
            "starter",
            "confirmation",
            "classification",
            "extra",
            "known-prior",
            "native-reward-overlap",
        )
        for mutation in mutations:
            changed = copy.deepcopy(original)
            update = next(row for row in changed["records"] if row["id"] == 93521)
            if mutation == "unbound":
                update.pop("nativeRecord")
                update.pop("nativeSnapshot")
            elif mutation == "observation":
                update.pop("nativeObservation")
            elif mutation == "record-name":
                update["nativeRecord"]["name"] = "Different quest"
            elif mutation == "record-payload":
                update["nativeRecord"]["payloadSha256"] = "a" * 64
            elif mutation == "forged-time":
                update["nativeSnapshot"]["observedAt"] = "2026-11-12T00:00:00+00:00"
            elif mutation == "reward":
                for fields in (update["expected"], update["changes"]):
                    fields.update(items=[], itemState="published-empty")
            elif mutation == "starter":
                for fields in (update["expected"], update["changes"]):
                    fields["locations"] = [{"itemID": 1, "name": "Other starter"}]
            elif mutation == "confirmation":
                update["expected"]["confirmation"] = "unconfirmed"
                update["changes"]["confirmation"] = "published"
            elif mutation == "classification":
                update["expected"]["verifiedNew"] = None
                update["changes"]["verifiedNew"] = True
            elif mutation == "extra":
                update["availability"] = "available"
            elif mutation == "known-prior":
                update["expected"]["title"] = update["title"] = "Previously known title"
            else:
                competing = copy.deepcopy(changed["nativeRewardUpdates"][0])
                competing["id"] = 93521
                changed["nativeRewardUpdates"].append(competing)
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                reviewed_additions(changed)

    def test_starter_only_additions_reject_competing_primary_and_typed_starter_facts(
        self,
    ):
        for evidence in ("primary", "compiled"):
            provenance, inputs = read_inputs(ROOT)
            if evidence == "primary":
                inputs["primary"]["records"].append(
                    {
                        "id": 97270,
                        "title": "Primary quest title",
                        "items": [],
                        "level": 60,
                        "minimum": 55,
                    }
                )
            else:
                inputs["compiled"]["metadata"].append(
                    {
                        "id": 97270,
                        "locations": [{"npcID": 42, "name": "Another starter"}],
                    }
                )
            with (
                self.subTest(evidence=evidence),
                mock.patch(
                    "fau_tools.catalog.read_inputs", return_value=(provenance, inputs)
                ),
            ):
                with self.assertRaisesRegex(
                    ValueError, "primary conflict|starting item source conflict"
                ):
                    build_complete(ROOT)

    def test_unreviewed_or_conflicting_public_group_authority_is_rejected(self):
        for quest in (6, 630):
            provenance, inputs = read_inputs(ROOT)
            published = next(
                row for row in inputs["public"]["records"] if row["id"] == quest
            )
            published["itemGroupStates"] = {
                "guaranteed": "published-empty",
                "choice": "published",
            }
            with (
                self.subTest(quest=quest),
                mock.patch(
                    "fau_tools.catalog.read_inputs", return_value=(provenance, inputs)
                ),
            ):
                with self.assertRaisesRegex(ValueError, "Unreviewed|source conflict"):
                    build_complete(ROOT)

    def test_reviewed_update_conflicts_abort_and_already_adopted_values_are_idempotent(
        self,
    ):
        _, inputs = read_inputs(ROOT)
        updates = reviewed_updates(inputs["reviewed"])
        update = updates[93176]
        row = {
            "id": 93176,
            "title": update["title"],
            **copy.deepcopy(update["expected"]),
        }
        apply_reviewed_update(row, update)
        apply_reviewed_update(row, update)
        self.assertEqual(row["items"], update["changes"]["items"])
        row["items"][0]["quantity"] = 2
        with self.assertRaisesRegex(ValueError, "source conflict"):
            apply_reviewed_update(row, update)
        row["title"] = "Different identity"
        with self.assertRaisesRegex(ValueError, "identity"):
            apply_reviewed_update(row, update)
        for quest in (95816, 95819):
            row = {
                "id": quest,
                "title": updates[quest]["title"],
                "itemState": "published",
                "items": [
                    {"itemID": 123, "quantity": 1, "group": "guaranteed", "slot": 1}
                ],
            }
            with self.assertRaisesRegex(ValueError, "source conflict"):
                apply_reviewed_update(row, updates[quest])

    def test_new_primary_minimum_cannot_be_hidden_by_reviewed_public_correction(self):
        provenance, inputs = read_inputs(ROOT)
        inputs["primary"]["records"].append(
            {"id": 92841, "title": "Valley of Bones", "items": [], "minimum": 40}
        )
        with mock.patch(
            "fau_tools.catalog.read_inputs", return_value=(provenance, inputs)
        ):
            with self.assertRaisesRegex(ValueError, "primary conflict"):
                build_complete(ROOT)

    def test_output_reproduces_every_source_id_and_explicit_unknown(self):
        source, report = build_complete(ROOT)
        actual = json.loads((ROOT / "data/catalog-complete-source.json").read_bytes())
        self.assertEqual(source, actual)
        self.assertEqual(report["publicIdsAbsentOutput"], [])
        self.assertEqual(
            sum(report["fieldCoverage"]["items"].values()), len(source["quests"])
        )
        self.assertGreater(report["counts"]["publishedEmptyItems"], 1837)
        self.assertGreater(report["counts"]["rowsWithGivers"], 3500)
        _, inputs = read_inputs(ROOT)
        self.assertEqual(report["counts"]["publicIndex"], inputs["public"]["expected"])
        identity = set(inputs["compiled"]["questIDs"]) | set(
            inputs["client"]["questIDs"]
        )
        identity.update(row["id"] for row in inputs["public"]["records"])
        identity.update(row["id"] for row in inputs["legacy"]["quests"])
        identity.update(
            row["id"]
            for row in json.loads((ROOT / "data/primary-statuses.json").read_bytes())[
                "quests"
            ]
        )
        identity.update(inputs.get("history", {}).get("questIDs", []))
        identity.update(reviewed_additions(inputs.get("reviewed")))
        self.assertEqual({row["id"] for row in source["quests"]}, identity)
        output = {row["id"]: row for row in source["quests"]}
        for quest in inputs["compiled"].get("hiddenTriggerIDs", []):
            self.assertEqual(output[quest]["questKind"], "hidden-trigger")
        for published in inputs["public"]["records"]:
            row = output[published["id"]]
            reviewed = {}
            for key in ("records", "partialRewardUpdates", "nativeRewardUpdates"):
                for entry in inputs.get("reviewed", {}).get(key, []):
                    if entry["id"] == published["id"]:
                        reviewed.update(entry["changes"])
            for field in ("items", "itemState"):
                self.assertEqual(row[field], reviewed.get(field, published[field]))
            for field in ("xp", "money", "reputation"):
                if field in published:
                    self.assertEqual(row["rewardValues"][field], published[field])

    def test_canonical_truncation_and_changed_reward_groups_are_rejected(self):
        source, _ = build_complete(ROOT)
        provenance, _ = read_inputs(ROOT)
        changed = copy.deepcopy(source)
        changed["quests"].pop()
        with self.assertRaisesRegex(ValueError, "reconciliation"):
            validate_complete(changed, provenance, ROOT)
        changed = copy.deepcopy(source)
        row = next(row for row in changed["quests"] if row["id"] == 682)
        row["items"] = [item for item in row["items"] if item["group"] != "guaranteed"]
        with self.assertRaisesRegex(ValueError, "reconciliation"):
            validate_complete(changed, provenance, ROOT)

    def test_missing_and_truncated_panels_are_unknown_not_empty(self):
        for html in (page(label="Classic Era"), page()[:-7], page(quest=10)):
            result = quest_detail(html, 9)
            self.assertEqual(result["itemState"], "unknown")
            self.assertEqual(result["items"], [])
        self.assertEqual(quest_detail(page(), 9)["itemState"], "published-empty")

    def test_classic_rewards_and_change_summaries_do_not_become_forever_rewards(self):
        classic = (
            '<section><div class="label">Classic Era</div><div class="wow-tt">'
            + item(domain="classic")
            + "</div></section>"
        )
        changed = '<div><div>Changes in Forever</div><a href="/items/456">Historical change</a></div>'
        result = quest_detail(page(changed, extra=classic), 9)
        self.assertEqual(result["items"], [])
        self.assertEqual(result["itemState"], "published-empty")
        with self.assertRaisesRegex(ValueError, "environment"):
            quest_detail(page(item(domain="classic")), 9)

    def test_reward_groups_keep_duplicate_identity_across_groups_and_quantities(self):
        result = quest_detail(
            page(
                item(quantity="\u00d72")
                + item("You will be able to choose one of these rewards:")
            ),
            9,
        )
        self.assertEqual(
            [(i["group"], i["itemID"], i["quantity"]) for i in result["items"]],
            [("guaranteed", 123, 2), ("choice", 123, 1)],
        )
        repeated = quest_detail(
            page(item(quantity="\u00d720") + item(quantity="\u00d710")), 9
        )
        self.assertEqual(
            [(row["slot"], row["quantity"]) for row in repeated["items"]],
            [(1, 20), (2, 10)],
        )
        with self.assertRaisesRegex(ValueError, "quantity"):
            quest_detail(page(item(quantity="\u00d70")), 9)

    def test_explicit_units_and_names_are_required_for_published_amounts(self):
        body = "<div><div>You will also receive:</div><div>1,450 experience</div><div>1g 4s 2c</div><div>+50 reputation with Ironforge</div></div>"
        row = quest_detail(page(body), 9)
        self.assertEqual(
            (row["xp"], row["money"], row["reputation"]),
            (1450, 10402, [{"name": "Ironforge", "amount": 50}]),
        )
        row = quest_detail(
            page("<div><div>You will also receive:</div><div>40</div></div>"), 9
        )
        self.assertNotIn("money", row)
        self.assertNotIn("xp", row)
        self.assertEqual(row["fieldStates"]["money"], "unknown")

    def test_index_retains_unconfirmed_discovery_ids_without_changing_their_environment(
        self,
    ):
        html = '<html><span>2<!-- --> results</span><a href="/quests/9" data-wowhead="quest=9&amp;domain=forever">A</a><a href="/quests/10" data-wowhead="quest=10&amp;domain=classic">B</a></html>'
        self.assertEqual(quest_index(html), (2, [9, 10]))

    def test_metadata_does_not_require_an_item_reward_or_invent_one(self):
        text = "q(9,{qg=54,lvl=15,coord={50,60,MAP.ZONE}})"
        self.assertEqual(parse(text, "fixture", {"MAP.ZONE": 100})[0], [])
        rows, _ = parse(text, "fixture", {"MAP.ZONE": 100}, include_empty=True)
        self.assertEqual(rows[0]["items"], [])
        self.assertEqual(rows[0]["locations"][0]["npcID"], 54)

    def test_independent_giver_metadata_survives_an_unsupported_restriction_for_separate_resolution(
        self,
    ):
        rows, _ = parse(
            "q(792,{classes=exclude(WARLOCK,ALL_CLASSES),qg=3145,coord={42,68,MAP.ZONE}})",
            "fixture",
            {"MAP.ZONE": 1411},
            include_empty=True,
        )
        self.assertEqual(rows[0]["unresolvedRestrictions"], ["classes"])
        self.assertEqual(
            rows[0]["locations"][0],
            {"npcID": 3145, "mapID": 1411, "x": 0.42, "y": 0.68},
        )
        self.assertEqual(rows[0]["items"], [])

    def test_typed_object_and_item_starters_never_become_npc_associations_or_coordinates(
        self,
    ):
        text = 'q(9,{provider={"i",123},providers={{"o",456},{"n",789}},coord={20,30,MAP.ZONE},groups={objective(1,{provider={"n",999}})}})'
        rows, _ = parse(text, "fixture", {"MAP.ZONE": 1411}, include_empty=True)
        self.assertEqual(
            rows[0]["locations"], [{"itemID": 123}, {"objectID": 456}, {"npcID": 789}]
        )
        rows, omissions = parse(
            "q(9,{provider={n,123}})", "fixture", {}, include_empty=True
        )
        self.assertNotIn("locations", rows[0])
        self.assertTrue(any(row.get("field") == "providers" for row in omissions))

    def test_unresolved_restrictions_accumulate_across_exact_id_occurrences(self):
        a = {"id": 9, "items": [], "sources": [], "unresolvedRestrictions": ["classes"]}
        b = {"id": 9, "items": [], "sources": [], "unresolvedRestrictions": ["races"]}
        self.assertEqual(merge(a, b)["unresolvedRestrictions"], ["classes", "races"])

    def test_native_identity_validation_requires_current_build_and_complete_framing(
        self,
    ):
        raw = (
            b"TSQW"
            + struct.pack("<I", 70374)
            + b"\0" * 16
            + struct.pack("<III", 9, 4, 9)
            + b"\0" * 8
        )
        with tempfile.TemporaryDirectory(dir=ROOT / ".work") as tmp:
            path = Path(tmp) / "questcache.wdb"
            path.write_bytes(raw)
            row = native_ids(path)
            self.assertEqual(row["questIDs"], [9])
            self.assertFalse(row["rewardLayoutVerified"])
            for bad in (
                raw[:-1],
                raw[:-8],
                raw[:4] + struct.pack("<I", 70338) + raw[8:],
            ):
                path.write_bytes(bad)
                with self.assertRaises(ValueError):
                    native_ids(path)


if __name__ == "__main__":
    unittest.main()
