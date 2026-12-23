# Which merged programs on the click table read the whales exposed to sonar?

Part one, 23 December 2026. [Plan](plan.md), pushed before the runs. Follows [#1953](https://github.com/DenisSergeevitch/whales2human/pull/1953) and [#2373](https://github.com/DenisSergeevitch/whales2human/pull/2373).

102 commands of other people's merged studies at `4ba6d7d26` need only `clall.txt`. We ran each as it is and with the 32 exposed tags left out.

| | Commands | Meaning |
| --- | ---: | --- |
| Same output | 21 | The exposed whales do not matter |
| Changed | 3 | No verdict among the changed lines |
| Stops | 34 | Ends with an error without the exposed tags. Most are written for one exposed pair. Not read one by one |
| Not run | 44 | Needs scipy, rdata or another file. **Open** |

**No verdict changes among the 24 commands that run both ways.** The programs that stop have to be read one by one. Whether their pages mention the exposure has to be read page by page.
**This is no all-clear.** The commands not run include several that pool all tags. Studies outside these commands were not looked at.

| Command | Result | |
| --- | --- | --- |
| `coda_1579_check.py` | changed | rows of exposed tags go, no verdict printed |
| `companion-stop/companion_stop.py` | changed | only the counts of tags and dates, no score |
| `stay-for-food/pauses.py` | changed | 20 to 10 whales, correlations .38-.50 to .41-.51 |
| `coda_1141.py --cases` | stops | ends with an error without the exposed tags |
| `coda_1141_check.py --cases` | stops | ends with an error without the exposed tags |
| `coda_1191.py --cases` | stops | ends with an error without the exposed tags |
| `coda_1191_check.py --cases` | stops | ends with an error without the exposed tags |
| `coda_1202.py --cases` | stops | ends with an error without the exposed tags |
| `coda_1202_check.py --cases` | stops | ends with an error without the exposed tags |
| `coda_1491_check.py` | stops | ends with an error without the exposed tags |
| `coda_1521.py` | stops | ends with an error without the exposed tags |
| `coda_1521_check.py` | stops | ends with an error without the exposed tags |
| `coda_1525.py` | stops | ends with an error without the exposed tags |
| `coda_1525_check.py` | stops | ends with an error without the exposed tags |
| `coda_1550.py` | stops | ends with an error without the exposed tags |
| `coda_1550_check.py` | stops | ends with an error without the exposed tags |
| `coda_1552.py` | stops | ends with an error without the exposed tags |
| `coda_1552_check.py` | stops | ends with an error without the exposed tags |
| `coda_1585_check.py` | stops | ends with an error without the exposed tags |
| `coda_1588_check.py` | stops | ends with an error without the exposed tags |
| `marked_break.py --details` | stops | ends with an error without the exposed tags |
| `next_click.py --score exact` | stops | ends with an error without the exposed tags |
| `next_click.py --score known` | stops | ends with an error without the exposed tags |
| `next_click_after.py drift 3 known sw18_140` | stops | ends with an error without the exposed tags |
| `next_click_after.py level` | stops | ends with an error without the exposed tags |
| `next_click_after.py shared` | stops | ends with an error without the exposed tags |
| `next_click_after.py shapes` | stops | ends with an error without the exposed tags |
| `pace_transfer.py --rows` | stops | ends with an error without the exposed tags |
| `pace_transfer_clock.py --rows` | stops | ends with an error without the exposed tags |
| `paired-beat/score.py --field` | stops | ends with an error without the exposed tags |
| `paired-beat/score.py` | stops | ends with an error without the exposed tags |
| `shared-layer/checks.py` | stops | ends with an error without the exposed tags |
| `shared-layer/near.py` | stops | ends with an error without the exposed tags |
| `shared-layer/recount.py` | stops | ends with an error without the exposed tags |
| `shared-layer/shared_layer.py` | stops | ends with an error without the exposed tags |
| `shared_band.py` | stops | ends with an error without the exposed tags |
| `shared_span.py` | stops | ends with an error without the exposed tags |
| `coda_1393.py` | same |  |
| `coda_1393_check.py` | same |  |
| `coda_1601.py` | same |  |
| `coda_1601_check.py` | same |  |
| `companion-depth/checks.py cases` | same |  |
| `companion-depth/checks.py rest` | same |  |
| `companion-depth/checks.py trend` | same |  |
| `companion-depth/checks.py neighbours` | same |  |
| `companion-depth/checks.py planted` | same |  |
| `companion-depth/companion_depth.py` | same |  |
| `companion-depth/recount.py` | same |  |
| `companion-wait/companion_wait.py` | same |  |
| `companion-wait/recount.py --score` | same |  |
| `company-below/company_below.py` | same |  |
| `company-below/recount.py` | same |  |
| `depth_peer.py --rows` | same |  |
| `missed_search_beat.py --development` | same |  |
| `next_click.py --score` | same |  |
| `shorter-rest/old_dates.py` | same |  |
| `sonar-on/sonar_on.py --rows` | same |  |
| `sonar-on/twice.py` | same |  |
| `buzz_arrival.py` | not run | needs pymupdf |
| `buzz_retreat_gap.py` | not run | needs pymupdf |
| `buzz_retreat_gap_check.py` | not run | needs pypdf |
| `click_clock.py --missing` | not run | needs scipy |
| `click_clock.py --score` | not run | needs scipy |
| `coda_1147.py --cases` | not run | needs scipy |
| `coda_1147_check.py --cases` | not run | needs scipy |
| `coda_1555.py` | not run | needs scipy |
| `coda_1555_check.py experiments/coda_1555.py` | not run | needs scipy |
| `coda_1598.py` | not run | needs scipy |
| `coda_1598_check.py experiments/coda_1598.py` | not run | needs scipy |
| `coda_clock.py --details` | not run | needs another file |
| `come-closer/come_closer.py` | not run | needs pymupdf |
| `companion-stop/checks.py` | not run | needs scipy |
| `companion-stop/recount.py` | not run | needs pandas |
| `depth_surprise.py --rows` | not run | needs scipy |
| `early_count.py` | not run | needs rdata |
| `early_count_repeats.py` | not run | needs rdata |
| `feed-and-stay/checks.py` | not run | needs rdata |
| `feed-and-stay/feed_and_stay.py` | not run | needs rdata |
| `feed-and-stay/recount.py` | not run | needs rdata |
| `gap_activity.py --rows` | not run | needs scipy |
| `gap_clock.py --rows` | not run | needs scipy |
| `known-stop/audit.py` | not run | needs rdata |
| `known-stop/recount.py` | not run | needs rdata |
| `listener-choice/replay.py` | not run | needs rdata |
| `nearby_search_runs.py` | not run | needs scipy |
| `nearby_search_skip.py` | not run | needs scipy |
| `next_click_after.py clocks` | not run | needs scipy |
| `overdue_clock.py` | not run | needs another file |
| `overdue_minutes.py` | not run | needs rdata |
| `overdue_profile.py` | not run | needs another file |
| `overdue_travel.py --details` | not run | needs another file |
| `pace-before-tilt/audit.py` | not run | needs scipy |
| `pace-before-tilt/recount.py` | not run | needs scipy |
| `restart-dose/audit.py --trials` | not run | needs scipy |
| `sonar-on/clock.py` | not run | needs scipy |
| `stay-for-food/checks.py` | not run | needs rdata |
| `stay-for-food/recount.py` | not run | needs rdata |
| `stay-for-food/stay_for_food.py` | not run | needs rdata |
| `thirty/c4_bottom.py` | not run | needs scipy |
| `thirty/e6.py --score e2.txt e4.txt` | not run | needs scipy |
| `thirty/e6.py --selftest` | not run | needs scipy |
| `without_091.py` | not run | needs scipy |
