# Hawk–Dove Evolution Simulation

A Python simulation of how aggressive and peaceful strategies compete for food, inspired by Primer's "Simulating the Evolution of Aggression."

## How it works

- The population starts with 5 hawks and 45 doves.
- There are 60 food spots, and each creature randomly chooses one spot.
- Creatures are shuffled before choosing, so hawks do not get an unfair advantage at crowded spots.
- At each spot, only the first two creatures compete. Any others get no food that day.
- One creature alone gets 2 food. Two doves share, getting 1 each. A hawk meeting a dove gets 1.5 while the dove gets 0.5. Two hawks fighting get 0 each.
- Food decides the next generation: 0 food dies, 0.5 food has a 50% chance to survive, 1 food survives, 1.5 food survives with a 50% chance of a baby, and 2 food survives and reproduces.
- The simulation runs for 30 days, with fresh food spots each day.

## Status

Stage 1 is working: a text simulation that prints the day number, hawk count, and dove count for each of the 30 days. Graphing the population and trying different settings are possible next steps.

## Run it

```bash
python simulation.py
```

Each output line is:

```text
day hawks doves
```

## Built with

Python, using classes, lists, and the `random` module.