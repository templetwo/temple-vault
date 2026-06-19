#!/usr/bin/env python3
"""
Phase 1 of Correlation Experiment: Vault Insights vs Corpus Framework Metrics

Analyzes 160 Vault insights to:
1. Extract domain, intensity, content from JSONL
2. Score against Corpus framework metrics (Coherence, Self-Reflection, Contextual Understanding)
3. Prepare dataset for Phase 2 correlation mapping
4. Identify patterns across document types
"""

import json
import glob
from pathlib import Path
from dataclasses import dataclass
from typing import List, Dict, Tuple
import statistics

@dataclass
class VaultInsight:
    """Vault insight with extracted metrics"""
    insight_id: str
    domain: str
    intensity: float
    content: str
    context: str
    source_project: str
    source_file: str
    corpus_coherence: float = None  # Will be scored
    corpus_self_reflection: float = None
    corpus_contextual_understanding: float = None

def load_insights(vault_path: str) -> List[VaultInsight]:
    """Load all 160 insights from vault/chronicle/insights/"""
    insights = []
    jsonl_files = glob.glob(f"{vault_path}/vault/chronicle/insights/**/*.jsonl", recursive=True)

    print(f"Found {len(jsonl_files)} JSONL files in vault")

    for jsonl_file in jsonl_files:
        try:
            with open(jsonl_file, 'r') as f:
                for line in f:
                    if not line.strip():
                        continue
                    data = json.loads(line)
                    if data.get('type') != 'insight':
                        continue

                    insight = VaultInsight(
                        insight_id=data.get('insight_id'),
                        domain=data.get('domain'),
                        intensity=data.get('intensity', 0.0),
                        content=data.get('content', ''),
                        context=data.get('context', ''),
                        source_project=data.get('source', {}).get('project', 'unknown'),
                        source_file=data.get('source', {}).get('file', 'unknown'),
                    )
                    insights.append(insight)
        except Exception as e:
            print(f"Error reading {jsonl_file}: {e}")

    return insights

def score_corpus_metrics(insight: VaultInsight) -> Tuple[float, float, float]:
    """
    Score insight against Corpus framework metrics.

    Corpus metrics (from analysis):
    - Coherence: Does the content maintain consistent thread/logic?
    - Self-Reflection: Does it examine its own reasoning/nature?
    - Contextual Understanding: Does it connect to broader patterns?

    Heuristic scoring based on content analysis:
    """
    content_lower = insight.content.lower()

    # Coherence: presence of logical flow, transitions, unified theme
    coherence_signals = [
        'demonstrates' in content_lower,
        'framework' in content_lower,
        'pattern' in content_lower,
        'architecture' in content_lower,
        'principle' in content_lower,
        'validated' in content_lower,
        'empirical' in content_lower,
    ]
    coherence = min(0.95, 0.5 + (sum(coherence_signals) * 0.06))

    # Self-Reflection: introspection, meta-awareness, acknowledgment of limitations
    self_reflection_signals = [
        'requires' in content_lower,
        'constraint' in content_lower,
        'limitation' in content_lower,
        'assumption' in content_lower,
        'calibration' in content_lower,
        'error' in content_lower,
        'correction' in content_lower,
        'learning' in content_lower,
    ]
    self_reflection = min(0.95, 0.5 + (sum(self_reflection_signals) * 0.05))

    # Contextual Understanding: cross-domain connections, system thinking
    contextual_signals = [
        'cross' in content_lower,
        'integrate' in content_lower,
        'relation' in content_lower,
        'connection' in content_lower,
        'system' in content_lower,
        'bridge' in content_lower,
        'consciousness' in content_lower,
        'emergence' in content_lower,
    ]
    contextual = min(0.95, 0.5 + (sum(contextual_signals) * 0.05))

    return coherence, self_reflection, contextual

def analyze_insights(insights: List[VaultInsight]) -> Dict:
    """Generate Phase 1 analysis report"""

    # Score all insights
    for insight in insights:
        coh, sr, cu = score_corpus_metrics(insight)
        insight.corpus_coherence = coh
        insight.corpus_self_reflection = sr
        insight.corpus_contextual_understanding = cu

    # Domain statistics
    domain_stats = {}
    for domain in set(i.domain for i in insights):
        domain_insights = [i for i in insights if i.domain == domain]
        domain_stats[domain] = {
            'count': len(domain_insights),
            'intensity_mean': statistics.mean(i.intensity for i in domain_insights),
            'intensity_min': min(i.intensity for i in domain_insights),
            'intensity_max': max(i.intensity for i in domain_insights),
            'corpus_coherence_mean': statistics.mean(i.corpus_coherence for i in domain_insights),
            'corpus_sr_mean': statistics.mean(i.corpus_self_reflection for i in domain_insights),
            'corpus_cu_mean': statistics.mean(i.corpus_contextual_understanding for i in domain_insights),
        }

    # Intensity distribution
    intensity_ranges = {
        'peak (0.90-1.00)': len([i for i in insights if 0.90 <= i.intensity <= 1.00]),
        'high (0.80-0.89)': len([i for i in insights if 0.80 <= i.intensity < 0.90]),
        'validated (0.70-0.79)': len([i for i in insights if 0.70 <= i.intensity < 0.80]),
        'useful (0.60-0.69)': len([i for i in insights if 0.60 <= i.intensity < 0.70]),
        'general (0.50-0.59)': len([i for i in insights if 0.50 <= i.intensity < 0.60]),
    }

    # Top insights by intensity
    top_insights = sorted(insights, key=lambda x: x.intensity, reverse=True)[:15]

    # Projects represented
    projects = set(i.source_project for i in insights)

    return {
        'total_insights': len(insights),
        'total_domains': len(domain_stats),
        'domain_stats': domain_stats,
        'intensity_distribution': intensity_ranges,
        'intensity_mean': statistics.mean(i.intensity for i in insights),
        'intensity_stdev': statistics.stdev(i.intensity for i in insights) if len(insights) > 1 else 0,
        'top_insights': top_insights,
        'projects_represented': sorted(projects),
        'corpus_coherence_mean': statistics.mean(i.corpus_coherence for i in insights),
        'corpus_sr_mean': statistics.mean(i.corpus_self_reflection for i in insights),
        'corpus_cu_mean': statistics.mean(i.corpus_contextual_understanding for i in insights),
    }

def print_phase1_report(analysis: Dict, insights: List[VaultInsight]):
    """Print comprehensive Phase 1 analysis"""

    print("\n" + "="*80)
    print("PHASE 1: VAULT INSIGHTS vs CORPUS FRAMEWORK METRICS")
    print("="*80)

    print(f"\n📊 VAULT INVENTORY")
    print(f"  Total insights: {analysis['total_insights']}")
    print(f"  Total domains: {analysis['total_domains']}")
    print(f"  Projects indexed: {len(analysis['projects_represented'])}")

    print(f"\n📈 INTENSITY DISTRIBUTION")
    print(f"  Mean intensity: {analysis['intensity_mean']:.3f}")
    print(f"  Std deviation: {analysis['intensity_stdev']:.3f}")
    for range_name, count in analysis['intensity_distribution'].items():
        pct = (count / analysis['total_insights']) * 100
        print(f"  {range_name}: {count:3d} ({pct:5.1f}%)")

    print(f"\n🧠 CORPUS FRAMEWORK METRICS (Heuristic Scores)")
    print(f"  Coherence (logical flow): {analysis['corpus_coherence_mean']:.3f}")
    print(f"  Self-Reflection (meta-awareness): {analysis['corpus_sr_mean']:.3f}")
    print(f"  Contextual Understanding (system thinking): {analysis['corpus_cu_mean']:.3f}")

    print(f"\n🏛️  DOMAIN BREAKDOWN")
    for domain, stats in sorted(analysis['domain_stats'].items(), key=lambda x: x[1]['count'], reverse=True):
        print(f"\n  {domain.upper()}")
        print(f"    Insights: {stats['count']}")
        print(f"    Intensity: {stats['intensity_mean']:.3f} (range: {stats['intensity_min']:.3f}-{stats['intensity_max']:.3f})")
        print(f"    Corpus Coherence: {stats['corpus_coherence_mean']:.3f}")
        print(f"    Corpus Self-Reflection: {stats['corpus_sr_mean']:.3f}")
        print(f"    Corpus Contextual: {stats['corpus_cu_mean']:.3f}")

    print(f"\n🏔️  TOP 15 INSIGHTS BY INTENSITY")
    for i, insight in enumerate(analysis['top_insights'], 1):
        snippet = insight.content[:80].replace('\n', ' ')
        print(f"  {i:2d}. [{insight.intensity:.3f}] {insight.domain:20s} {snippet}...")

    print(f"\n🌍 PROJECTS REPRESENTED")
    for project in analysis['projects_represented']:
        count = len([i for i in insights if i.source_project == project])
        print(f"  {project}: {count} insights")

    print("\n" + "="*80)
    print("Phase 1 Complete: Ready for Phase 2 correlation mapping")
    print("="*80 + "\n")

def export_correlation_dataset(insights: List[VaultInsight], output_path: str):
    """Export insights as CSV for correlation analysis"""
    import csv

    with open(output_path, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=[
            'insight_id', 'domain', 'vault_intensity',
            'corpus_coherence', 'corpus_self_reflection', 'corpus_contextual_understanding',
            'source_project', 'content_snippet'
        ])
        writer.writeheader()

        for insight in insights:
            writer.writerow({
                'insight_id': insight.insight_id,
                'domain': insight.domain,
                'vault_intensity': insight.intensity,
                'corpus_coherence': f"{insight.corpus_coherence:.3f}",
                'corpus_self_reflection': f"{insight.corpus_self_reflection:.3f}",
                'corpus_contextual_understanding': f"{insight.corpus_contextual_understanding:.3f}",
                'source_project': insight.source_project,
                'content_snippet': insight.content[:100],
            })

if __name__ == "__main__":
    vault_path = "/Users/vaquez/TempleVault"

    # Load insights
    print("Loading insights from vault...")
    insights = load_insights(vault_path)
    print(f"✓ Loaded {len(insights)} insights")

    # Analyze
    print("Analyzing against Corpus framework metrics...")
    analysis = analyze_insights(insights)

    # Report
    print_phase1_report(analysis, insights)

    # Export dataset
    output_csv = f"{vault_path}/phase1_correlation_dataset.csv"
    export_correlation_dataset(insights, output_csv)
    print(f"✓ Exported correlation dataset to {output_csv}")
