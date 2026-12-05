# One Egg, One Legendary Breakfast

[![Bounty](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![Rank](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/muherilobak-web/one-egg-breakfast/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![Reward](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/muherilobak-web/one-egg-breakfast/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)

Entry for [One Egg, One Legendary Breakfast](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22): a breakfast made from a single egg and whatever is already in an ordinary kitchen.

![One egg, three ways: a whipped-white cloud with a whole glossy yolk sun, a lacy crisped-white tuile, over a crispy potato-onion hash cake, with toast soldiers and grilled tomato](dish.jpg)

## The dish

One egg, three ways. The white is whipped and baked into a tall golden cloud, soft and airy with a crisped edge. The yolk is kept whole and glossy, sitting like a sun in the middle of the cloud. The remaining white is crisped into a delicate lacy tuile that leans against the cloud like a sail. Underneath sits a crispy potato and onion hash cake, golden and crunchy at the edges, made from two potatoes, half an onion, salt and oil. Two buttered toast soldiers, a blistered grilled tomato half, a drizzle of chilli oil and a scatter of spring onion and herbs finish the plate, with a little steam rising in warm morning light.

## How it works

`main.py` is a deterministic Python program using only the standard library. It carries the finished photograph inside itself as base64 text, decodes it at run time, and writes it to `output/entry.png` (or the folder named by `MAKEFUN_OUTPUT_DIR` when set). It uses no network, takes no arguments, and creates the output folder if it is missing. The picture is 1024 by 1024 pixels and well under one megabyte.

## Running it

```sh
python3 main.py
```

Running it twice produces byte-identical output.
