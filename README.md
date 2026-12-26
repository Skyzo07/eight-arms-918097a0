# Eight Arms, One Ramen Pot

A focused octopus chef in a white hachimaki headband runs a busy ramen
kitchen single-handedly — all eight arms at once: stirring the big pot,
lifting a swirling arc of noodles with chopsticks, sprinkling seasoning,
ladling broth into a steaming bowl, flipping a fried egg, serving a plate
of chashu, and reaching for the service bell. Warm golden lantern light,
steam curls, shelves of bowls and jars: one chef, eight jobs, zero panic.

## How to run

```sh
python3 main.py
```

Pure Python standard library, no dependencies. The program validates
`ramen.png` (1024x1024 PNG, under 1 MiB) and copies it to
`/output/entry.png`, falling back to `./output/entry.png` if `/output`
is not writable.
