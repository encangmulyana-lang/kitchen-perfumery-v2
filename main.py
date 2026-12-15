import os

ENTRY = """Sweet Iris Kitchen Perfume (10 g, inspired by La Vie Est Belle's public notes)
Weigh into a clean glass vial (0.1 g scale):
Top: blackcurrant oil 0.2 g, pear oil 0.2 g
Heart: iris oil 0.3 g, jasmine oil 0.3 g, orange blossom oil 0.2 g
Base: praline oil 0.3 g, vanilla oil 0.2 g, patchouli oil 0.1 g, tonka bean oil 0.2 g
Carrier: perfumer's alcohol 8.0 g
Mix: add base oils first, then heart, then top; swirl 30 seconds. Pour in alcohol, cap, shake gently 1 minute.
Macerate: rest in a dark cupboard 14 days, shaking daily; the praline-vanilla base rounds out, the iris softens. Strain if cloudy, bottle, label with date.
Patch test: dab a drop on your inner elbow, wait 24 hours, and do not wear it if redness or itching appears."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
