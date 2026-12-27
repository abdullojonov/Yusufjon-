#!/usr/bin/env python3
"""Inject a short.json into the engine and write a ready-to-open HTML file.

Usage: python build.py short.json [out.html]
"""
import json, pathlib, sys

here = pathlib.Path(__file__).resolve().parent
engine = (here.parent / "assets" / "engine.html").read_text(encoding="utf-8")
src = pathlib.Path(sys.argv[1])
data = json.loads(src.read_text(encoding="utf-8"))
out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_suffix(".html")

start = engine.index("/*__SHORT_DATA__*/")
end = engine.index("};", start) + 2  # end of the demo object
payload = "/*__SHORT_DATA__*/ " + json.dumps(data, ensure_ascii=False, indent=1) + ";"
out.write_text(engine[:start] + payload + engine[end:], encoding="utf-8")
print(out)
