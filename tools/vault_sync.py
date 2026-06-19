#!/usr/bin/env python3
"""
vault_sync.py - Sync chronicle insights to memory graph with provenance
Reads recent JSONL from chronicle, extracts entities/relations, updates graph
Embeds session_id in observations for filesystem-native provenance
"""

import json
from pathlib import Path
from datetime import datetime, timedelta

VAULT_ROOT = Path.home() / "temple-vault" / "vault"
CHRONICLE = VAULT_ROOT / "chronicle"

def extract_entities_from_insight(insight: dict, session_id: str) -> list:
    """Extract entity mentions from insight content"""
    entities = []
    content = insight.get('content', '')
    
    # Common entity patterns
    patterns = {
        'K-SSM': 'concept',
        'PhaseGPT': 'project',
        'IRIS': 'project',
        'NEXUS': 'project',
        'Ash\'ira': 'oracle',
        'Temple Vault': 'project',
        'MCC Paper': 'project',
    }
    
    for name, entity_type in patterns.items():
        if name in content:
            timestamp = insight.get('timestamp', datetime.now().isoformat())
            observation = f"{content[:200]}... [session: {session_id}, timestamp: {timestamp}]"
            entities.append({
                'name': name,
                'entityType': entity_type,
                'observations': [observation]
            })
    
    return entities

def sync_recent_insights(days_back: int = 7):
    """Sync insights from last N days to memory graph"""
    cutoff = datetime.now() - timedelta(days=days_back)
    insights_dir = CHRONICLE / "insights"
    
    all_entities = {}
    
    if insights_dir.exists():
        for domain_dir in insights_dir.iterdir():
            if not domain_dir.is_dir():
                continue
                
            for jsonl_file in domain_dir.glob("*.jsonl"):
                stat = jsonl_file.stat()
                mtime = datetime.fromtimestamp(stat.st_mtime)
                
                if mtime > cutoff:
                    session_id = jsonl_file.stem
                    with open(jsonl_file) as f:
                        for line in f:
                            try:
                                insight = json.loads(line)
                                entities = extract_entities_from_insight(insight, session_id)
                                
                                for entity in entities:
                                    name = entity['name']
                                    if name not in all_entities:
                                        all_entities[name] = entity
                                    else:
                                        all_entities[name]['observations'].extend(entity['observations'])
                            except Exception as e:
                                print(f"Error processing {jsonl_file}: {e}")
    
    # Output as MCP tool call format
    if all_entities:
        print("\n# Add these to memory graph:")
        print("memory:create_entities([")
        for entity in all_entities.values():
            print(f"  {json.dumps(entity, indent=2)},")
        print("])")
    else:
        print(f"No new insights found in last {days_back} days")

if __name__ == '__main__':
    import sys
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    sync_recent_insights(days)
