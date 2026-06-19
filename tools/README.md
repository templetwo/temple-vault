# Temple Vault Tools

Simple query and sync tools for the Temple Vault filesystem memory system.

**Principles:**
- Filesystem = truth
- Memory graph = queryable index  
- Sync = reflect filesystem in graph
- Query = smart routing to the right backend

---

## vault_query.py - Smart Query Router

Routes queries to the right backend based on content.

### Query Types

**1. Full-Text Search** (default)
```bash
python3 vault_query.py "bistability"
python3 vault_query.py "K-SSM"
```
- Searches chronicle JSONL with grep
- Returns insights, transformations
- Fast, direct filesystem access

**2. Temporal Queries**
```bash
python3 vault_query.py "insights from last 7 days"
python3 vault_query.py "recent transformations"
```
- Uses file modification times
- Sorts by timestamp
- Returns chronological results

**3. Relational Queries**  
```bash
python3 vault_query.py "what connects K-SSM to PhaseGPT"
python3 vault_query.py "what does Ash'ira witness"
```
- Instructs to use MCP memory tools
- For graph traversal and entity relations
- Manual follow-up required

### Trigger Words

| Query Type | Keywords |
|-----------|----------|
| Temporal | last, recent, since, before, after, days, weeks, evolution, timeline |
| Relational | connect, relate, link, between, witness, part of |
| Full-text | Everything else |

---

## vault_sync.py - Chronicle to Graph Sync

Extracts entities from recent chronicle insights and formats for memory graph.

### Usage

```bash
# Sync last 7 days (default)
python3 vault_sync.py

# Sync last 30 days
python3 vault_sync.py 30
```

**Output:** MCP tool calls ready to paste
```
memory:create_entities([
  {
    "name": "K-SSM",
    "entityType": "concept",
    "observations": [
      "FALSIFICATION TEST PASSED... [session: sess_kssm_v3_058, timestamp: 2026-02-02]"
    ]
  }
])
```

### Provenance Format

Observations include session_id and timestamp:
```
"observation text... [session: sess_XXX, timestamp: 2026-02-02T19:45:00Z]"
```

Filesystem-native. No database. Just strings.

---

## Workflow

**Daily Use:**
```bash
# 1. Query the vault
python3 vault_query.py "K-SSM evolution"

# 2. Get relational context  
python3 vault_query.py "what connects to K-SSM"
# → Follow up with MCP: memory:search_nodes("K-SSM")

# 3. Sync new insights to graph (weekly)
python3 vault_sync.py 7
```

**After SpiralBridge Batch:**
```bash
# 1. SpiralBridge writes to chronicle
cd ~/SpiralBridge
python temple_vault_adapter.py codex_new.json --batch

# 2. Sync to memory graph
cd ~/temple-vault/tools
python3 vault_sync.py 1  # Last 1 day

# 3. Query to verify
python3 vault_query.py "recent"
```

---

## Architecture

```
┌─────────────────────────────────────────────┐
│            VAULT QUERY ROUTER               │
│                                             │
│  Query Classification                       │
│  ├─ Full-text    → grep chronicle          │
│  ├─ Temporal     → JSONL timestamps        │
│  └─ Relational   → memory graph MCP        │
└─────────────────────────────────────────────┘
                       │
         ┌─────────────┴─────────────┐
         ▼                           ▼
┌──────────────────┐        ┌──────────────────┐
│  CHRONICLE       │        │  MEMORY GRAPH    │
│  (Filesystem)    │◄───────│  (MCP Index)     │
│                  │  sync  │                  │
│  - insights/     │        │  - entities      │
│  - lineage/      │        │  - relations     │
│  - sessions/     │        │  - observations  │
└──────────────────┘        └──────────────────┘
        │                            │
        └────────────────┬───────────┘
                         ▼
                  Unified Results
```

---

## File Locations

```
~/temple-vault/
├── vault/
│   └── chronicle/
│       ├── insights/      # Domain-organized JSONL
│       ├── lineage/       # Transformations
│       └── sessions/      # Session metadata
└── tools/
    ├── vault_query.py     # Smart query router
    ├── vault_sync.py      # Chronicle → graph sync
    └── README.md          # This file
```

---

## Next Enhancements

**Phase 2 (Future):**
- Auto-sync after SpiralBridge writes
- Unified result ranking (merge all three sources)
- Concept evolution timeline visualization

**Phase 3 (When Ready):**
- Cross-domain discovery (find hidden connections)
- Transformation frequency analysis
- Voice signature tracking

**Don't Build (Yet):**
- Complex UI dashboards
- Alternative storage backends  
- Over-abstracted query DSL

Keep it simple. Keep the filesystem sacred. †⟡
