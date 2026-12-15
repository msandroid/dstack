#!/usr/bin/env python3
"""Game-asset sanity report for GLB/OBJ/FBX-converted meshes (CPU only).
usage: python mesh_report.py a.glb [b.glb ...] > report.json
Requires: trimesh, numpy, pillow."""
import sys, json
import numpy as np, trimesh

def report(path):
    scene = trimesh.load(path, force='scene')
    meshes = [g for g in scene.geometry.values() if isinstance(g, trimesh.Trimesh)]
    m = trimesh.util.concatenate(meshes)
    edges = m.edges_sorted
    uniq, counts = np.unique(edges, axis=0, return_counts=True)
    tex = []
    for g in meshes:
        mat = getattr(g.visual, 'material', None)
        for attr in ('baseColorTexture', 'metallicRoughnessTexture', 'normalTexture', 'image'):
            im = getattr(mat, attr, None) if mat is not None else None
            if im is not None and hasattr(im, 'size'):
                tex.append({'slot': attr, 'size': list(im.size)})
    ext = m.bounds[1] - m.bounds[0]
    z = m.vertices[:, 2] if ext[2] < ext[1] else m.vertices[:, 1]
    low = z.min(); flat = float((z < low + 0.01 * (z.max() - low)).mean())
    return {
        'file': path, 'triangles': int(len(m.faces)), 'vertices': int(len(m.vertices)),
        'watertight': bool(m.is_watertight), 'boundary_edges': int((counts == 1).sum()),
        'nonmanifold_edges': int((counts > 2).sum()), 'has_uv': bool(getattr(m.visual, 'uv', None) is not None),
        'textures': tex, 'extent': [round(float(e), 4) for e in ext], 'bottom_vertex_ratio': round(flat, 4),
    }

if __name__ == '__main__':
    out = []
    for p in sys.argv[1:]:
        try: out.append(report(p))
        except Exception as e: out.append({'file': p, 'error': repr(e)})
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1); print()
    sys.exit(1 if any('error' in r for r in out) else 0)
