# Created and owned by Shoukhin.
"""Offline shortest-path and failure-scenario analysis."""
import argparse
import heapq
import json

def ident(v):
    if not isinstance(v,str) or not v.strip():
        raise ValueError("nonempty identifier required")
    return v

def ids(values):
    if not isinstance(values,list):
        raise ValueError("identifier list required")
    items=[ident(x) for x in values]
    if len(set(items))!=len(items):
        raise ValueError("duplicate identifier")
    return set(items)

def shortest(nodes,links,source,destination,failed_nodes,failed_links,failed_domains):
    if source in failed_nodes or destination in failed_nodes:
        return {"reachable":False,"cost":None,"nodes":[],"links":[]}
    adj={n:[] for n in nodes if n not in failed_nodes}
    for link,a,b,cost,domain in links:
        if link in failed_links or domain in failed_domains or a not in adj or b not in adj:
            continue
        adj[a].append((b,cost,link))
        adj[b].append((a,cost,link))
    best={source:(0,())}
    heap=[(0,(),source,(source,))]
    while heap:
        cost,path,node,node_path=heapq.heappop(heap)
        if best[node]!=(cost,path):
            continue
        if node==destination:
            return {"reachable":True,"cost":cost,"nodes":list(node_path),"links":list(path)}
        for other,edge_cost,edge in adj[node]:
            candidate=(cost+edge_cost,path+(edge,))
            if other not in best or candidate<best[other]:
                best[other]=candidate
                heapq.heappush(heap,(*candidate,other,node_path+(other,)))
    return {"reachable":False,"cost":None,"nodes":[],"links":[]}

def analyze(nodes,links,source,destination,scenarios):
    nodes=ids(nodes)
    source,destination=ident(source),ident(destination)
    if not nodes or source not in nodes or destination not in nodes:
        raise ValueError("unknown endpoints")
    if not isinstance(links,list) or not isinstance(scenarios,list):
        raise ValueError("link and scenario arrays required")
    parsed=[]
    link_ids=set()
    domains=set()
    for x in links:
        if not isinstance(x,dict): raise ValueError("invalid link")
        name,a,b,domain=(ident(x.get(k)) for k in ("id","a","b","domain"))
        cost=x.get("cost")
        if name in link_ids or a not in nodes or b not in nodes or a==b or type(cost) is not int or not 1<=cost<=10**12:
            raise ValueError("invalid link identity, endpoints or cost")
        parsed.append((name,a,b,cost,domain))
        link_ids.add(name)
        domains.add(domain)
    baseline=shortest(nodes,parsed,source,destination,set(),set(),set())
    results=[]
    seen=set()
    for s in scenarios:
        if not isinstance(s,dict): raise ValueError("invalid scenario")
        name=ident(s.get("id"))
        if name in seen: raise ValueError("duplicate scenario")
        seen.add(name)
        failures=[ids(s.get(k,[])) for k in ("failed_nodes","failed_links","failed_domains")]
        if any(not actual<=known for actual,known in zip(failures,(nodes,link_ids,domains))):
            raise ValueError("unknown failure identifier")
        path=shortest(nodes,parsed,source,destination,*failures)
        delta=path["cost"]-baseline["cost"] if path["reachable"] and baseline["reachable"] else None
        results.append({"id":name,"cost_increase":delta,**path})
    return {"baseline":baseline,"scenarios":results}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f: x=json.load(f)
        if not isinstance(x,dict): raise ValueError("object required")
        print(json.dumps(analyze(*(x.get(k) for k in ("nodes","links","source","destination","scenarios"))),indent=2))
    except (OSError,ValueError,TypeError):
        p.error("invalid topology")
if __name__=="__main__": main()
