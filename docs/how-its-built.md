# How it's built

The design, the data pipeline and the choices behind it. The source code is private.

The hard part is the data, not the map. Every council writes its parking rules differently, and many only exist as legal documents. This project turns those into positions on a kerb with hours a computer can check, and says so when it cannot.

## Architecture

```mermaid
flowchart TB
  subgraph device [On your device]
    UI["Map and list<br/>React, MapLibre"]
    BG["Background worker<br/>works out what is free"]
    OFF["Offline copy"]
    UI --- BG
    BG --- OFF
  end
  subgraph cf [Cloudflare]
    FILES["Static files<br/>app, parking tiles, address index"]
    SRV["Small server<br/>search, sign reports, accounts"]
    DB[("Storage<br/>reports, photos, saved places")]
    SRV --- DB
  end
  subgraph pre [Before each release]
    SRC["Council sources<br/>maps, lists, traffic orders"] --> PIPE["Data pipeline<br/>read, place, check"] --> TILES["Parking tiles"]
  end
  TILES --> FILES
  FILES --> BG
  UI <--> SRV
```

Most of the work is done before a release or on your own device. The parking data is plain files, so it stays quick and cheap to serve. Outside services provide the background map and some searches.

## The data pipeline

```mermaid
flowchart LR
  A[Find] --> B[Read] --> C[Normalise] --> D[Place]
  D -->|matches| F[Check] --> G[Build] --> H[Watch]
  D -->|does not match| E[Refuse, and log why]
```

1. **Find.** Look for what a council publishes: map data, zone pages, lists of streets, or traffic orders. Record the source, its date and its licence. If the terms forbid copying, we stop there.
2. **Read.** Each format has its own reader. Map data needs converting. Orders are legal text, and some are scans of several hundred pages, so those go through text recognition first.
3. **Normalise.** Turn everything into the same shape: street, side, start, end, type of bay, hours, stay limit and permit zone.
4. **Place.** Match each rule to a real road and work out where on the kerb it belongs. The next section explains how.
5. **Refuse.** If a street, junction or measurement does not match, the rule is left out and the reason is written down. A missing line is safer than a wrong one.
6. **Check.** Automatic checks look for unreadable hours, bad positions and unexpected changes. Known bays are compared with the council’s own words.
7. **Build.** Split the results into small tiles by area, so a phone downloads only what is near you.
8. **Watch.** A weekly check looks for sources that have changed since we last read them.

### How much can be placed

Not every rule in an order can be put on a map safely. These are four orders read from legal text:

| Place | Lengths of kerb placed | Share |
|---|---|---|
| Middlesbrough | 2,786 of 3,829 | 73% |
| Doncaster | 2,395 of 4,151 | 58% |
| North Tyneside | 1,997 of 3,823 | 52% |
| Darlington | 1,312 of 2,593 | 51% |

Many of the rest are measured from house numbers or buildings that OpenStreetMap does not have.

## From a sentence to a line on the map

A traffic order describes a bay like this (a made-up example):

> On the north side of Mill Street, from a point 10 metres east of its junction with Park Road, eastwards for 30 metres. Monday to Saturday, 8am to 6pm, 2 hours, no return within 1 hour.

1. **Read the sentence.** Pick out the parts: the street, the side, the junction to measure from, the distances, the hours and the limit.
2. **Find the junction.** Look up both streets in OpenStreetMap and find where they meet. If the name matches two roads and we cannot tell which, stop.
3. **Measure along the road.** Walk the given distance along the road’s centre line, following its bends, to find where the bay starts and ends.
4. **Move to the kerb.** Shift that length sideways to the correct side of the road.
5. **Turn hours into a week.** “Monday to Saturday 8am to 6pm” becomes time windows that can be compared with any moment, including bank holidays.
6. **Decide the colour.** For the time you picked, and for your whole stay: free, pay, permit, no waiting, or unknown.

| What the council gives us | What it becomes |
|---|---|
| Exact position in words or map data | A line on the kerb |
| Only the street is named | One dot on that street |
| Only the zone’s shape and hours | An outlined area, never a free street |
| Hours missing or unclear | “Check the sign”, never green |

## Hard problems

- **Central London was too heavy.** An earlier version downloaded 7 MB of rules for one view. Splitting the data into tiles cut that to about 246 kB. In a slowed-down browser test, loading and reading the rules went from 4.2 seconds to 0.6.
- **Search could not find ordinary addresses.** We built an index of UK streets and house numbers. In a test of 900 random addresses with postcodes, 897 came back within 200 metres.
- **Not knowing is different from free.** A blank road on a map can look like free parking. Here, one function decides every status, a road with no data is never shown as free, and the app says so.
- **Many councils, no common format.** More than 100 sources, each with its own layout and wording for hours. Each one can be switched off on its own if a council asks.

## Technology choices

| Choice | Why | Trade-off |
|---|---|---|
| React and Vite | The screen is one large interactive map with a list that must agree with it. Components keep the two in step. | More code to download than a plain page, so size limits are checked on every build. |
| MapLibre GL | Open source, draws on the graphics chip, and can recolour thousands of lines without reloading them. | Needs a device with working graphics support. |
| Web Workers | Reading and sorting parking rules is heavy. Doing it off the main thread keeps the map smooth. | Two halves of the app must pass messages, which is harder to debug. |
| Adaptive tiles, not whole files | Busy cities are split into small squares and quiet areas into large ones. | An extra build step, and a test to prove both forms give the same answers. |
| Cloudflare Workers | The app is mostly files, so it can be served close to the user with only a small server behind it. | Strict limits on processing time, so heavy work happens before release or on the device. |
| Our own address index | General place search kept missing small places and house numbers. Ours is plain files, needs no search server, and usually answers in under a tenth of a second. | It must be rebuilt to pick up new streets. |
| Postgres on Neon | Used only for optional accounts. The database itself stops one person’s rows being read by another. | A second database to look after. |
| Python and Node scripts | Python handles map geometry and text recognition well. Node shares the app’s own rule reader, so the pipeline and the app agree. | Two languages in one project. |
| Capacitor | Wraps the same app for Android and iPhone without writing it again. Built and tested on simulators, not in the app stores yet. | Less native feel than a separate app. |

## Testing

- 690 unit tests
- 52 browser tests, on phone and computer sizes
- 250 data files checked before each release

The answer for every parking rule is also recorded at fixed moments, so a change that alters any of them by accident is caught before release. It has not been tested on every phone, and coverage is still growing.
