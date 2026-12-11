# topology-resilience-lab

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Compare shortest network paths before and after hypothetical link, node or failure-domain outages.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Undirected weighted topology and failure scenarios |
| Output | Baseline and scenario reachability and paths |
| Limits | No capacity, routing convergence, or real connectivity validation. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py topology.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#GraphAlgorithms #NetworkPlanning #NetworkTopology #Python #Resilience #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Compare shortest network paths under modeled link, node and failure-domain outages.

## Usage (Python 3.10+)

```sh
python tool.py topology.json
python -m unittest -v
```

Example JSON input:

```json
{
  "nodes": [
    "edge",
    "relay-a",
    "relay-b",
    "core"
  ],
  "links": [
    {
      "id": "a",
      "a": "edge",
      "b": "relay-a",
      "cost": 1,
      "domain": "zone-a"
    },
    {
      "id": "b",
      "a": "relay-a",
      "b": "core",
      "cost": 1,
      "domain": "zone-a"
    },
    {
      "id": "c",
      "a": "edge",
      "b": "relay-b",
      "cost": 2,
      "domain": "zone-b"
    },
    {
      "id": "d",
      "a": "relay-b",
      "b": "core",
      "cost": 2,
      "domain": "zone-b"
    }
  ],
  "source": "edge",
  "destination": "core",
  "scenarios": [
    {
      "id": "zone-a-down",
      "failed_domains": [
        "zone-a"
      ]
    }
  ]
}
```

Models an undirected multigraph with positive integer link costs. A deterministic Dijkstra search returns one minimum-cost path, with ties resolved by the lexicographic order of link IDs along the path. A baseline and explicit node/link/domain failure scenarios are evaluated independently. Domains apply to links, not nodes. This is a planning model: no capacity constraints, routing policy, convergence behavior, real connectivity or independence of failure domains are proven. No network operations are performed. Input names and topology can be sensitive; use synthetic examples publicly.

## License
MIT. See LICENSE.
