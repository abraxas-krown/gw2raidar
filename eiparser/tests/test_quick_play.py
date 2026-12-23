import unittest

from analyser.bosses import IDS, Mode, UnsupportedEncounter, find_boss
from eiparser.adapter import is_quick_play

# EI encounter IDs
VALE_GUARDIAN = 0x020101
AETHERBLADE_HIDEOUT = 0x040301
TEMPLE_OF_FEBE = 0x040502
SKORVALD = 0x030201
STANDARD_KITTY_GOLEM = 0x080106


class IsQuickPlayTest(unittest.TestCase):
    def test_quickplay_boost(self):
        self.assertTrue(is_quick_play({"presentInstanceBuffs": [[77676, 1, 0]]}))

    def test_quickplay_morale(self):
        self.assertTrue(is_quick_play({"presentInstanceBuffs": [[12345, 3, 1, 1000], [79492, 1, 0]]}))

    def test_other_instance_buffs(self):
        self.assertFalse(is_quick_play({"presentInstanceBuffs": [[68087, 5, 0]]}))

    def test_no_instance_buffs(self):
        self.assertFalse(is_quick_play({}))
        self.assertFalse(is_quick_play({"presentInstanceBuffs": None}))


class FindBossQuickPlayTest(unittest.TestCase):
    def test_raid_encounter(self):
        boss = find_boss(AETHERBLADE_HIDEOUT, is_quick_play=True)
        self.assertEqual(boss.mode, Mode.QUICK_PLAY)
        self.assertEqual(boss.tag, "QP")
        self.assertEqual(boss.base_name, "Aetherblade Hideout")
        self.assertEqual(boss.area_id, AETHERBLADE_HIDEOUT + 0x3000000)
        self.assertEqual(boss.base_area_id, AETHERBLADE_HIDEOUT)

    def test_fractal_is_rejected(self):
        with self.assertRaisesRegex(UnsupportedEncounter, "Quick Play"):
            find_boss(SKORVALD, is_quick_play=True)
        with self.assertRaises(UnsupportedEncounter):
            find_boss(SKORVALD)
        self.assertEqual(find_boss(SKORVALD, is_cm=True).mode, Mode.CM)
        self.assertNotIn("Skorvald the Shattered (QP)", IDS)

    def test_normal_is_not_quick_play(self):
        self.assertEqual(find_boss(AETHERBLADE_HIDEOUT).mode, Mode.NORMAL)

    def test_challenge_modes_win(self):
        self.assertEqual(find_boss(TEMPLE_OF_FEBE, is_cm=True, is_quick_play=True).mode, Mode.CM)
        self.assertEqual(find_boss(TEMPLE_OF_FEBE, is_legendary_cm=True, is_quick_play=True).mode,
                         Mode.LEGENDARY_CM)
        self.assertEqual(find_boss(SKORVALD, is_cm=True, is_quick_play=True).mode, Mode.CM)

    def test_no_quick_play_for_other_kinds(self):
        self.assertEqual(find_boss(VALE_GUARDIAN, is_quick_play=True).mode, Mode.NORMAL)
        self.assertEqual(find_boss(STANDARD_KITTY_GOLEM, is_quick_play=True).mode, Mode.NORMAL)
