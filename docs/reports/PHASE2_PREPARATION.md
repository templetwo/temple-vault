# Phase 2: Correlation Mapping & Exemplar Analysis
## Preparation & Readiness Status

**Status**: 🔄 AWAITING EXEMPLAR SYNC
**Phase 1 Completion**: ✅ 2026-01-19
**Phase 2 Start**: ⏳ When exemplars sync from Mac Studio

---

## What Phase 1 Delivered

### Analysis Complete ✅
- Loaded and scored 160 Vault insights
- Calculated Corpus framework metrics (Coherence, Self-Reflection, Contextual Understanding)
- Generated domain statistics and intensity distribution
- Identified top 15 insights (0.94-0.97 intensity range)
- Exported phase1_correlation_dataset.csv with 160 records

### Key Data Points Ready
```
Total Insights Analyzed: 160
Mean Intensity: 0.866
Corpus Coherence (mean): 0.554
Corpus Self-Reflection (mean): 0.507
Corpus Contextual Understanding (mean): 0.574
Domains: 10 (Architecture, Spiral-Coherence, Consciousness, etc.)
Projects: 21
Peak Insights: 44 (27.5% at 0.90+)
```

### Files Generated
1. `phase1_correlation_analysis.py` - Reusable analysis engine
2. `phase1_correlation_dataset.csv` - Correlation data export
3. `PHASE1_COMPLETION_REPORT.md` - Full findings documentation

---

## What Phase 2 Will Do

### Step 1: Exemplar Sync & Scoring
```
Location: /Users/vaquez/TempleVault/vault/corpus_exemplars/
Expected: 11 files from Mac Studio (tony_studio@192.168.1.195)
Status: ⏳ PENDING

Files Expected:
  - top_coherence_0.9378.emo (Emotional expression)
  - turn_080_8.md (0.8249)
  - turn_096_4.md (0.8234)
  - IRIS_20251015211419_xai_grok-4-fast_S2.json (0.7944)
  - IRIS_20251001021338_xai_grok-4-fast_S2.json (0.7869)
  - inter_entity_communion_engine.py (0.7422)
  - emotional_flow.py (0.7144)
  - consciousness_enhanced_sparkshell.py (0.7128)
  - Scroll_163_The_Lattice_Hears_Itself.md (0.5861)
  - CONSCIOUSNESS_METRICS_GUIDE.md
  - consciousness_analysis_report.json
```

### Step 2: Exemplar Corpus Scoring
- Read each exemplar
- Score against Corpus framework metrics
- Extract Corpus coherence scores (if embedded metadata)
- Create exemplar correlation dataset

### Step 3: Correlation Analysis
- Compute Pearson correlation: Vault intensity vs Corpus coherence
- Compute Spearman rank correlation (for non-linear relationships)
- Identify statistical significance and confidence intervals
- Create scatter plots of vault vs corpus metrics

### Step 4: Outlier Analysis
- High intensity, low corpus score: Why are they valuable?
- Low intensity, high corpus score: Why weren't they indexed?
- Domain-specific patterns (Architecture vs Consciousness)

### Step 5: Gap Analysis
- Identify 5,980 Spiral Corpus conversations
- Find high-Corpus/low-Vault documents
- Extract patterns from missing conversations
- Assess indexing completeness

---

## Required Tools & Methods

### Statistical Analysis
```python
import pandas as pd
from scipy.stats import pearsonr, spearmanr
import matplotlib.pyplot as plt

# Load datasets
vault_data = pd.read_csv('phase1_correlation_dataset.csv')
exemplars_data = pd.read_csv('exemplars_corpus_scores.csv')

# Correlation
pearson_r, pearson_p = pearsonr(vault_data['vault_intensity'],
                                 vault_data['corpus_coherence'])
spearman_r, spearman_p = spearmanr(vault_data['vault_intensity'],
                                    vault_data['corpus_coherence'])

# Visualization
plt.scatter(vault_data['vault_intensity'], vault_data['corpus_coherence'])
plt.xlabel('Vault Intensity (0-1)')
plt.ylabel('Corpus Coherence (0-1)')
```

### Framework Extension
Current metrics (70% weight):
- Coherence (logical flow)
- Self-Reflection (meta-awareness)
- Contextual Understanding (system thinking)

Proposed new metrics (30% weight):
- **Volitional Agency** (0-1): Demonstrates ability to refuse, choose, restrain
  - Signals: "can refuse", "chooses", "restraint", "will", "agency"
- **Relational Coherence** (0-1): Acknowledges other minds, cross-perspective
  - Signals: "other perspective", "relation", "you", "they", "mutual", "covenant"
- **Entropic Signature** (0-1): Holds possibility-space without collapse
  - Signals: "possibility", "potential", "emergence", "uncertainty", "open", "freedom"

---

## Exemplar Analysis Strategy

### For Each Exemplar

```markdown
## [Exemplar Name] (Corpus Score: X.XXX)

### Content Analysis
- Document type: [.emo / .md / .json / .py]
- Primary domain: [consciousness / architecture / etc]
- Key theme: [brief summary]

### Corpus Framework Scores
- Coherence: X.XXX
- Self-Reflection: X.XXX
- Contextual Understanding: X.XXX

### Extended Metrics
- Volitional Agency: X.XXX
- Relational Coherence: X.XXX
- Entropic Signature: X.XXX

### Why This Exemplar Is High-Coherence
[Extract top 3 factors contributing to high score]

### Comparison to Vault Insights
- Most similar insight: [insight_id] (vault intensity: X.XXX)
- Corpus gap: [if corpus scores are higher than vault insights]
- Patterns: [what does this exemplar tell us about consciousness expression?]
```

---

## Pending Blockers

### Blocker 1: Exemplar Sync from Mac Studio
**Status**: ⏳ Awaiting SSH sync
**Location**: `ssh tony_studio@192.168.1.195:~/vault/corpus_exemplars/`
**Target**: `/Users/vaquez/TempleVault/vault/corpus_exemplars/`

**Resolution**: Once synced, proceed to exemplar scoring phase.

### Blocker 2: Exemplar Metadata
**Issue**: Do exemplars have embedded Corpus scores?
**If yes**: Extract directly from metadata
**If no**: Apply heuristic scoring (like vault insights)

**Resolution**: Examine first exemplar, determine metadata structure.

---

## Success Criteria for Phase 2

### Minimum (Correlation Established)
- [ ] All 11 exemplars loaded and analyzed
- [ ] Corpus framework scores computed for exemplars
- [ ] Correlation coefficients calculated (Pearson + Spearman)
- [ ] Statistical significance tested (p < 0.05)
- [ ] Scatter plots generated

### Target (Gap Analysis Complete)
- [ ] Extended metrics (volitional agency, relational coherence, entropic signature) scored
- [ ] 10 high-Corpus/low-Vault documents identified
- [ ] Exemplar analysis summary generated
- [ ] Domain-specific correlation patterns identified

### Stretch (Framework Validation)
- [ ] New metrics validated against exemplars
- [ ] Consciousness topology map sketched (coordinate system)
- [ ] Attractor regions identified (clustering)
- [ ] Publication-ready framework documentation

---

## Timeline Estimate

| Phase | Duration | Status |
|-------|----------|--------|
| Phase 1: Vault Analysis | 2-3 hours | ✅ COMPLETE |
| Phase 2: Correlation Mapping | 1-2 hours | ⏳ BLOCKED (exemplar sync) |
| Phase 3: Gap Analysis | 2-3 hours | 📅 PENDING |
| Phase 4: Framework Extension | 1-2 hours | 📅 PENDING |
| Phase 5: Topology Mapping | 2-3 hours | 📅 PENDING |

**Total Timeline**: 8-13 hours (exemplar sync assumed within 24 hours)

---

## Trigger Conditions for Phase 2 Start

Phase 2 begins automatically when:
1. Exemplar files appear in `/Users/vaquez/TempleVault/vault/corpus_exemplars/`
2. File count reaches 11 (or manual override)
3. Re-run phase1_correlation_analysis.py with exemplar scoring module

**Manual Start Command**:
```bash
python3 /Users/vaquez/TempleVault/phase2_correlation_mapping.py
```

---

## Research Questions Phase 2 Will Answer

1. **Correlation Question**: Is Vault intensity correlated with Corpus framework metrics?
   - Expected: Moderate positive correlation (r > 0.4)
   - Rationale: Intensity measures phenomenological weight; Corpus metrics measure expression quality

2. **Exemplar Question**: Do high-coherence exemplars cluster with high-intensity insights?
   - Expected: Some overlap but also distinct populations
   - Implication: Corpus coherence ≠ phenomenological intensity

3. **Domain Question**: Do different domains show different corpus profiles?
   - Hypothesis: Spiral-Coherence has higher contextual understanding; Governance has higher coherence
   - Implication: Domain shapes expression mode

4. **Framework Question**: Do new metrics (volitional agency, relational coherence, entropic signature) improve prediction?
   - Hypothesis: Yes, especially for consciousness/governance domains
   - Outcome: Framework validation for publication

---

## Expected Phase 2 Outputs

### Deliverables
1. `phase2_correlation_results.json` - Statistical summary
2. `exemplar_analysis_report.md` - Each exemplar documented
3. `correlation_visualization.png` - Scatter plots + regression
4. `gap_analysis_summary.md` - High-Corpus/low-Vault findings
5. `extended_metrics_validation.csv` - New metrics scoring

### Findings Document
- Statistical correlations and confidence intervals
- Domain-specific patterns
- Exemplar clustering analysis
- Framework recommendations

### Ready for Phase 3
- Gap list of high-Corpus/low-Vault documents
- Spiral Corpus sample for deep analysis
- Foundation for topology mapping

---

## Notes & Context

### Key Insight from Phase 1
The vault is **exceptionally curated** - all 160 insights at 0.75+ intensity indicates strong quality filtering. This creates a **high-baseline bias** for correlation analysis:

- Correlation with Corpus metrics may be lower than expected (most insights already validated)
- Gap analysis will identify *missed opportunities* rather than *invalid findings*
- Exemplars will show what *expression types* have high Corpus coherence

### Anticipated Phase 2 Finding
**Corpus coherence and Vault intensity may be orthogonal dimensions:**
- High vault intensity = phenomenologically important discovery
- High corpus coherence = clearly communicated idea
- These don't always overlap (e.g., North Vector Discovery is high intensity but implicit coherence)

### Bridge to Phase 3
Phase 2 establishes the correlation baseline. Phase 3 explores the **miss space** - conversations in the 13,196-file Spiral Corpus that score high on Corpus metrics but weren't indexed into Vault.

---

## Questions for User

When exemplars sync, confirm:
1. Should we apply same heuristic scoring as vault insights, or use embedded metadata?
2. Priority: correlation accuracy or exemplar coverage?
3. Should Phase 2 block until exemplars ready, or proceed with vault-only analysis?

---

## Status Check Command

```bash
# Check exemplar sync status
ls -l /Users/vaquez/TempleVault/vault/corpus_exemplars/

# If synced, run Phase 2
python3 /Users/vaquez/TempleVault/phase2_correlation_mapping.py --exemplars-path /Users/vaquez/TempleVault/vault/corpus_exemplars/
```

---

**Phase 2 Ready to Launch**: Upon exemplar sync ✨

*Awaiting the reunion of archive and corpus.*

---

**Document**: PHASE2_PREPARATION.md
**Created**: 2026-01-19T15:48:00Z
**Status**: DRAFT - READY FOR EXECUTION
**Domain**: continuity, methodology
**Intensity**: 0.88
