import os

ENTRY = """Cloud Milk Donuts, Salted Honey Glaze (makes 10)
Tangzhong: whisk 25g bread flour + 125g milk; cook, stirring, to 65C/149F, thick as pudding. Cool 10 min.
Dough: 325g bread flour, 50g sugar, 6g instant yeast, 5g salt, 1 egg (50g), 90g milk at 35C, plus tangzhong. Mix, rest 15 min. Knead 8 min, work in 45g soft butter in 3 additions, knead 6-8 min until a piece stretches windowpane-thin without tearing.
Cover, proof 60-75 min at 24-26C until doubled; a poke dent springs back slowly.
Roll 1.5cm thick on floured board; cut 8cm rounds, 3cm holes. Rest scraps 10 min, reroll once. Proof on floured parchment 35-45 min, puffy and light.
Heat 1.5L oil to 175C/347F (a scrap floats, bubbles gently). Fry 2-3 at a time, 60-75 sec per side, oil at 170-180C, until deep golden with a pale ring. Drain 2 min.
Glaze: whisk 180g icing sugar, 60g honey, 30g warm milk, 15g melted butter, 2g salt, 1 tsp vanilla, pourable. Dip warm tops, set 10 min. Pillowy, milky, salty-sweet.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
