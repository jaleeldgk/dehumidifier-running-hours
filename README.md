# How many hours a year does a dehumidifier really run?

The yearly electricity figure on an ENERGY STAR dehumidifier has a guess baked into it: that the machine runs about 1,095 hours a year. If yours sits in a damp basement or crawl space and drains through a hose, it may run far longer, and your bill will follow.

We checked all 559 listings, then compared that guess with two studies that put meters on real dehumidifiers.

![Bar chart of yearly running hours: official test 1,095, climate-controlled home with a hose 1,078, home without climate control and with a hose 1,785, Cadmus study average 2,160](hours-chart.png)

## Where 1,095 comes from

ENERGY STAR doesn't show the hours. You can work them out, though. Capacity and efficiency tell you how much power a machine draws while it runs. Divide the yearly kWh by that, and the hours fall out.

For **526 of the 559 listings**, the answer lands within 10% of 1,095. That isn't a coincidence. The [federal test method](https://www.law.cornell.edu/cfr/text/10/appendix-X1_to_subpart_B_of_part_430) uses 1,095 hours a year for a machine that is actively drying.

It works out at three hours a day, but nobody expects a machine to run that way. The number appears in an older table of industry estimates, reprinted by [Lawrence Berkeley National Laboratory](https://eta-publications.lbl.gov/sites/default/files/lbnl-6469e.pdf) (Table 3-3). There, most of the hours fall between June and August, with none from November to March.

## What the meters found

**Berkeley Lab, 2013.** The team metered portable dehumidifiers in two regions, then estimated a full year for homes across the US. Compressor time depended on where the machine was and how it drained:

| Home and drain | Compressor hours a year | Against 1,095 |
|---|---|---|
| Climate controlled, hose | 1,078 | 2% lower |
| Climate controlled, bucket | 1,136 | 4% higher |
| Not climate controlled, bucket | 1,267 | 16% higher |
| Not climate controlled, hose | 1,785 | 63% higher |

"Climate controlled" here means a home with central air handling. For those homes, the official guess holds up well. For the last row, it doesn't.

**Cadmus, 2012.** [This study](https://www.aceee.org/files/proceedings/2012/data/papers/0193-000291.pdf) followed 21 dehumidifiers, all in basements, in four eastern states. They ran 8.9 hours a day on average. Owners said they used them about eight months a year, which gives roughly 2,160 hours. The authors expected the true figure to be higher, because they missed the spring and summer peak.

One detail stands out. Machines with a hose ran 11 hours a day, and machines with a bucket ran 8.1. A full bucket switches the machine off. A hose never does.

## What it does to the bill

Take a 65-pint machine rated 2.35 liters per kWh. It draws about 545 watts. At 18.64 cents per kWh, the [US average home price in October 2026](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a):

| Hours a year | kWh | Cost a year |
|---|---|---|
| 1,095 (official) | 597 | $111 |
| 1,785 (Berkeley Lab, hose, not climate controlled) | 973 | $181 |
| 2,160 (Cadmus average) | 1,177 | $219 |
| 4,380 (12 hours a day, all year) | 2,388 | $445 |

Same machine in every row. If you'd rather use your own model, state and hours, we made a [running cost calculator](https://crawlspacemath.com/guides/crawl-space-dehumidifier-running-cost/).

## So what should you do with the label?

Use it to compare two machines. It's fair for that, because nearly every model is judged on the same hours. Just don't use it to plan your bill.

For the bill, measure. A plug-in power meter left on for a week in summer will tell you more than any label, as long as it's rated for your machine. No meter? Look in at set times over a few days and count how often the compressor is on.

And if it's on every time you look, more hours aren't the answer. Open vents, bare soil or a leak may be feeding it water faster than it can remove it. Here are [five reasons a crawl space dehumidifier never stops](https://crawlspacemath.com/guides/crawl-space-dehumidifier-runs-constantly/).

## Where this could be wrong

- **Neither study tells us about crawl spaces.** Cadmus covered basements only, and Berkeley Lab doesn't report crawl spaces separately. We think a vented one is closer to the "not climate controlled" rows, but that is our judgment.
- **The studies are small and old.** Cadmus had 21 machines. Berkeley Lab had 44 meters and about three summer months of readings, and its yearly hours are modeled, not measured.
- **Some listings are the same machine** under different names. We counted listings, as ENERGY STAR does.
- **33 listings don't fit.** They work out at anything from 608 to 13,395 hours. A year has only 8,760, so at least one entry must be a mistake. We left them in the file.
- **Power changes with temperature.** Our costs use the rated figures.

## Check our work

- [`dehumidifier-hours.csv`](dehumidifier-hours.csv): every listing with its implied hours, downloaded December 28, 2026
- [`hours.py`](hours.py): the script that makes it from the [ENERGY STAR data](https://data.energystar.gov/d/mgiu-hu4z)

The sum for one machine:

```
running kW = pints per day x 0.473 / liters per kWh / 24
hours      = listed kWh per year / running kW
```

Found a mistake? Open an issue and we'll fix it.

You're welcome to use the chart or table with a link back to this page. The original listings belong to the US EPA's ENERGY STAR program, which has no connection with us.

---

Published by [Crawl Space Math](https://crawlspacemath.com/), a free site of calculators for damp crawl spaces. We use AI tools for research and drafting, and check each number against its source. [How we work](https://crawlspacemath.com/about/).
