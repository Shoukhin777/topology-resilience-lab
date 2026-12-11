# topology-resilience-lab

Created and owned by Shoukhin.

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
