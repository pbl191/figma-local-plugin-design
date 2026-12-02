"""Bundle editable SVGs and local raster assets into a Figma plugin entry."""

import argparse
import base64
import json
from pathlib import Path
from xml.etree import ElementTree


def read_asset(path):
    suffix = path.suffix.lower()
    if suffix == ".svg":
        svg = path.read_text(encoding="utf-8-sig")
        root = ElementTree.fromstring(svg)
        if root.tag.split("}")[-1] != "svg":
            raise ValueError(f"Expected an SVG document: {path}")
        return {"svg": svg}

    signatures = {
        ".png": ("image/png", b"\x89PNG\r\n\x1a\n"),
        ".jpg": ("image/jpeg", b"\xff\xd8\xff"),
        ".jpeg": ("image/jpeg", b"\xff\xd8\xff"),
    }
    if suffix not in signatures:
        raise ValueError(f"Unsupported asset format: {path}. Use SVG, PNG, or JPEG.")
    mime, signature = signatures[suffix]
    data = path.read_bytes()
    if not data.startswith(signature):
        raise ValueError(f"Asset header does not match {mime}: {path}")
    return {"mime": mime, "base64": base64.b64encode(data).decode("ascii")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path, help="Plugin JavaScript source")
    parser.add_argument("--output", required=True, type=Path, help="Generated JavaScript entry")
    parser.add_argument("--asset", action="append", default=[], metavar="KEY=PATH", help="Local asset to bundle, repeatable")
    args = parser.parse_args()

    try:
        output = args.output.resolve()
        if output == args.source.resolve():
            raise ValueError("Output must be separate from the plugin source.")
        source = args.source.read_text(encoding="utf-8-sig")
        assets = {}
        for entry in args.asset:
            key, separator, location = entry.partition("=")
            if not separator or not key.strip() or not location:
                raise ValueError(f"Expected KEY=PATH: {entry}")
            if key in assets:
                raise ValueError(f"Duplicate asset key: {key}")
            path = Path(location)
            if output == path.resolve():
                raise ValueError(f"Output must be separate from the asset: {path}")
            assets[key] = read_asset(path)

        payload = json.dumps(assets, separators=(",", ":"))
        entry = "const LOCAL_DESIGN_ASSETS = Object.freeze(JSON.parse(" + json.dumps(payload) + "));\n"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(entry + source, encoding="utf-8")
    except (OSError, ValueError, ElementTree.ParseError) as error:
        parser.error(str(error))

    print(f"Bundled {len(assets)} assets into {output}")


if __name__ == "__main__":
    main()
