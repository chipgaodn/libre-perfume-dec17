import os

ENTRY = """Libre, Kitchen Edition - one 30g bottle (original inspired-by blend)

Top: lavender oil 1.2g, mandarin oil 0.6g, blackcurrant bud absolute 0.2g, petitgrain oil 0.3g.
Heart: lavender oil 0.6g (second dose), orange blossom absolute 0.5g, jasmine absolute 0.4g.
Base: white musk 0.3g, vanilla oleoresin 0.5g, cedarwood oil 0.4g, ambergris accord (ambroxan) 0.2g.
Perfumer's alcohol 24.8g, to 30g total.

1. On a kitchen scale, weigh alcohol into a clean glass jar; stir in base, then heart, then top. Shake 30 seconds.
2. Seal and macerate 14 days in a dark, cool cupboard, shaking gently daily.
3. Chill 2 hours, coffee-filter into a spray bottle, rest 48 hours before first wear.

Patch test: dab a drop inside your elbow, wait 24 hours, stop if it itches; never spray broken skin.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
