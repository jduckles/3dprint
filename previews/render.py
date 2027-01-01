#!/usr/bin/env python3
"""Render a wireframe preview PNG from a binary STL.

Usage:
    python3 render.py input.stl output.png [--elev 24] [--azim -55]

Dependencies: numpy, matplotlib.
Previews are committed to the repo as static images, so the site itself
needs no JavaScript and works offline.
"""

import argparse
import struct

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Line3DCollection

LINE_COLOR = "#3c6b4a"  # matches --accent on the site


def read_binary_stl(path):
    with open(path, "rb") as f:
        data = f.read()
    if len(data) < 84:
        raise ValueError("file too small to be an STL")
    (count,) = struct.unpack("<I", data[80:84])
    if len(data) < 84 + count * 50:
        raise ValueError("truncated binary STL")
    raw = np.frombuffer(data, dtype=np.uint8, offset=84, count=count * 50)
    raw = raw.reshape(count, 50)
    # 12 bytes normal, then 3 vertices of float32, then 2 attribute bytes
    verts = raw[:, 12:48].copy().view("<f4").reshape(count, 3, 3)
    return verts.astype(np.float64)


def unique_edges(tris):
    edges = set()
    for t in tris:
        for a, b in ((0, 1), (1, 2), (2, 0)):
            p = tuple(np.round(t[a], 3))
            q = tuple(np.round(t[b], 3))
            edges.add((p, q) if p <= q else (q, p))
    return np.array([[list(p), list(q)] for p, q in edges])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("stl")
    ap.add_argument("png")
    ap.add_argument("--elev", type=float, default=24.0)
    ap.add_argument("--azim", type=float, default=-55.0)
    args = ap.parse_args()

    tris = read_binary_stl(args.stl)
    segs = unique_edges(tris)
    print(f"{args.stl}: {len(tris)} triangles, {len(segs)} unique edges")

    fig = plt.figure(figsize=(5, 3.75), dpi=200)
    ax = fig.add_subplot(111, projection="3d")
    ax.add_collection3d(
        Line3DCollection(segs, colors=LINE_COLOR, linewidths=0.25, alpha=0.6)
    )

    pts = tris.reshape(-1, 3)
    center = (pts.min(axis=0) + pts.max(axis=0)) / 2
    radius = (pts.max(axis=0) - pts.min(axis=0)).max() / 2 * 1.06
    ax.set_xlim(center[0] - radius, center[0] + radius)
    ax.set_ylim(center[1] - radius, center[1] + radius)
    ax.set_zlim(center[2] - radius, center[2] + radius)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=args.elev, azim=args.azim)
    ax.axis("off")

    fig.savefig(args.png, transparent=True, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)
    print(f"wrote {args.png}")


if __name__ == "__main__":
    main()