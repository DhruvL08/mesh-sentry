"""Check triangle meshes for holes and inconsistent winding."""

import json
import sys
from pathlib import Path


def run(vertices, faces):
    from collections import defaultdict
    edges = defaultdict(list)
    seen, rejected = set(), []
    for i,face in enumerate(faces):
        if len(face)!=3 or any(j<0 or j>=len(vertices) for j in face):
            raise ValueError(f"Invalid triangle {i}")
        key = tuple(sorted(face))
        a,b,c = [vertices[j] for j in face]
        u,v = [[x-y for x,y in zip(p,a)] for p in (b,c)]
        if key in seen or all(u[j]*v[j-1]==u[j-1]*v[j] for j in range(3)):
            rejected.append(i)
            continue
        seen.add(key)
        for x,y in zip(face,face[1:]+face[:1]):
            edges[tuple(sorted((x,y)))].append(x<y)
    return dict(rejected=rejected, boundary=[k for k,v in edges.items() if len(v)==1],
                nonmanifold=[k for k,v in edges.items() if len(v)>2],
                flipped_pairs=[k for k,v in edges.items() if len(v)==2 and v[0]==v[1]])


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("example.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(run(**data), indent=2, allow_nan=False))
