# Findings

> Filled in after the run, from the reviews and decisions of [the example](../README.md), to show what the logs look like. The reviews did not use red and amber; a finding on a hard requirement became red.

The reviewer writes one line per finding, after each round. Red means that the work misses a hard requirement. Amber is everything else.

Format: `date | task | round | source (reviewer / external / human) | check | finding in one sentence | severity (red / amber) | status (open / fixed / disputed / dropped)`

## Findings

2026-12-24 | broken-link check | 1 | reviewer | requirements | Links in some indented code samples are reported as broken | red | fixed
2026-12-24 | broken-link check | 1 | reviewer | requirements | Guides in a symbolically linked subfolder are skipped without a word | red | fixed
2026-12-24 | broken-link check | 1 | reviewer | requirements | Links with an escaped quote in the title or three levels of brackets are missed | red | fixed
2026-12-24 | broken-link check | 1 | reviewer | requirements | Zero links checked still reads as all clear | red | fixed
2026-12-24 | broken-link check | 1 | reviewer | owner | Nobody is named to maintain the script | amber | fixed
2026-12-24 | broken-link check | 2 | reviewer | requirements | Some other forms of inline link are still missed (found late); one of three repaired, two became a stated limit | red | dropped
2026-12-24 | broken-link check | 2 | reviewer | requirements | The repair for linked subfolders reports a working link as broken | red | fixed
2026-12-24 | broken-link check | 2 | reviewer | requirements | The same guide can be read and listed twice | amber | fixed
2026-12-24 | broken-link check | 3 | reviewer | requirements | Two rare one-line link forms are missed without a word (found late) | red | open
2026-12-24 | broken-link check | 3 | reviewer | requirements | Some code samples are still reported as broken (found late) | red | open
2026-12-24 | broken-link check | 3 | reviewer | requirements | A folder that links to itself crashes with the code for broken links | red | open
2026-12-24 | broken-link check | 3 | reviewer | request | The simplified script is one line shorter but holds more code | amber | open
2026-12-24 | broken-link check | 3 | reviewer | handover note | The note does not say that most tests were run before the last edit | amber | open
