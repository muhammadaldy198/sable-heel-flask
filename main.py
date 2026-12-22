import os

ENTRY = """Stiletto at Midnight: one 50g bottle, 18% eau de parfum, heart loudest.
Use skin-safe fragrance oils. Obey each supplier limit.
Heart: tuberose oil 2g, jasmine sambac oil 2g.
Middle: coffee oil 1g, cacao oil 1g.
Base: almond oil 1g, tonka bean oil 1g, vanilla oil 1g.
Carrier: perfumer's alcohol 41g. Total: 9g oils + 41g alcohol = 50g.
1. Put a clean glass bottle on a kitchen scale. Tare to zero.
2. Add base oils first, then middle oils, then heart oils.
3. Swirl one minute. Rest the concentrate sealed and dark for 48 hours.
4. Add alcohol slowly. Cap and shake gently for 30 seconds.
5. Cure 28 days in a cool dark cupboard. Shake weekly.
6. Test on paper day 7 and day 14. If coffee shouts, cure one more week. Never add raw oil late.
7. Filter into a spray bottle. Label name and date.
Patch test: spray the inner arm once. Wait 24 hours. If skin turns red or itches, wash it off; do not wear it. Keep away from eyes, flame, and children. Never spray broken skin."""


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    folder = os.path.dirname(out)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
