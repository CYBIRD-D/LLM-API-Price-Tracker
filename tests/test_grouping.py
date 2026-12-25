import sys
import unittest
from copy import deepcopy
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from catalog import catalog
from generate_readme import FAMILIES, display_rates, make_table


class GroupingTests(unittest.TestCase):
    def setUp(self):
        self.models, self.rates = catalog()

    def test_every_model_and_source_survives(self):
        before = deepcopy(self.rates)
        rows = display_rates(self.models, self.rates)
        self.assertEqual(before, self.rates)
        self.assertCountEqual([m for row in rows for m in row['model_ids']],
                              [m for row in before for m in row['model_ids']])
        self.assertEqual({r['pricing_source'] for r in before},
                         {url for r in rows for url in r.get('sources',[r['pricing_source']])})
        labels = [r['label'] for r in rows]
        for group, (members, _) in FAMILIES.items():
            self.assertEqual(labels.count(group), 1)
            self.assertFalse(set(members).intersection(labels))
        for name in ['MiniMax M2.7','MiniMax M3','Grok 4.5','GPT-5.5','GPT-5.6 Sol (Regular Price)']:
            self.assertIn(name, labels)
        self.assertIn('Muse Spark Open | Mixed |', make_table())

    def test_changed_terms_split_the_row(self):
        pair = [r for r in self.rates if r['label'] in ('Grok 4.6','Grok 4.7')]
        self.assertEqual(len(display_rates(self.models,pair)),1)
        for field, value in [('input',1),('cached_input',0.3),('output',8),
                             ('cache_write',5),('rate_type','promo'),('data_policy','contributor'),
                             ('current_promotion',{'discount':'50%'})]:
            with self.subTest(field=field):
                changed = [pair[0], dict(pair[1], **{field:value})]
                self.assertEqual(len(display_rates(self.models,changed)),2)
        pair[0]['context_tiers'][0]['min_prompt_tokens'] += 1
        self.assertEqual(len(display_rates(self.models,pair)),2)

    def test_unknown_cache_or_different_provider_stays_separate(self):
        pair = [r for r in self.rates if r['label'] in ('Claude Opus 5.5','Claude Opus 5.6')]
        self.assertEqual(len(display_rates(self.models,[dict(r,cached_input=None) for r in pair])),2)
        self.models[pair[0]['model_ids'][0]]['provider'] = 'Other'
        self.assertEqual(len(display_rates(self.models,pair)),2)
