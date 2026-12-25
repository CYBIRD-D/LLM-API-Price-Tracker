import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from catalog import catalog, validate, combined, sorted_rates, access_display, params_display
from generate_readme import make_table, money, display_rates

class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.models,cls.rates=catalog()

    def test_data_validates(self):
        self.assertEqual(validate(self.models,self.rates),[])

    def test_price_arithmetic(self):
        self.assertAlmostEqual(combined({'input':0.10,'output':0.50}),0.60)

    def test_sorted_cost_non_decreasing(self):
        r=sorted_rates(self.rates)
        self.assertEqual([round(combined(x),7) for x in r],
                         sorted(round(combined(x),7) for x in r))

    def test_cache_tiebreaker(self):
        r=sorted_rates([{'input':2,'output':10,'cached_input':.2,'label':'A'},
                        {'input':2,'output':10,'cached_input':.1,'label':'B'}])
        self.assertEqual(r[0]['label'],'B')

    def test_parameter_render(self):
        mid=next(k for k,v in self.models.items() if v['name']=='Mistral Small 4')
        self.assertIn('119B',params_display([mid],self.models))
        self.assertIn('6.5B active',params_display([mid],self.models))

    def test_contributor_not_merged_with_standard(self):
        names=[r['label'] for r in self.rates]
        self.assertTrue(any('Contributor' in n for n in names))
        self.assertTrue(any('Muse Spark 1.1/1.2/1.3' == n for n in names))

    def test_open_closed_are_only_labels(self):
        self.assertEqual({m['openness'] for m in self.models.values()}, {'Open','Closed'})
        self.assertTrue(all('weights_status' not in m for m in self.models.values()))
        self.assertEqual(access_display(['qwen--qwen3-8-max'], self.models), 'Open')
        self.assertEqual(access_display(['qwen--qwen3-7-flash'], self.models), 'Closed')

    def test_currency_display_never_has_float_artifacts(self):
        self.assertEqual(money(0.1+0.2),'$0.30')
        self.assertEqual(money(0.3+1.1),'$1.40')
        self.assertEqual(money(0.003),'$0.003')
        self.assertEqual(money(0.125),'$0.125')
        self.assertEqual(money(2.0),'$2.00')
        table=make_table()
        self.assertNotIn('$0.300000',table)
        self.assertNotIn('$1.400000',table)
        self.assertNotIn('Open weights',table)

    def test_deepseek_new_flash_params_not_old_flash(self):
        ds=self.models['deepseek--deepseek-v4-1-flash']
        self.assertEqual(ds['total_parameters_b'],552)
        self.assertEqual(ds['active_parameters_range_b'],[8,16])
        self.assertIn('8B–16B active',params_display([ds['id']],self.models))

    def test_kimi_open_models_and_speed_tier(self):
        ids = [
            'kimi--kimi-k2-6', 'kimi--kimi-k2-7-code',
            'kimi--kimi-k2-7-code-highspeed', 'kimi--kimi-k3'
        ]
        self.assertTrue(all(self.models[mid]['openness'] == 'Open' for mid in ids))
        self.assertEqual(self.models['kimi--kimi-k2-6']['total_parameters_b'], 1000)
        self.assertEqual(self.models['kimi--kimi-k2-7-code']['active_parameters_b'], 32)
        highspeed = self.models['kimi--kimi-k2-7-code-highspeed']
        self.assertEqual(highspeed['active_parameters_b'], 32)
        self.assertEqual(highspeed['hosted_variant_of'], 'kimi--kimi-k2-7-code')

    def test_glm_turbo_not_assumed_open(self):
        turbo = self.models['glm-z-ai--glm-5-turbo']
        self.assertEqual(turbo['openness'], 'Closed')
        self.assertIsNone(turbo['total_parameters_b'])
        self.assertEqual(self.models['glm-z-ai--glm-5']['openness'], 'Open')

    def test_glimmer_15_and_helium(self):
        prices = {r['label']: r for r in self.rates}
        for label, access, cost in [('Muse Glimmer 1.5', 'Open', (0.30, 0.04, 1.20)),
                                    ('Gemini Helium', 'Closed', (1.50, 0.075, 7.50))]:
            rate = prices[label]
            model = self.models[rate['model_ids'][0]]
            self.assertEqual(model['openness'], access)
            self.assertEqual(model['release_date'], '2026-12-18')
            self.assertEqual((rate['input'], rate['cached_input'], rate['output']), cost)

    def test_readme_has_visible_update_date(self):
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text(encoding='utf-8')
        self.assertIn('## Last updated: **2026-12-26**', readme.split('<!-- CATALOG:START -->')[0])
        self.assertIn('| Kimi | Kimi K2.7 Code Highspeed | Open |', readme)

    def test_gpt63_astra_standard_and_long_context(self):
        mid = 'openai--gpt-6-3-astra'
        self.assertEqual(self.models[mid]['api_model_id'], 'gpt-6.3-astra')
        self.assertEqual(self.models[mid]['release_date'], '2026-12-11')
        rates = [r for r in self.rates if mid in r['model_ids']]
        self.assertEqual(len(rates), 1)
        rate = rates[0]
        self.assertEqual(rate['rate_type'], 'standard')
        self.assertEqual((rate['input'], rate['cached_input'], rate['output']), (8, 0.4, 40))
        self.assertEqual(rate['context_tiers'], [
            {'min_prompt_tokens': 272001, 'max_prompt_tokens': 922000,
             'input': 16, 'cached_input': 0.8, 'output': 60}])
        self.assertEqual((rate['cache_write'], rate['cache_write_12h']), (10, 20))
        self.assertFalse(rate['ultrafast_available'])

    def test_new_models_and_deprecation(self):
        rows = {r['id']: r for r in self.rates}
        self.assertEqual(self.models['google--gemini-4-argon']['openness'], 'Closed')
        self.assertEqual(self.models['meta--muse-wonder-1-0']['openness'], 'Closed')
        self.assertEqual(self.models['meta--muse-wonder-full-1-0']['api_status'], 'subscription_only')
        self.assertNotIn('meta--muse-wonder-full-1-0', [mid for r in self.rates for mid in r['model_ids']])
        self.assertFalse(any('google--gemini-4-argon' in r['model_ids'] for r in self.rates))
        self.assertEqual(self.models['google--gemini-4-argon']['redirects_to'], 'gemini-4-carbon')
        self.assertEqual(rows['meta--muse-wonder-1-0']['cached_input'], 0.20)
        self.assertNotIn('google--gemini-3-5-flash', rows)
        self.assertEqual(self.models['google--gemini-3-7-flash']['redirects_to'], 'gemini-3.8-flash')
        self.assertEqual(self.models['google--gemini-3-5-flash']['redirects_to'], 'gemini-3.6-flash')
        self.assertNotIn('google--gemini-3-7-flash', rows['google--gemini-3-6-3-7-3-8-flash-promo']['model_ids'])
        self.assertGreaterEqual(len(self.models), 69)
        self.assertGreaterEqual(len(self.rates), 63)

    def test_minimax_open_and_rates(self):
        for mid in ('minimax--m2-7', 'minimax--m2-7-highspeed', 'minimax--m3'):
            self.assertEqual(self.models[mid]['openness'], 'Open')
        self.assertEqual(self.models['minimax--m2-7']['total_parameters_b'], 230)
        self.assertEqual(self.models['minimax--m2-7']['active_parameters_b'], 10)
        self.assertEqual(self.models['minimax--m3']['total_parameters_b'], 428)
        self.assertEqual(self.models['minimax--m3']['active_parameters_b'], 23)
        self.assertEqual(self.models['minimax--m2-7-highspeed']['hosted_variant_of'], 'minimax--m2-7')
        rows = {p['id']: p for p in self.rates}
        self.assertEqual(rows['minimax--m3-standard']['input'], 0.30)
        self.assertEqual(rows['minimax--m3-standard']['cached_input'], 0.06)
        self.assertEqual(rows['minimax--m3-priority']['output'], 1.80)
        self.assertEqual(rows['minimax--m3-priority']['context_tiers'][0]['input'], 0.90)
        self.assertEqual(rows['minimax--m2-7-highspeed']['cached_input'], 0.06)
        self.assertEqual(rows['minimax--m2-7-highspeed']['cache_write'], 0.375)
        self.assertGreaterEqual(len(self.models), 72)
        self.assertGreaterEqual(len(self.rates), 67)
        tab=make_table()
        self.assertIn('| MiniMax | MiniMax M3 | Open |', tab)
        self.assertIn('| MiniMax | MiniMax M3 — Priority | Open |', tab)

    def test_muse_spark_open_and_deepseek_1214(self):
        muse=self.models['meta-openrouter--muse-spark-open']
        self.assertEqual(muse['openness'],'Open')
        self.assertEqual(muse['total_parameters_b'],816)
        self.assertEqual(muse['active_parameters_b'],42)
        self.assertEqual(self.models['meta-openrouter--muse-spark-1-2']['openness'],'Closed')
        deep=self.models['deepseek--deepseek-v4-1-flash-1214']
        self.assertEqual(deep['openness'],'Open')
        self.assertEqual(deep['api_model_id'],'deepseek-flash')
        self.assertEqual(deep['total_parameters_b'],552)
        self.assertEqual(deep['active_parameters_range_b'],[8,16])
        self.assertEqual(self.models['deepseek--deepseek-v4-1-flash']['api_status'],'superseded')
        rates={r['id']:r for r in self.rates}
        self.assertEqual(rates['deepseek--deepseek-v4-1-flash-off-peak']['input'],0.15)
        self.assertEqual(rates['deepseek--deepseek-v4-1-flash-peak']['output'],1.2)
        self.assertEqual(rates['deepseek--deepseek-v4-1-flash-peak']['model_ids'],[deep['id']])
        self.assertEqual(rates['meta-openrouter--muse-spark-open']['cached_input'],0.15)

    def test_promo_regular_rate_labels_use_parentheses(self):
        for r in self.rates:
            self.assertNotIn(' — Promo',r['label'])
            self.assertNotIn(' — Regular Price',r['label'])
            if r['rate_type']=='promo':
                self.assertIn('(Promo)',r['label'])
            if r['rate_type']=='regular':
                self.assertIn('(Regular Price)',r['label'])

    def test_kimi_k31_and_minimax_m31(self):
        rates={r['id']:r for r in self.rates}
        k=self.models['kimi--kimi-k3-1-pro']
        kh=self.models['kimi--kimi-k3-1-pro-highspeed']
        mf=self.models['minimax--m3-1-flash']
        self.assertEqual(k['openness'],'Open')
        self.assertEqual(kh['openness'],'Open')
        self.assertEqual(k['total_parameters_b'],2800)
        self.assertEqual(k['active_parameters_b'],104)
        self.assertEqual(k['weight_release_date'],'2026-11-04')
        self.assertEqual(kh['hosted_variant_of'],k['id'])
        self.assertEqual(mf['openness'],'Open')
        self.assertEqual((mf['total_parameters_b'],mf['active_parameters_b']),(428,23))
        self.assertIn('MiniMaxAI/MiniMax-M3.1-Flash',mf['parameter_source'])
        self.assertEqual((rates['kimi--kimi-k3-1-pro']['input'],rates['kimi--kimi-k3-1-pro']['cached_input'],rates['kimi--kimi-k3-1-pro']['output']),(2,0.2,10))
        self.assertEqual((rates['kimi--kimi-k3-1-pro-highspeed']['input'],rates['kimi--kimi-k3-1-pro-highspeed']['cached_input'],rates['kimi--kimi-k3-1-pro-highspeed']['output']),(4,0.2,20))
        self.assertEqual((rates['minimax--m3-1-flash']['input'],rates['minimax--m3-1-flash']['cached_input'],rates['minimax--m3-1-flash']['output']),(0.15,0.015,0.6))
        self.assertIn('| MiniMax | MiniMax M3.1 Flash | Open |',make_table())
        self.assertIn('| Kimi | Kimi K3.1 Pro | Open |',make_table())

    def test_mistral_large4_is_public_at_new_price(self):
        model=self.models['mistral--mistral-large-4']
        self.assertEqual(model['openness'],'Open')
        self.assertEqual((model['total_parameters_b'],model['active_parameters_b']),(1050,52))
        self.assertIn('Mistral-Large-4-1T-A52B',model['parameter_source'])
        price=next(p for p in self.rates if p['id']==model['id'])
        self.assertEqual((price['input'],price['cached_input'],price['output']),(0.7,0.07,2.1))
        self.assertEqual(price['rate_type'],'standard')

    def test_gpt61_terra_pricing_and_long_context(self):
        model=self.models['openai--gpt-6-1-terra']
        self.assertEqual(model['openness'],'Closed')
        self.assertIsNone(model['total_parameters_b'])
        self.assertEqual(model['api_model_id'],'gpt-6.1-terra')
        price=next(p for p in self.rates if p['id']==model['id'])
        self.assertEqual((price['input'],price['cached_input'],price['output']),(1,0.05,5))
        self.assertEqual((price['cache_write'],price['cache_write_12h']),(1.25,2.5))
        t=price['context_tiers'][0]
        self.assertEqual((t['min_prompt_tokens'],t['max_prompt_tokens']),(272001,1050000))
        self.assertEqual((t['input'],t['cached_input'],t['output']),(2,0.1,7.5))
        self.assertIn('| OpenAI | GPT-6.1 Terra | Closed |',make_table())

    def test_hy4_openrouter_undiscounted_price(self):
        model=self.models['tencent-openrouter--hy4']
        self.assertEqual(model['name'],'Hy4')
        self.assertEqual(model['openness'],'Open')
        self.assertEqual((model['total_parameters_b'],model['active_parameters_b']),(770,49))
        self.assertEqual(model['api_model_id'],'tencent/hy4')
        rate=next(r for r in self.rates if r['id']==model['id'])
        self.assertEqual(rate['label'],'Hy4')
        self.assertEqual(rate['rate_type'],'standard')
        self.assertEqual((rate['input'],rate['cached_input'],rate['output']),(0.834,0.042,2.501))
        self.assertEqual(rate['pricing_basis'],'undiscounted_list_price')
        self.assertEqual(rate['current_promotion']['input'],0.417)
        self.assertIn('| Tencent / OpenRouter | Hy4 | Open |',make_table())

    def test_fable52_and_muse_ember(self):
        rates={r['id']:r for r in self.rates}
        fable=self.models['anthropic--claude-fable-5-2']
        self.assertEqual(fable['api_model_id'],'claude-fable-5-2')
        self.assertEqual(fable['openness'],'Closed')
        self.assertIsNone(fable['total_parameters_b'])
        f=rates['anthropic--claude-fable-5-2']
        self.assertEqual((f['input'],f['cached_input'],f['output']),(8,0.20,40))
        self.assertEqual(f['rate_type'],'standard')
        self.assertEqual(f['cache_write_5m'],10)
        self.assertEqual(f['cache_write_1h'],16)
        self.assertEqual(f['fast_mode']['output'],80)
        self.assertNotIn('Promo',f['label'])
        ember=self.models['meta--muse-ember-1-0']
        self.assertEqual(ember['api_model_id'],'muse-ember-1.0')
        self.assertEqual(ember['openness'],'Closed')
        self.assertIsNone(ember['total_parameters_b'])
        e=rates['meta--muse-ember-1-0']
        self.assertEqual((e['input'],e['cached_input'],e['output']),(0.10,0.004,0.50))
        self.assertEqual(e['context_tiers'][0]['min_prompt_tokens'],200001)
        self.assertEqual((e['context_tiers'][0]['input'],e['context_tiers'][0]['cached_input'],e['context_tiers'][0]['output']),(0.30,0.012,1.50))
        self.assertIn('| Meta | Muse Ember 1.0 | Closed |',make_table())
        self.assertIn('| Anthropic | Claude Fable 5.2 | Closed |',make_table())

    def test_gemini4_carbon_undiscounted_only(self):
        model=self.models['google--gemini-4-carbon']
        self.assertEqual(model['openness'],'Closed')
        self.assertEqual(model['api_model_id'],'gemini-4-carbon')
        self.assertIsNone(model['total_parameters_b'])
        rates=[r for r in self.rates if 'google--gemini-4-carbon' in r['model_ids']]
        self.assertEqual(len(rates),1)
        rate=rates[0]
        self.assertEqual(rate['label'],'Gemini 4 Carbon')
        self.assertEqual(rate['rate_type'],'standard')
        self.assertEqual((rate['input'],rate['cached_input'],rate['output']),(4,0.2,20))
        self.assertEqual(rate['effective_from'],'2026-12-01')
        self.assertEqual(rate['pricing_basis'],'undiscounted_list_price')
        self.assertEqual(rate['introductory_rate_not_ranked']['input'],2)
        self.assertIn('| Google | Gemini 4 Carbon | Closed |',make_table())
        self.assertNotIn('Gemini 4 Carbon (Promo)',make_table())
        self.assertNotIn('Gemini 4 Carbon (Regular Price)',make_table())

    def test_hy4_flash_standard_price_not_promo(self):
        model=self.models['tencent-openrouter--hy4-flash']
        self.assertEqual(model['openness'],'Open')
        self.assertEqual((model['total_parameters_b'],model['active_parameters_b']),(224,12))
        self.assertEqual(model['api_model_id'],'tencent/hy4-flash')
        rate=next(r for r in self.rates if r['id']==model['id'])
        self.assertEqual(rate['label'],'Hy4 Flash')
        self.assertEqual(rate['rate_type'],'standard')
        self.assertEqual((rate['input'],rate['cached_input'],rate['output']),(0.070,0.003,0.281))
        self.assertEqual(rate['pricing_basis'],'undiscounted_list_price')
        self.assertEqual((rate['current_promotion']['input'],rate['current_promotion']['cached_input'],rate['current_promotion']['output']),(0.035,0.0015,0.1405))
        table=make_table()
        self.assertIn('| Tencent / OpenRouter | Hy4 Flash / Hy4.1 Flash | Open |',table)
        self.assertNotIn('Hy4 Flash (Promo)',table)
        self.assertNotIn('Hy4 Flash (Regular Price)',table)

    def test_gpt62_astra_sol_standard_and_long_context(self):
        cases=(('openai--gpt-6-2-astra','gpt-6.2-astra',(8,0.4,40),(16,0.8,60),(10,20)),
               ('openai--gpt-6-2-sol','gpt-6.2-sol',(2,0.1,10),(4,0.2,15),(2.5,5)))
        table=make_table()
        for mid,api_id,short,long,write in cases:
            model=self.models[mid]
            self.assertEqual(model['openness'],'Closed')
            self.assertIsNone(model['total_parameters_b'])
            self.assertEqual(model['api_model_id'],api_id)
            price=next(r for r in self.rates if r['id']==mid)
            self.assertEqual(price['rate_type'],'standard')
            self.assertEqual((price['input'],price['cached_input'],price['output']),short)
            self.assertEqual((price['cache_write'],price['cache_write_12h']),write)
            tier=price['context_tiers'][0]
            self.assertEqual((tier['min_prompt_tokens'],tier['max_prompt_tokens']),(272001,922000))
            self.assertEqual((tier['input'],tier['cached_input'],tier['output']),long)
            group = 'GPT-6.2/6.3 Astra' if 'astra' in api_id else 'GPT-6.1/6.2 Sol'
            self.assertIn('| OpenAI | '+group+' | Closed |',table)
        self.assertGreaterEqual(len(self.models),85)
        self.assertGreaterEqual(len(self.rates),79)

    def test_glm54_and_minimax_m4(self):
        for mid, total, active, prices in (
            ('glm-z-ai--glm-5-4',750,None,(1.4,0.26,4.4)),
            ('minimax--m4',2740,66,(0.8,0.05,3.1)),
        ):
            model=self.models[mid]
            self.assertEqual(model['openness'],'Open' if mid == 'glm-z-ai--glm-5-4' else 'Closed')
            self.assertEqual((model['total_parameters_b'],model['active_parameters_b']),(total,active))
            rate=next(r for r in self.rates if r['id']==mid)
            self.assertEqual((rate['input'],rate['cached_input'],rate['output']),prices)
            self.assertEqual(rate['rate_type'],'standard')
            self.assertTrue(rate['pricing_corroboration'])

    def test_muse_ember_11(self):
        model=self.models['meta--muse-ember-1-1']
        self.assertEqual(model['api_model_id'],'muse-ember-1.1')
        self.assertEqual(model['openness'],'Closed')
        self.assertIsNone(model['total_parameters_b'])
        rates=[r for r in self.rates if model['id'] in r['model_ids']]
        self.assertEqual(len(rates),1)
        r=rates[0]
        self.assertEqual((r['input'],r['cached_input'],r['output']),(0.07,0.002,0.35))
        self.assertEqual(r['context_tiers'],[])
        self.assertEqual(r['rate_type'],'standard')
        self.assertIn('| Meta | Muse Ember 1.1 | Closed |',make_table())

    def test_international_qwen_and_gemini_rates(self):
        expected = {
            'Qwen4-Max': (1.5, None, 4.5),
            'Qwen4-35B-A3B': (0.06, 0.003, 0.36),
            'Gemini 4 Hydrogen': (1.5, 0.075, 7.5),
            'Gemini 4 Neon': (3, 0.15, 15),
        }
        for label, amounts in expected.items():
            rows = [r for r in self.rates if r['label'] == label]
            self.assertEqual(len(rows), 1)
            self.assertEqual(tuple(rows[0][k] for k in ('input', 'cached_input', 'output')), amounts)

    def test_table_row_count(self):
        table=make_table()
        self.assertEqual(len(table.splitlines()),len(display_rates(self.models, self.rates))+2)

if __name__=='__main__':
    unittest.main()
