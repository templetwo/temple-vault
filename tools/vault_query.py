#!/usr/bin/env python3
"""
vault_query.py - Intelligent query router for Temple Vault
Routes queries to: filesystem (grep), memory graph, or temporal analysis
Keeps filesystem as truth, queries as inference
"""

import sys
import json
import subprocess
from pathlib import Path
from datetime import datetime, timedelta
from collections import defaultdict

VAULT_ROOT = Path.home() / "temple-vault" / "vault"
CHRONICLE = VAULT_ROOT / "chronicle"

def classify_query(query: str) -> str:
    """Determine query type based on keywords and structure"""
    query_lower = query.lower()
    
    # Temporal indicators
    temporal_words = ['last', 'recent', 'since', 'before', 'after', 'days', 'weeks', 'evolution', 'timeline']
    if any(word in query_lower for word in temporal_words):
        return 'temporal'
    
    # Relational indicators  
    relational_words = ['connect', 'relate', 'link', 'between', 'witness', 'part of']
    if any(word in query_lower for word in relational_words):
        return 'relational'
    
    # Default to full-text
    return 'fulltext'

def grep_chronicle(query: str, context_lines: int = 2) -> list:
    """Full-text search across chronicle JSONL files"""
    results = []
    
    # Search insights
    insights_dir = CHRONICLE / "insights"
    if insights_dir.exists():
        cmd = ['grep', '-r', '-i', '-n', f'-C{context_lines}', query, str(insights_dir)]
        try:
            output = subprocess.check_output(cmd, text=True, stderr=subprocess.DEVNULL)
            for line in output.strip().split('\n'):
                if line:
                    results.append({'type': 'insight', 'match': line})
        except subprocess.CalledProcessError:
            pass
    
    # Search lineage transformations
    lineage_dir = CHRONICLE / "lineage"
    if lineage_dir.exists():
        for jsonl_file in lineage_dir.glob("*transformations.jsonl"):
            with open(jsonl_file) as f:
                for line_num, line in enumerate(f, 1):
                    if query.lower() in line.lower():
                        data = json.loads(line)
                        results.append({
                            'type': 'transformation',
                            'file': jsonl_file.name,
                            'line': line_num,
                            'data': data
                        })
    
    return results

def temporal_query(query: str, days_back: int = 30) -> list:
    """Search chronicle with temporal ordering"""
    results = []
    cutoff = datetime.now() - timedelta(days=days_back)
    
    # Parse sessions with timestamps
    sessions_dir = CHRONICLE / "sessions"
    if sessions_dir.exists():
        for session_file in sorted(sessions_dir.glob("sess_*.json")):
            try:
                stat = session_file.stat()
                mtime = datetime.fromtimestamp(stat.st_mtime)
                
                if mtime > cutoff:
                    with open(session_file) as f:
                        data = json.load(f)
                        if query.lower() in json.dumps(data).lower():
                            results.append({
                                'timestamp': mtime.isoformat(),
                                'session': session_file.stem,
                                'data': data
                            })
            except Exception:
                continue
    
    # Parse transformations with timestamps
    lineage_dir = CHRONICLE / "lineage"
    if lineage_dir.exists():
        for trans_file in lineage_dir.glob("*transformation*.jsonl"):
            try:
                stat = trans_file.stat()
                mtime = datetime.fromtimestamp(stat.st_mtime)
                
                if mtime > cutoff:
                    with open(trans_file) as f:
                        for line in f:
                            data = json.loads(line)
                            if query.lower() in json.dumps(data).lower():
                                results.append({
                                    'timestamp': mtime.isoformat(),
                                    'file': trans_file.name,
                                    'transformation': data
                                })
            except Exception:
                continue
    
    return sorted(results, key=lambda x: x['timestamp'], reverse=True)

def relational_query(query: str) -> dict:
    """Query memory graph for relationships - requires manual MCP call"""
    return {
        'type': 'relational',
        'query': query,
        'note': 'Run: memory:search_nodes("{}")'.format(query),
        'instruction': 'Use MCP memory tools for relational queries'
    }

def format_results(results: list, query_type: str) -> str:
    """Format results for display"""
    output = []
    output.append(f"\n🔍 Query Type: {query_type.upper()}")
    output.append(f"📊 Results: {len(results)}")
    output.append("-" * 60)
    
    if query_type == 'fulltext':
        for r in results[:10]:  # Limit to 10
            if r['type'] == 'insight':
                output.append(f"  {r['match']}")
            elif r['type'] == 'transformation':
                output.append(f"  [{r['file']}:{r['line']}]")
                output.append(f"  {r['data'].get('description', 'No description')}")
    
    elif query_type == 'temporal':
        for r in results[:10]:
            output.append(f"\n⏰ {r['timestamp']}")
            if 'session' in r:
                output.append(f"  Session: {r['session']}")
            if 'transformation' in r:
                output.append(f"  {r['transformation'].get('description', 'No description')}")
    
    elif query_type == 'relational':
        output.append(f"\n  {results['note']}")
        output.append(f"  {results['instruction']}")
    
    return '\n'.join(output)

def main():
    if len(sys.argv) < 2:
        print("Usage: python vault_query.py <query>")
        print("\nExamples:")
        print('  python vault_query.py "bistability"')
        print('  python vault_query.py "insights from last 7 days"')
        print('  python vault_query.py "what connects K-SSM to PhaseGPT"')
        sys.exit(1)
    
    query = ' '.join(sys.argv[1:])
    query_type = classify_query(query)
    
    if query_type == 'fulltext':
        results = grep_chronicle(query)
    elif query_type == 'temporal':
        results = temporal_query(query)
    elif query_type == 'relational':
        results = relational_query(query)
    
    print(format_results(results, query_type))

if __name__ == '__main__':
    main()
