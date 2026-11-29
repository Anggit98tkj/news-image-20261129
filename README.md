# The World Today: 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Anggit98tkj/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Anggit98tkj/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for the [news-image-20261129](https://make.fun/bounty/news-image-20261129) bounty on make.fun: one image summing up the world's news of Sunday 29 November 2026.

![The World Today, 29 November 2026](entry.png)

## The day's news

**Lead: Spain votes in a snap general election.** Spaniards vote on Sunday 29 November 2026. The People's Party leads the polls but looks short of a majority, so it would likely need support from Vox to govern.

**Briefs:**

- Two tankers hit naval mines in the Strait of Hormuz.
- Pakistan sends troops to Saudi Arabia after Houthi attacks.
- Myanmar airstrikes hit a wedding in Moe Bye and a market in Mrauk-U; at least 30 killed.
- A blast near a school in Kunar, Afghanistan, kills 10, mostly children (reported Sunday 29 November; the blast was on 28 November).
- Taiwan local elections: the KMT holds Taipei, the DPP wins 10 of 22 cities and counties.
- Duterte's ICC trial opens on Monday 30 November.
- US forces repelled a drone incursion at RAF Lakenheath.

Sources: Reuters, AP, CNN, AFP, FT, SCMP, Focus Taiwan, ICC.

## How it works

`generate_image.py` draws `entry.png` (1024x1024) with PIL, a newspaper front page: masthead, lead story with a ballot-box drawing, and seven brief panels. The drawing is deterministic: running it twice produces identical bytes. `main.ts` (Node 22, standard library only) copies `entry.png` to the output directory.

```sh
python3 generate_image.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT. See [LICENSE](LICENSE).
