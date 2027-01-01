# Pharmaceutical Industry Deep Research Appendix

Applies to innovative drugs, biotechnology, mature pharma, generics, biosimilars and companies centered on drug development and commercialization. Devices, hospitals and CRO/CDMO can borrow parts of the framework, but order, utilization and regulatory metrics must be adjusted separately. If the company also has large consumer health or device businesses, split by segment first, then apply this appendix to the drug part.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Pharmaceutical value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings and event mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **Break down the assets before discussing the company**. A pharma company's value is the sum of a set of assets, not one revenue curve. First split into marketed products, filed assets, Phase III/II/I, preclinical, partnered rights and platform technology.
- Record for every asset: indication, region, mechanism, stage, ownership share, milestones, patent/exclusivity period and the timing of the next catalyst.
- Distinguish innovative drugs, mature pharma, generics and biosimilars. Their drivers, gross margin structure, patent risk and valuation methods are completely different.
- **Probability of success must be explicit**. Any pipeline valuation must state the stage base rate used, the asset-specific adjustment and the reason for it; it must not be set from management's wording.
- The priority for reading clinical data is always: primary endpoint > secondary endpoints > subgroups > exploratory analysis. The order cannot be reversed.
- The patent cliff (LOE) is not a risk note; it is a certain event that must enter the terminal value.

## 2. Sources and fairness mechanism

### Source priority

1. **Regulatory approval and review documents**: for the US use FDA Drugs@FDA, the Orange Book (small-molecule patents and exclusivity), the Purple Book (biologics), Advisory Committee materials, review memos and labels; elsewhere use the original texts of local regulators such as EMA, NMPA/CDE and PMDA.
2. **Clinical trial registration and results**: ClinicalTrials.gov, EU CTR and local registries. **Registration information is submitted by the sponsor and does not mean a regulator has verified efficacy.**
3. **Peer-reviewed papers and original conference abstracts**: original abstracts and presentations at ASCO, ESMO, AHA, ADA and so on, ahead of press releases.
4. **Company filings and presentations**: 10-K/10-Q/20-F, investor presentations, milestone disclosure.
5. **Specialist databases and media**: only as a supplement and for leads; must be traced back to the original source.

### Fairness mechanism

- **Separate submission, acceptance and approval**: submission ≠ acceptance ≠ approval. Treating submission or acceptance as approval is the most common factual error.
- **Absolute effect first**: efficacy must be written as an absolute effect (such as months of median PFS gained, absolute risk reduction), not only a relative effect (HR, RRR). Relative improvement on a low baseline seriously exaggerates clinical meaning.
- **Cross-trial comparison must be marked as not comparable**: different populations, different endpoints, standard of care from different eras; single-arm trials cannot be compared directly.
- **Write counter-evidence first**: for example, "this asset will become standard of care" must be tied to head-to-head data, guideline updates or the readout timing of competing assets, not only to KOL opinion.
- **Correlated failure**: the failures of several assets with the same mechanism or indication are **not independent events**. Portfolio probability cannot be a simple product.
- **Avoid survivorship bias**: base rates must come from complete stage-transition statistics, not only from successes.

## 3. Pharmaceutical value-driver tree

The intrinsic value of a pharma company can be split into:

```text
Enterprise value =
  Σ (marketed product DCF)
  + Σ (pipeline asset rNPV = peak sales × probability of success × discounting to launch date)
  + platform/partnership value (counted only when repeatedly validated)
  + net cash (after burn to the next value inflection)
  − revenue drop from the patent cliff
  − fixed cost of R&D and commercialization
  − dilution from future funding
```

Sales drivers of a single asset:

```text
sales = treatable patients × diagnosis rate × label-eligible share × penetration
       × duration/adherence × net price × ownership share
```

The report answers at least:

- Which few products does revenue concentrate in? When is the LOE of the largest product?
- How many pipeline assets could materially change the company's value? When is their next readout?
- Can cash last to the next value inflection? If not, how large is the dilution?
- What patient penetration does the peak sales assumption imply? Is it aggressive or conservative against what similar drugs actually achieved?
- Does the net price assumption consider gross-to-net, reimbursement negotiation and post-launch price erosion?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Research use | Common traps |
|---|---|---|---|
| Peak sales | Highest annual sales in the product life cycle | Core input to asset valuation | Often systematically overestimated; compare with what similar drugs achieved |
| PoS (probability of success) | Stage-transition probability | Risk adjustment in rNPV | Must not be adjusted for management confidence; use stage base rates |
| Conversion at each patient funnel layer | Epidemiology → diagnosis → label → penetration | Basis of the sales forecast | Overestimating each layer by 20% overstates the final result several times |
| Penetration | Treated patients / treatable patients | Degree of commercialization | Compare with the post-launch curves of similar drugs |
| Gross-to-net | Net price / list price | Real price realization | US rebates, 340B and Medicaid discounts can reach 50%+ of list price |
| Annual net price change | Net price year over year | Pricing environment | A higher list price may come with a lower net price |
| TRx / NRx | Total prescriptions / new prescriptions | Leading indicator of demand | Channel stocking makes shipments run ahead of real prescriptions |
| Adherence / persistence | Share of patients staying on treatment | Value of the treatment course | Adherence varies enormously among chronic disease drugs |
| LOE date | Patent/exclusivity expiry | Timing of the revenue cliff | Separate compound patents, formulation patents and data exclusivity |
| Type of exclusivity | NCE/Orphan/BLA exclusivity | Strength of protection | Generic erosion speed is completely different for biologics and small molecules |
| Erosion curve | Path of revenue decline after LOE | Terminal value assumption | Small molecules can fall 80%+ in the first year; biosimilar erosion is slower |
| Cash runway | Cash / quarterly net burn | Funding risk | Deduct milestone payments and debt maturities |
| R&D expense / project | Project budget by stage | Expense forecast | **Cannot be extrapolated as a share of revenue** |
| Enrollment speed | Actual vs planned enrollment | Trial execution risk | Delay is often an early sign of competition or design problems |
| Milestones and revenue share | Partnership terms | Ownership of economics | Separate received, conditional and theoretical maximum |
| Gross margin | Product gross margin | Production economics | COGS for biologics and cell therapy is well above small molecules |

The 8 metrics that must be disclosed first: product revenue mix and concentration, LOE date of each asset, peak sales assumptions and basis, probability of success and the source of the base rate, assumptions at each patient funnel layer, gross-to-net, cash runway, timing of the next catalyst.

## 5. Financial model structure

### Revenue model

Model marketed/pre-launch products through the patient funnel, splitting at least:

1. **Epidemiology**: prevalence, incidence, definition of the treatable population.
2. **Line of therapy**: first/second/later line, with different population sizes.
3. **Competitive landscape**: current standard of care, competing assets in development and their readout dates.
4. **Label scope**: approved indications, population restrictions, boxed warnings.
5. **Channel and reimbursement**: coverage, formulary status, prior authorization hurdles.
6. **Gross-to-net**: for the US consider rebates, 340B/Medicaid, Part D redesign, IRA negotiation and channel fees; for other markets consider reimbursement negotiation, volume-based procurement and price linkage.
7. **Dose/duration and discontinuation**: length of treatment, adherence, discontinuation rate.
8. **Capacity and regional rights**: own commercialization vs partnership share.

For innovative biotech models also split: cash runway, R&D project budgets, milestone receipts and payments, and funding dilution.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- The forecast must extend beyond the LOE of the main products and give the erosion curve explicitly.
- **R&D expense cannot simply be extrapolated as a share of revenue**; build it bottom-up from trial stage, number of trials and budget per trial.

### Pipeline and clinical probability model

| Dimension | Must check | Common misjudgment |
|---|---|---|
| Clinical design | Randomization/blinding/control, sample size, inclusion/exclusion criteria, primary/secondary endpoints, statistical plan | Replacing a failed primary endpoint with secondary or exploratory endpoints |
| Efficacy | Absolute effect, relative effect, confidence interval, data maturity, subgroup consistency | Looking only at the p-value, not clinical meaning or multiplicity correction |
| Safety | AE/SAE, discontinuation rate, deaths, dose dependence, length of follow-up | Small samples and short follow-up underestimate rare and delayed risks |
| Comparability | Standard of care, competing pipeline, population differences across trials | Directly comparing single-arm trials with different populations and endpoints |
| Execution | Enrollment speed, number of sites, protocol amendments, endpoint changes, data cutoff | Delay and endpoint changes may be risk signals |
| Regulation | Accelerated approval, confirmatory trial requirements, CMC, label scope | Treating submission or acceptance as approval |
| Intellectual property | Compound/formulation/use patents, data exclusivity, patent challenges | Looking only at the longest patent and ignoring expiry of the core patent |

**The probability adjustment must be listed explicitly: stage base rate + asset-specific adjustment + evidence for the adjustment.** The probability of success must not be set high directly because of management's wording.

### Limits on steady-state assumptions

- The peak sales assumption must be compared with what drugs of the same indication and mechanism actually achieved; exceeding the baseline requires a structural reason.
- If a competing asset reads out stronger, the label is narrower and reimbursement is restricted, you cannot also give high penetration, a high net price and a long life cycle.
- The terminal value of mature pharma must explicitly include the revenue level after the patent cliff; pre-cliff profit must not be used in perpetuity.
- Platform value is counted only when supported by **repeated validation, third-party deal consideration or independent assets**; avoid giving every early project a positive value.

## 6. Valuation methods

### Mandatory

1. **Asset-by-asset rNPV**: model peak sales, launch date, gross margin, further selling/R&D investment, patent life, probability of success and discount rate **asset by asset**, not as one package.
2. **Marketed product DCF**: model by product/indication/region, explicitly including LOE and the erosion curve.
3. **SOTP**: for mature pharma, add marketed product DCF + pipeline rNPV + net cash.
4. **Reverse valuation**: answer how many successful assets and what combination of peak sales and probability of success the current price needs. **The patent cliff must enter the terminal value explicitly.**

### Optional

- **Normalized P/E / P/FCF**: usable for mature pharma, but you must state whether the denominator already excludes products about to lose exclusivity.
- **Transaction comparables**: M&A consideration (upfront + milestones) can calibrate pipeline assets to the market, but separate upfront from contingent consideration.
- **Platform valuation**: use only when there are several validated assets or major partnership consideration.

Net cash treatment: deduct cash burn to the next value inflection, debt, milestones payable and leases; reflect dilution from future funding with probabilities or scenarios, and do not assume zero dilution.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- Stage: preclinical/early biotech, late-stage biotech, early commercialization, mature pharma.
- Therapeutic area: success rates, pricing and competitive intensity differ enormously among oncology, immunology, neurology, metabolic and rare diseases.
- Modality: small molecule, antibody, ADC, cell/gene therapy, vaccine, oligonucleotide; COGS and barriers differ.
- Revenue structure: dependence on one product vs diversified products.
- LOE exposure: share of revenue losing exclusivity in the next 5 years.

Exclusions must be explained: if a company looks like a peer but its stage, modality or LOE exposure clearly differs, it should not be forced into the same multiple table.

## 7. Focus in earnings and event mode

Besides regular results, **clinical readouts, regulatory decisions, label expansion, patent litigation and reimbursement pricing all enter deep event mode**.

Build the change bridge "old assumption → new evidence → probability of success/launch date/peak sales → rNPV".

| Module | Must-ask questions |
|---|---|
| Surprise | Where do product revenue, R&D expense, EPS and guidance differ from consensus? |
| Product volume/price | Does growth come from prescription volume, net price, channel stocking or new indications? |
| Gross-to-net | Did net price realization worsen? Did rebates or payer mix change? |
| Prescription trend | Do TRx/NRx and shipments diverge? How much did channel inventory change? |
| Clinical progress | Are trial enrollment, data cutoff and readout dates on plan? Any protocol amendments? |
| Regulatory events | Review dates, AdCom conclusions, label scope, confirmatory trial requirements? |
| Competition | Does a competing readout change this product's market position and peak assumption? |
| Cash | Does the runway cover the next key readout? Is funding needed? |
| Partnership income | Is milestone recognition one-off or sustainable? What is the revenue share? |
| Call | Did the wording on launch progress, reimbursement access, competition and pricing weaken? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade clinical readouts, regulatory decisions, LOE or pricing policy? |

After the call you must **separate real end demand from channel stocking**: divergence between shipments and prescriptions is the most common source of misreading.

Remove market and peer performance from the price reaction after results: if the company rises 9% but the biotech index rises 5% the same day, the company-specific reaction is about +4%.

## 8. Moat and competitive judgment

The core of a pharma moat is **exclusivity**, but exclusivity has a time limit. Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Strength of intellectual property | Long core compound patent life; formulation/use patents form a combined defense | Only secondary patents; the core patent is near expiry or challenged |
| Data and regulatory exclusivity | Biologic exclusivity, orphan drug exclusivity, pediatric extension | Exclusivity is ending; generics/biosimilars already filed |
| Clinical differentiation | Head-to-head superiority data, or first-line guideline recommendation | Only non-inferiority, or relies on a subgroup story |
| Manufacturing complexity | Process barriers in biologics and cell therapy make copying hard | Small molecule with a public synthesis route |
| Commercial network | Specialist prescriber network, KOL relationships, reimbursement access ability | Relies on partners to commercialize; no own channel |
| Indication expansion | The same molecule keeps winning new indications, extending its life cycle | A single indication; expansion trials failed |
| Platform repeatability | The platform has produced several assets that reached late stage | A strong platform story but only one validated asset |

A qualitative moat must be cross-checked with financial evidence: if "strong patent protection" is claimed while generics are approved or the core patent expires within 3 years, the cliff must be reflected in the terminal value.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- The primary endpoint was missed, but the story is retold with secondary or exploratory endpoints.
- Only relative improvement (HR, RRR) is disclosed, avoiding absolute effect and confidence intervals.
- A subgroup result drives the whole story, and that subgroup was not pre-specified.
- A competing trial reads out stronger, but the company does not update its peak sales assumption.
- Channel revenue recognized before approval, or shipments well ahead of prescriptions.
- Vague patent/exclusivity statements that do not separate compound patents from secondary patents.
- Cash is not enough to reach the next key readout, but management does not mention a funding plan.
- The "platform" story keeps expanding with no new asset reaching late stage.
- Key evidence comes from related-party studies or low-impact journals.
- Safety signals are buried in supplementary material or not mentioned in the press release.
- Trial endpoints or the statistical plan were changed around data unblinding.

### Disconfirming-evidence checklist

Every pharma report lists at least 3 evidence thresholds that could overturn the main conclusion:

- The primary endpoint of a key trial misses statistical significance, or the effect size is below the threshold of clinical meaning.
- Safety events (SAE, discontinuation rate, deaths) exceed a threshold or the control arm.
- Enrollment is well behind plan, pushing the readout back by more than a set period.
- Regulators require an additional confirmatory trial or sharply restrict the label.
- The annual net price decline exceeds a threshold, or reimbursement negotiation is worse than expected.
- Cash runway does not cover the next readout, forcing funding at a low price.

### Common misjudgments

- **Systematically overestimating peak sales**: being 20% optimistic at each patient funnel layer overstates the final result several times.
- Treating submission or acceptance as approval, and accelerated approval as certain success.
- Ignoring gross-to-net and deriving revenue from list price (in the US the result may be twice the real figure).
- Treating shipments as real demand and ignoring channel stocking.
- Setting the probability of success from management confidence instead of stage base rates.
- Treating the success of several same-mechanism assets as independent events and underestimating correlation risk.
- Ignoring the patent cliff and using pre-cliff profit in perpetuity.
- Treating a platform story as value and giving every early project a positive value.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, a pharma report must add the following tables or paragraphs:

### Asset / pipeline map

| Asset | Indication | Stage | Ownership | Next catalyst and date | LOE / exclusivity | Peak sales assumption | PoS |
|---|---|---|---|---|---|---:|---:|

### Clinical evidence table

| Trial | Design | Primary endpoint | Absolute effect | Confidence interval | Safety signals | Comparability notes |
|---|---|---|---|---|---|---|

### Patient-to-sales funnel

| Layer | Assumed value | Basis | Historical value of similar drugs |
|---|---:|---|---:|
| Treatable patients | | | |
| Diagnosis rate | | | |
| Label-eligible share | | | |
| Penetration | | | |
| Duration/adherence | | | |
| Net price (after gross-to-net) | | | |

### Patent and exclusivity timeline

| Product | Current revenue | Compound patent expiry | Data exclusivity expiry | Expected erosion curve | Effect on terminal value |
|---|---:|---|---|---|---|

### Asset-by-asset rNPV / SOTP table

| Asset | Peak sales | PoS | Launch year | Discount rate | rNPV | Share of total value |
|---|---:|---:|---:|---:|---:|---:|

### Required conclusion sentences

- "My view: what this company's current valuation depends on most is not its marketed products, but whether asset X can be approved in year Y with probability Z% and reach peak sales of N."
- "The combination of successful assets and peak sales implied by the current price is ...; compared with what similar drugs actually achieved, this implied requirement is reasonable/aggressive/conservative."
- "If any core metric among efficacy / safety / enrollment / regulation / net price / funding triggers the following thresholds, I will lower my long-term assumptions: ..."
