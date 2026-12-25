# Changelog

## 2026-12-26 — Group matching rates

Grouped nine families while preserving the individual catalog records. Verified GLM-5.4 weights and refreshed long-context and cache details for Grok, GPT and Claude.

## 2026-12-26 — Catalog corrections

Added Gemini 4 Hydrogen and Neon, Qwen4-Max and Qwen4-35B-A3B. Removed both Argon rates after the Carbon migration and removed the expired Ember 1.1 launch offer. Verified open weights for Kimi K3.1 Pro (including Highspeed), Hy4 and Hy4 Flash.

## 2026-12-26 — December model prices

Added Mistral 5 Nano and Flash, Claude Opus and Sonnet 5.6, and Hy4.1 Flash. The Tencent row ranks the list price. Kimi K3.2 Flash uses announced rates while [self-service API access](https://platform.kimi.com/docs/pricing/chat) and downloadable weights are pending.

## 2026-12-19 — Muse Glimmer 1.5 and Gemini Helium

Added [Muse Glimmer 1.5](https://openrouter.ai/meta/muse-glimmer-1.5) alongside Glimmer 30B and [Gemini Helium](https://ai.google.dev/gemini-api/docs/pricing#gemini-helium) at standard rates. Helium supports implicit caching only. Both models launched on December 18.

## 2026-12-16 — DeepSeek V4.1 Flash 1214

- Added the December 14 MIT-licensed checkpoint; the existing `deepseek-flash` alias now serves 1214. Preserved the 1017 checkpoint in the model catalog as superseded.
- Confirmed peak and off-peak token rates are unchanged against the [official pricing page](https://api-docs.deepseek.com/quick_start/pricing/). Updated the two existing rate labels, sources and verification dates; no new ranked rows or price-change events. Updated the baseline notes to avoid a metadata-only price event.

## 2026-12-14 — GPT-6.3 Astra

- Added GPT-6.3 Astra, released December 11. Standard text API rates are unchanged from GPT-6.2 Astra: $8 input / $0.40 cached input / $40 output per million tokens ($48 combined).
- Recorded the long-context threshold and rates, and 30-minute and 12-hour cache-write rates. The leaderboard adds only the Standard row, with GPT-6.2 Astra retained separately.

## 2026-12-11 — Muse Ember 1.1

- Added Muse Ember 1.1, released December 8, with normal API rates of $0.07 input / $0.002 cached input / $0.35 output per million tokens ($0.42 combined). No long-context premium.
- Retained Muse Ember 1.0 at its existing rates and renamed its display label to distinguish the two versions. Both are Closed with undisclosed parameter counts.
- Free launch access through December 15, 23:59 PST is recorded in metadata, not as a ranked promo row.

## 2026-12-07 — GLM-5.4 and MiniMax M4

- Added GLM-5.4 (November 23; pay-as-you-go API December 2), Closed, approximately 750B total and undisclosed active parameters; $1.40 input / $0.26 cached input / $4.40 output per million tokens.
- Added MiniMax M4 (December 3), Closed pending downloadable weights, 2.74T / 66B active; $0.80 input / $0.05 cached input / $3.10 output per million tokens.
- Standard rates only. The official pricing-page snapshots available to this review were stale, so recent secondary pricing records corroborate both tariffs. Other rates unchanged.

## 2026-11-18 — Hy4 Flash and GPT-6.2 Astra / Sol

- Added **Tencent Hy4 Flash** (November 16, 2026): **224B total / 12B active**, including 64B Engram parameters, 1M context and text/image input. Marked **Closed**: Tencent plans to release weights, but no matching official checkpoint is downloadable yet.
- Ranked **only its undiscounted official USD list price**, $0.070 input / $0.003 cached / $0.281 output, **$0.351 combined** per million input + one million output tokens. The current 50% discount ($0.035/$0.0015/$0.1405) is retained in Notes and metadata, without a Promo or Regular Price row.
- Added **GPT-6.2 Sol** (November 17, 2026), **Closed**, undisclosed parameters, $2 input / $0.10 cache / $10 output (**$12 combined**). This is the ongoing standard price, the same as GPT-6.1 Sol.
- Added **GPT-6.2 Astra** (November 17, 2026), **Closed**, undisclosed parameters, $8 input / $0.40 cache / $40 output (**$48 combined**). No temporary promo is involved.
- Stored long-context (>272K prompt) price tiers for both OpenAI models, 30-minute/12-hour cache-write prices, and Ultrafast mode availability. Did not invent a separate Ultrafast tariff.
- Regenerated leaderboard/catalog, added sources and price-history entries. All existing records and amounts are unchanged.

## 2026-11-11 — Gemini 4 Carbon (normal list price only)

- Added **Gemini 4 Carbon**, announced October 28, 2026, and publicly launched to paid Gemini API users on November 10 as `gemini-4-carbon`.
- **Closed**, no public model weights or parameter counts; 1,048,576-token context, multimodal input and text output.
- As requested, ranked **only the normal undiscounted API list price**: **$4 input / $0.20 cached input / $20 output**, combined **$24** per million input + million output tokens. Label is simply `Gemini 4 Carbon`, with no **Promo** or **Regular Price** suffix.
- Google currently charges an introductory **$2/$0.10/$10** until November 30, 2026; this is recorded only in the rate Notes and `introductory_rate_not_ranked`, **not** as a second price row. Standard list price takes effect December 1, 2026.
- Updated generated README, model catalog, price history, source watch, methodology and tests. Other model prices unchanged.

## 2026-11-10 — Claude Fable 5.2 and Muse Ember

- Added **Claude Fable 5.2**, released November 9, as **Closed**; no parameter count is officially disclosed. Official standard Claude API rate: **$8 input / $0.20 cache read / $40 output per million tokens**, combined **$48**. Recorded $10 (5-minute) / $16 (1-hour) cache-write rates and optional $16/$80 Fast serving prices as separate metadata, not leaderboard rate rows.
- **No temporary API promo price** has been created for Fable 5.2. Anthropic's one-week launch benefits are for eligible Claude subscriptions/usage allowances, not a lower per-token API rate.
- Added **Meta Muse Ember**, released November 9, as **Closed**, undisclosed parameters; official Meta Model API costs **$0.10 input / $0.004 cache read / $0.50 output**, combined **$0.60**, for up to 200K input tokens.
- Recorded **Muse Ember's >200K prompt tier**: $0.30 input / $0.012 cached input / $1.50 output per million tokens for the **entire request**, not just the overage; official 1M context and 512K max output.
- Refreshed sorted README table, model catalog, sources and price-history baseline. No existing prices or models were changed.

## 2026-11-05 — Add Tencent Hy4 (OpenRouter normal price)

- Added **Tencent Hy4** as one OpenRouter-hosted API record, ID `tencent/hy4`, **Closed** until the final-release weights are actually downloadable. Preview weights are not the same release.
- Ranked its **normal (undiscounted) OpenRouter list price**, with the plain model name `Hy4` — **$0.834 input / $0.042 cached input / $2.501 output**, combined **$3.335** per million tokens.
- OpenRouter currently advertises a **50% off** Tencent Cloud route ($0.417/$0.021/$1.251, input/cache/output). Mentioned the discount in Notes and structured metadata only; no separate Promo or Regular Price leaderboard row.
- Added Tencent Cloud's model specification (770B total / 49B active), API source, price history, source watch, and automated checks. All existing providers' prices remain untouched.

## 2026-10-30 — Mistral Large 4 public model and GPT-6.1 Terra

- Changed **Mistral Large 4** to **Open**: Mistral released official downloadable FP8 and NVFP4 files October 29. Updated parameters to **1.05T / 52B active** (49B core-active) and recorded the Mistral Ecosystem Open-Weight License v26.10.
- Updated Mistral Large 4's **official current standard rate**, not a temporary promo, to **$0.70 input / $0.07 cached / $2.10 output** per million tokens (previously $1.36/$0.14/$4.18). No extra sale/regular rows were created.
- Added **GPT-6.1 Terra** (October 26, **Closed**, undisclosed parameters). Official standard API: **$1 input / $0.05 cached / $5 output** per million tokens, with separate >272K context tiers and cache-write fees.
- Updated README, model catalog, price-history snapshot, source links and automated tests; other vendor prices unchanged.

## 2026-10-24 — Kimi K3.1 Pro and MiniMax M3.1 Flash

- Added **Kimi K3.1 Pro** and **Kimi K3.1 Pro Highspeed** ($2/$0.20/$10 and $4/$0.20/$20 input/cache read/output per million tokens). The Highspeed API uses the same model at 2–3× speed.
- Both Kimi K3.1 variants remain **Closed as of October 24**: Moonshot promises publicly downloadable weights by November 4, 2026; an upcoming release does not qualify as Open.
- K3.1 model scale is **2.8T total / 104B active** (MoE) with a 1M-token context, according to Moonshot's announcement.
- Added **MiniMax M3.1 Flash**, **Open**, with official downloadable weights available, 428B total / 23B active (MoE), and the MiniMax Community License.
- MiniMax M3.1 Flash official API rates are $0.15 input, $0.015 cached input, $0.60 output per million tokens. A temporary zero-price launch window through October 22 has expired and is not listed as the current rate.
- Added 3 new pricing records and preserved existing model prices and labels unchanged. Updated source watch, pricing history and test coverage.

## 2026-10-18 — Muse Spark Open, DeepSeek Flash 1017 and rate-label formatting

- Added **Muse Spark Open** as a separate **Open** model (816B total / 42B active, Muse Model License), released October 15. Its OpenRouter API is $1.25 input, $0.15 cache read and $4.25 output per 1M tokens.
- **Muse Spark 1.2 and hosted 1.3 remain Closed**: Meta says Spark Open shares the **base** with 1.3 but includes additional safety post-training. Do not conflate it with a byte-identical publicly released hosted checkpoint.
- Added **DeepSeek-V4.1-Flash-1017** (**Open**, published October 17) and updated the existing DeepSeek Flash peak/off-peak rows to the new revision; unchanged `deepseek-flash` API ID and token prices. Superseded September V4.1 weights remain listed in the model catalog.
- DeepSeek architecture continues to be reported as 552B backbone, with asymmetric 8B prefill / 16B decode; Hugging Face's 763B tensor inventory uses a different counting basis.
- Formatted every `— Promo` and `— Regular Price` label as `(Promo)` and `(Regular Price)`; retained the same price record IDs and numeric prices.
- DeepSeek's new Search and Fetch APIs cost $0.75 per 1,000 successful calls (from October 17 announcement); they are **not** token prices and are intentionally omitted from the model token-price table.

## 2026-10-14 — Add MiniMax M2.7 and M3

- Added MiniMax **M2.7 (230B / 10B)**, **M2.7 Highspeed (same model)**, and **M3 (428B / 23B)**. All three are **Open** and linked to official downloadable model files.
- Added four pay-as-you-go API rate rows: M2.7 $0.30/$0.06/$1.20, M3 Standard $0.30/$0.06/$1.20, M3 Priority $0.45/$0.09/$1.80, and M2.7 Highspeed $0.60/$0.06/$2.40 (input/cache read/output, USD per 1M tokens).
- M3's permanent 50% discount is recorded as the **actual billed rate**, not as a separate expiring promotional entry. The default ≤512K prompt tier is ranked; the >512K prices are stored in `context_tiers`.
- MiniMax M2.7 model files carry a **non-commercial license** requiring prior written authorization for commercial use. M3 has a **MiniMax Community License** with separate commercial-use conditions. `Open` denotes weight availability, not license permissiveness.
- Added the provider's official pricing page to the scheduled source watcher. No existing provider prices were changed.

## 2026-10-14 — Gemini 4 Argon and Muse Wonder

- Added Google **Gemini 4 Argon** (GA October 13): promo $2 input / $0.10 cached / $10 output through November 30; regular $4 / $0.20 / $20 beginning December 1. Google says caching is implicit only.
- Added Meta **Muse Wonder** (October 12): $4 input / $0.20 cached / $20 output, 1M context, model ID `muse-wonder-1.0`.
- Added **Muse Wonder Full** to the model catalog only; Meta makes it available via Muse Code subscription rather than a publicly priced per-token API.
- Both Wonder versions and Argon are **Closed**, with parameter counts undisclosed.
- Marked Gemini 3.5 Flash and 3.7 Flash deprecated as of October 8, with routing to 3.6 and 3.8 respectively. Removed historical 3.5 Flash rate from the active leaderboard; adjusted the 3.6/3.8 shared Flash rate rows. Changes are preserved in the local price-change history.
- Updated README to October 14, 2026; left unrelated model prices unchanged.

## 2026-10-08 — Kimi models, faster API tiers and README clarity

- Kimi K2.6 and Kimi K2.7 Code are **Open**, with official model files, 1T total / 32B active parameters, and Modified MIT licenses.
- Kimi K2.7 Code Highspeed is also **Open**, because Kimi confirms it uses the same open K2.7 Code model at higher serving speed and cost.
- Kimi K3 remains Open (2.8T total / 104B active).
- GLM-5-Turbo stays **Closed**: Z.AI describes training optimizations for agents; its weights have not been verified as the same released checkpoint as GLM-5.
- Rewrote the README introduction in plain language and moved **Last updated** to a clear heading above the table.
- No numeric API pricing changes.

## 2026-10-08 — Mistral Medium 3.5 openness correction

- Corrected Mistral Medium 3.5 from Closed to **Open**: Mistral publishes the matching `Mistral-Medium-3.5-128B` checkpoint. Architecture **dense 128B**; license **Modified MIT** (not standard MIT).
- Added the official model-card source to the parameter field; the API price is unchanged.

## 2026-10-08 — Openness audit and formatting cleanup

- Standardized the leaderboard to `Open / Closed` only, while retaining licensing and the evidence trail in the model catalog.
- Verified published Qwen counterparts: 3.5 Flash (35B/3B), 3.5 Plus (397B/17B), 3.6 Flash (35B/3B), 3.8 Flash (125B/6B core), and 3.8 Max (2.4T/95B). Marked 3.7 Flash/Plus, 3.6 Plus and 3.7 Max Closed pending an exact public checkpoint.
- Verified DeepSeek V4 Pro and V4.1 Flash public checkpoints; corrected V4.1 Flash to 552B with mode-dependent 8B–16B activation.
- Verified published GLM-5/5.1/5.2/5.3/5.3 Flash counterparts and corrected GLM-5-family backbone numbers; GLM-5 Turbo is a separate hosted SKU and is not assumed public.
- Added attributed **unverified Elon Musk X statements** as approximate Grok 4.5/4.6/4.7 parameter information; no fabricated active count.
- Replaced float display formatting so values like `$0.300000` become `$0.30`; added tests against regressions.
- Pricing amounts and special price tiers are otherwise unchanged.

## 2026-10-08 — Initial catalog

- Imported the previously assembled multi-provider text-model API pricing snapshot.
- Added Mistral Large 4 at its **regular published** price only, without a separate temporary launch promo row.
- Added Claude Haiku 5.5 short-prompt pricing and its distinct long-prompt notes.
- Reflected Claude Sonnet 5.5 lower cache-read rate; retained Sonnet 5 as a separate record.
- Added per-model weight availability, licenses (where known), parameter disclosures and source URLs.
- Included strict validation, deterministic README generation, local price-change history, tests, and scheduled source-page checks.

Entries imported from the prior comparison have not all been independently reverified on this date; source links and per-record review flags allow stepwise correction.
