"""Velvet Roast: a precise vanilla-coffee room scent."""
import os

RECIPE = """Velvet Roast room scent (one 100 ml spray bottle)
Toast 18 g whole coffee beans in a dry pan 3 minutes until glossy; crack coarsely.
Simmer in 220 ml water with 1 split vanilla pod (3 g), 2 g cinnamon bark and
1 strip orange peel (4 g) at 70 C for 25 minutes, lid ajar. Rest 2 hours.
Strain through cloth, add 30 ml vodka and 0.5 g fine salt; bottle and shake.
Trick: freeze 20 ml of the concentrate in cubes and drop one into a warm
diffuser dish for a slow, cafe-at-dawn release. Mist curtains, never skin.
Scent: dark roast softened by vanilla cream, warm spice, a bright peel lift."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE.strip() + "\n")


if __name__ == "__main__":
    main()
