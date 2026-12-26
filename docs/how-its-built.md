# How it's built

The design, the data pipeline and the choices behind it. The source code is private.

The hard part is the data, not the map. Every council writes its parking rules differently, and many only exist as legal documents. This project turns those into positions on a kerb with hours a computer can check, and says so when it cannot.

## Architecture

<img src="architecture.png" alt="Architecture: council rules go through a data pipeline to become map data before each release. Cloudflare serves it and runs a small server with storage. On your device, a background worker works out what is free for the map and list, and keeps an offline copy." width="900">

Most of the work is done before a release or on your own device. Outside services provide the background map and some searches.

## The data pipeline

1. **Collect.** Find what a council publishes, and record the source, its date and its licence.
2. **Read.** Turn many layouts and wordings into one common form.
3. **Place.** Match each rule to a real street, as exactly as the source allows.
4. **Refuse.** Leave out anything that does not match. A missing line is safer than a wrong one.
5. **Check.** Test the results, and compare known bays with the council’s own words, before every release.

<p align="center">
<img src="d-two-names.png" alt="Two different streets are both called Church Street, so the rule is left off the map" width="500">
</p>

## From a sentence to a line on the map

A traffic order describes a bay like this (a made-up example):

> On the north side of Mill Street, from a point 10 metres east of its junction with Park Road, eastwards for 30 metres. Monday to Saturday, 8am to 6pm, 2 hours, no return within 1 hour.

<img src="kerb-placement.png" alt="From the junction with Park Road, measure 10 metres east along Mill Street, then draw a 30 metre bay on the north kerb" width="600">

1. **Understand the rule.** Which street, which side, how far along, and at what times.
2. **Find the place.** Match it to the map. Here, 10 metres from the junction, on the north kerb.
3. **Make it answer a question.** Turn the written hours into something that can be checked against any day, time and length of stay.

## One street, three levels of knowledge

Councils do not all publish the same detail. The map shows how much we know, and never pretends to know more.

<p align="center">
<img src="d-exact.png" alt="Exact bay known: a green line covers just the length of kerb where the bay is" width="290">
<img src="d-street-only.png" alt="Only the street known: one green dot in the middle of the road, with question marks along both kerbs" width="290">
<img src="d-zone-only.png" alt="Only the zone known: a dashed purple outline around several streets, with no street coloured" width="290">
</p>

## Hard problems

- **Central London was too heavy.** An earlier version downloaded 7 MB of rules for one view. Now it is about 246 kB. In a slowed-down browser test, loading and reading the rules went from 4.2 seconds to 0.6.
- **Search could not find ordinary addresses.** So we built our own. In a test of 900 random addresses with postcodes, 897 came back within 200 metres.
- **Legal wording is messy.** In four long legal documents, between 51% and 73% of the rules could be placed safely. The rest were left out, not guessed.
- **Many councils, no common format.** More than 100 sources, each with its own layout and wording. Each one can be switched off on its own if a council asks.

## Technology choices

| Choice | Why | Trade-off |
|---|---|---|
| React and Vite | The screen is a large interactive map with a list that must always agree with it. | More to download than a plain page, so its size is checked on every build. |
| MapLibre GL | Open source, and quick enough to redraw thousands of lines when the time changes. | Needs a device with working graphics support. |
| Web Workers | Keep the map smooth while the parking rules are worked out in the background. | Harder to debug than doing everything in one place. |
| Cloudflare Workers | The app is mostly files, so it only needs a small server. | Strict limits on processing time. |
| Postgres on Neon | Used only for optional accounts, kept apart from the map. | A second database to look after. |
| Python and Node | Python for reading documents and map geometry, Node for anything shared with the app. | Two languages in one project. |
| Capacitor | Wraps the same app for Android and iPhone. Built and tested on simulators, not in the app stores yet. | Less native feel than a separate app. |

## Testing

- 690 unit tests
- 52 browser tests, on phone and computer sizes
- 250 data files checked before each release

The answer for every parking rule is also recorded at fixed moments, so a change that alters any of them by accident is caught before release. It has not been tested on every phone, and coverage is still growing.
