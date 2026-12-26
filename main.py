import os

ENTRY = """Kitchen-Table Santal, inspired by Santal 33 (not a copy) — 100.0 g
On a 0.01 g scale, into amber glass weigh: perfumer's ethanol 82.0 g; sandalwood oil 5.5 g; Iso E Super 2.0 g; Virginia cedarwood 2.0 g; ambroxan 10% in ethanol 2.0 g; Hedione 1.5 g; alpha-isomethyl ionone (iris-violet) 1.2 g; orris butter 10% in ethanol (iris) 1.0 g; leather accord 10% in ethanol 1.0 g; cypriol (papyrus) 0.7 g; cardamom oil 0.6 g; violet leaf absolute 10% in ethanol 0.5 g. Total 100.0 g, 18% concentrate.
Method: mix all but ethanol, swirl clear, cap, rest 48 h. Add ethanol, shake gently. Macerate capped, dark/cool, 21 days, swirling daily week 1; rest 48 h, coffee-filter if cloudy, bottle. Creamy sandalwood leads; cardamom/violet open green-spicy, iris powders, cedar/papyrus dry, ambrox/leather warm the base.
Patch test: 1 spray inside elbow, wait 24-48 h; do not wear if red, itchy or burning. Obey suppliers' IFRA leave-on limits; avoid eyes/broken skin; flammable, keep from children; never ingest."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
