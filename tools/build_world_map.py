"""Generate a compact offline SVG world map from Natural Earth 110m GeoJSON.

Source: https://github.com/holtzy/D3-graph-gallery/blob/master/DATA/world.geojson
(derived from Natural Earth public-domain data). The generated world.js contains
pre-projected SVG paths in a 1000x500 equirectangular viewBox so the dashboard
needs no network access or mapping library at runtime.
"""

import json
import urllib.request
from pathlib import Path

URL = "https://raw.githubusercontent.com/holtzy/D3-graph-gallery/master/DATA/world.geojson"
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "world.js"


def project(lon, lat):
    return ((lon + 180) / 360 * 1000, (90 - lat) / 180 * 500)


def ring_to_path(ring):
    if len(ring) < 4:
        return ""
    pts = [project(lon, lat) for lon, lat in ring]
    parts = [f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"]
    parts.extend(f"L{x:.1f},{y:.1f}" for x, y in pts[1:])
    parts.append("Z")
    return "".join(parts)


def feature_to_path(geom):
    polygons = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    paths = []
    for polygon in polygons:
        for ring in polygon:
            p = ring_to_path(ring)
            if p:
                paths.append(p)
    return " ".join(paths)


def main():
    with urllib.request.urlopen(URL, timeout=60) as response:
        geo = json.load(response)
    features = []
    for feature in geo["features"]:
        d = feature_to_path(feature["geometry"])
        if d:
            features.append({"name": feature["properties"].get("name", ""), "d": d})
    payload = json.dumps(features, separators=(",", ":"), ensure_ascii=True)
    OUT.write_text(
        "// Pre-projected Natural Earth 110m country outlines (equirectangular, 1000x500).\n"
        "// Source: public-domain Natural Earth data via holtzy/D3-graph-gallery.\n"
        "const WORLD_COUNTRIES = " + payload + ";\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(features)} country paths to {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
