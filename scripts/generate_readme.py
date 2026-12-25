"""Regenerate the README's Markdown leaderboard from data/*.json."""
from pathlib import Path
from catalog import ROOT, catalog, validate, sorted_rates, access_display, params_display, combined

START='<!-- CATALOG:START -->'
END='<!-- CATALOG:END -->'

def money(value):
    """Human-readable USD without binary-float artifacts or redundant zeroes."""
    if value is None:
        return '—'
    numeric = f'{round(float(value), 6):.6f}'.rstrip('0').rstrip('.')
    if '.' not in numeric:
        numeric += '.00'
    elif len(numeric.partition('.')[2]) == 1:
        numeric += '0'
    return '$' + numeric

def escape(s):
    return str(s).replace('|', '\\|').replace('\n', ' ').replace('\r',' ')

# Family membership is reviewed separately from prices. Never infer it from cost.
# A changed tariff automatically splits the group on the next build.
FAMILIES = {
    'Hy4 Flash / Hy4.1 Flash': (
        ('Hy4 Flash', 'Hy4.1 Flash'),
        '1M context. List rates shown. Discounted rates on Dec 26 were $0.035 / $0.0015 / $0.1405.'),
    'Muse Spark 1.1/1.2/1.3 / Muse Spark Open': (
        ('Muse Spark 1.1/1.2/1.3', 'Muse Spark Open'),
        '1M context. Versions 1.1–1.3 are closed. Only Spark Open has public weights.'),
    'GLM-5.1/5.2/5.3/5.4': (
        ('GLM-5.1', 'GLM-5.2/5.3', 'GLM-5.4'),
        '5.1 supports 200K context. Versions 5.2–5.4 support 1M.'),
    'Grok 4.6/4.7': (('Grok 4.6', 'Grok 4.7'), '500K context. From 200K tokens, $4 input / $1 cache / $12 output.'),
    'Gemini 4 Hydrogen / Gemini Helium': (
        ('Gemini 4 Hydrogen', 'Gemini Helium'), '1M context, implicit caching only. Output includes thinking tokens.'),
    'Claude Sonnet 5.5/5.6': (('Claude Sonnet 5.5', 'Claude Sonnet 5.6'), '1M context. Cache writes (5m/1h) $2.50/$4.'),
    'Claude Opus 5.5/5.6': (('Claude Opus 5.5', 'Claude Opus 5.6'), '1M context. Cache writes (5m/1h) $5/$8.'),
    'GPT-6.1/6.2 Sol': (('GPT-6.1 Sol', 'GPT-6.2 Sol'),
        '1.05M context. Above 272K input, $4 / $0.20 / $15. Cache writes (30m/12h) $2.50/$5 short, $5/$10 long.'),
    'GPT-6.2/6.3 Astra': (('GPT-6.2 Astra', 'GPT-6.3 Astra'),
        '1.05M context. Above 272K input, $16 / $0.80 / $60. Cache writes (30m/12h) $10/$20 short, $20/$40 long.'),
}


def billing_terms(rate):
    fields = ('input', 'cached_input', 'output', 'rate_type', 'data_policy',
              'cache_write', 'cache_write_1h', 'cache_write_12h', 'time_tier_utc',
              'promo_guaranteed_through', 'promo_ends_on', 'pricing_basis')
    # The last tier ends at the model capacity. Earlier boundaries affect billing.
    tiers = [dict(t) for t in rate.get('context_tiers', [])]
    if tiers:
        tiers[-1].pop('max_prompt_tokens', None)
    promo = rate.get('current_promotion') or {}
    return ([rate.get(k) for k in fields], tiers,
            {k:v for k,v in promo.items() if k not in ('source','as_of')})


def display_rates(models, rates):
    remaining = {r['id']: r for r in rates}
    grouped = []
    for title, (labels, notes) in FAMILIES.items():
        members = [r for r in remaining.values() if r['label'] in labels]
        if len(members) != len(labels) or {r['label'] for r in members} != set(labels):
            continue
        members.sort(key=lambda r: labels.index(r['label']))
        first = members[0]
        ids = [mid for r in members for mid in r['model_ids']]
        if len({models[mid]['provider'] for mid in ids}) != 1:
            continue
        if any(first.get(k) is None for k in ('input','cached_input','output')):
            continue
        if any(billing_terms(r) != billing_terms(first) for r in members[1:]):
            continue
        sources = list(dict.fromkeys(r['pricing_source'] for r in members))
        grouped.append(dict(first, label=title, notes=notes, model_ids=ids, sources=sources))
        for r in members:
            del remaining[r['id']]
    return sorted_rates([*remaining.values(), *grouped])


def make_table():
    models, rates = catalog()
    problems = validate(models, rates)
    if problems:
        raise ValueError('Catalog validation failed: '+'; '.join(problems))
    head=['Rank','Provider','Model','Open/Closed','Parameters (Total / Active)',
          'Input','Cached Input','Output','Combined','Notes','Pricing source']
    lines=['| '+' | '.join(head)+' |','|'+'|'.join(['---:']+['---']*4+['---:']*4+['---']*2)+'|']
    for idx,rate in enumerate(display_rates(models, rates),1):
        mids=rate['model_ids']
        source=f"[Source]({rate['pricing_source']})"
        if len(rate.get('sources', [])) > 1:
            source=' · '.join(f"[Source {i}]({url})" for i,url in enumerate(rate['sources'],1))
        name=rate['label']
        param_text=params_display(mids,models)
        parameter_sources={models[mid].get('parameter_source') for mid in mids}
        if param_text not in ('Not disclosed', 'Varies / see catalog') and len(parameter_sources)==1 and None not in parameter_sources:
            param_text=f"[{param_text}]({next(iter(parameter_sources))})"
        if param_text == 'Varies / see catalog':
            param_text='[Varies / see catalog](docs/model-catalog.md)'
        data=[str(idx), rate['model_ids'] and models[mids[0]]['provider'],
              name, access_display(mids,models),param_text,
              money(rate['input']),money(rate['cached_input']),money(rate['output']),
              '**'+money(combined(rate))+'**',rate.get('notes','') or '—',source]
        lines.append('| '+' | '.join(escape(x) for x in data)+' |')
    return '\n'.join(lines)

def regenerate(readme=None):
    readme=Path(readme) if readme else ROOT/'README.md'
    text=readme.read_text(encoding='utf-8')
    if text.count(START)!=1 or text.count(END)!=1:
        raise ValueError('README needs exactly one pair of CATALOG markers')
    before, rest=text.split(START)
    _,after=rest.split(END)
    updated=before+START+'\n'+make_table()+'\n'+END+after
    readme.write_text(updated,encoding='utf-8')
    return updated

if __name__=='__main__':
    regenerate()
    print('Regenerated README.md')
