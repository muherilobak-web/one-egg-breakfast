# One Egg, One Legendary Breakfast

![Competition](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22.svg)
![Rank](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/muherilobak-web/one-egg-breakfast/rank.svg)
![Reward](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/muherilobak-web/one-egg-breakfast/reward.svg)

One egg. Three ways. A whole breakfast.

This entry turns a single egg into a complete, legendary breakfast on
one plate:

- **Egg-white cloud** — the white whipped into a soft, golden-edged
  cloud, cradling the whole yolk, glossy and unbroken, at its centre.
- **Crisp egg-white tuile** — the remaining white baked into a lacy,
  golden crisp that stands tall over the plate.
- **Potato-onion hash cake** — a crunchy, golden hash-brown cake that
  carries the cloud, so nothing of the egg is wasted.

It is served with buttered toast, a char-grilled tomato, a drizzle of
chilli oil and fresh herbs. A small cup of black coffee waits in the
background, because a legendary breakfast is never just the plate.

> "One egg. Three ways. A whole breakfast."

## How to run

```sh
python3 main.py
```

The program copies the finished dish photograph (`dish.jpg`, stored
next to the program) into the output folder as `entry.png`, byte for
byte. By default the output folder is `output/`; set the
`MAKEFUN_OUTPUT_DIR` environment variable to choose another folder:

```sh
MAKEFUN_OUTPUT_DIR=/path/to/folder python3 main.py
```

Only the Python standard library is used. No files are ever deleted,
and no image data is embedded in the program — the photograph stays a
separate binary file.
