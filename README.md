<div align="center">

# Free Parking Finder

**A free map of where you can park for free on UK streets, built from councils’ own published rules.**

[**Open the map**](https://freeparkingfinder.aden.website) · [Every feature](docs/features.md) · [How it’s built](docs/how-its-built.md) · [Website](https://arbzy1.github.io/freeparkingfinder/)

<img src="docs/islington-kerb-bays.png" alt="Islington on a Sunday afternoon: green lines mark each bay that is free, with the time it stops being free" width="900">

<sub>Islington, Sunday 1pm. Each green line is a bay that is free then.</sub>

</div>

> The sign at the kerb wins. A blank road is not free parking. It means we have no data for it.

This repository is the public page for the project. The app's source code is kept private.

## What it is for

Free street parking is often there, but hard to find. The rules are spread over hundreds of council websites and documents, and the signs only help once you are already on the street.

Free Parking Finder puts those rules on one map, so you can see where you could park for free before you set off. It is for anyone driving somewhere they do not know well: visiting family, going to an appointment, or working in a new part of town.

## How it works

1. **We collect the rules.** Councils publish their parking rules in many forms: maps, lists of streets, and legal documents called traffic orders, some hundreds of pages long. We read those, and keep a note of where each rule came from and when.
2. **We put them on the map.** If a rule says exactly where a bay starts and ends, it becomes a line on that kerb. If the council only names the street, it becomes one dot on that street. If only the zone is known, it is drawn as an area.
3. **You search.** Type an address, postcode, street or town, or use your location. The app loads only the rules near you.
4. **It checks the clock.** It compares each bay’s hours with the day and time you picked and how long you want to stay, including bank holidays. The colour is the answer.
5. **It says when it is unsure.** If the hours are missing or unclear, the app says “check the sign”. It does not guess, and it never colours a street green just because we have no rules for it.

In a picture:

<img src="docs/architecture.png" alt="Architecture: council rules go through a data pipeline to become map data before each release. Cloudflare serves it and runs a small server with storage. On your device, a background worker works out what is free for the map and list, and keeps an offline copy." width="900">

[How it’s built](docs/how-its-built.md) covers the data pipeline, how a written rule becomes a line on the map, and the technology choices.

<p align="center">
<img src="docs/d-clock.png" alt="A bay that charges from 8am to 6pm. Arriving at 7am for two hours is not free, because charging starts at 8am. Arriving at 7pm for two hours is free." width="500">
</p>

## What you can do with it

- Search an address, postcode, street or town
- Pick a day, a time and how long you want to stay
- See when each bay stops being free, its time limit, and its price where the council publishes one
- Choose a permit zone to see its hours and outline
- Set a timer for moving the car
- Use it on a phone or a computer, with no account

That is the short list. See [every feature](docs/features.md).

<div align="center">
<img src="docs/islington-phone.png" alt="The app on a phone in Islington, with the nearest free bay listed under the map" width="280">
<img src="docs/bow-phone.png" alt="The app on a phone in Bow, with green dots on roads whose permit zone has ended for the day" width="280">

<sub>Left: Islington, Sunday 1pm. Right: Bow, Tuesday 7pm, after the permit zones end.</sub>
</div>

## How to read the map

A line is an exact bay. A dot is somewhere on that street.

<p align="center">
<img src="docs/d-exact.png" alt="Exact bay known: a green line covers just the length of kerb where the bay is" width="400">
<img src="docs/d-street-only.png" alt="Only the street known: one green dot in the middle of the road, with question marks along both kerbs" width="400">
</p>

The colour says whether it is free at the time you picked.

<p align="center">
<img src="docs/d-c-line.png" alt="A green line on the kerb: free now, exactly here" width="400">
<img src="docs/d-c-green.png" alt="A green dot on the road: free now, find a marked bay" width="400">
<img src="docs/d-c-amber.png" alt="An amber dot on the road: not free yet, free later" width="400">
<img src="docs/d-c-ring.png" alt="An orange ring on the road: hours not known, check the sign" width="400">
</p>

| On the map | What it means |
|---|---|
| Green line | The bay is here, and it is free at the time you chose. |
| Green dot | The zone on this road is off, so its permit or pay bays are free. Look for a marked bay. |
| Amber dot | Permits or charges apply now. It is free later. |
| Orange ring | We do not know the hours, or could not confirm them. Check the sign. |
| Green ring | The council’s order lists no restriction on part of the road. Check for newer signs. |
| Purple outline | A permit zone, with its hours. It is an area, not a free street. |

<div align="center">
<img src="docs/leyton-permit-zones.png" alt="Leyton on a Tuesday evening, with each permit zone outlined and labelled with its hours" width="900">

<sub>Leyton, Tuesday 7pm. Each permit zone shows its hours. The rings mean some streets here may keep other times.</sub>
</div>

## What it cannot tell you

<p align="center">
<img src="docs/d-blank.png" alt="Two streets. One has a green line and is marked free. The other has nothing on it and is marked: blank does not mean free." width="500">
</p>

- It is not live. It shows what the rules say, not whether a space is empty.
- Rules change. A council can change a sign before its published record catches up.
- A blank road is not free parking. It means we have no data for it.
- The sign at the kerb always wins.

## Areas covered

The map holds about 576,000 bays and yellow lines, 14,000 roads with one dot each, 2,400 permit zones and parking areas, and 1,997 council car parks (1 January 2027). The map is live and still being built. New areas are added as councils’ rules are found and checked. Outside the places below, it shows only the street parking that volunteers have added to OpenStreetMap, which is often very little.

### Exact bays or yellow lines

| Region | Places |
|---|---|
| London | Camden, City of London, Haringey, Harrow, Islington, Kingston upon Thames, Lambeth, Southwark, Sutton, Westminster, part of Hounslow, and Transport for London red routes |
| South East | All of Surrey, Eastbourne, Hastings, Lewes, Rother, Southampton, Portsmouth, Bracknell Forest, Folkestone town centre, Canterbury, Herne Bay, Whitstable and the villages near them, Reading, Olney |
| South West | Bristol, South Gloucestershire, Plymouth, Exeter, about 200 other Devon towns and villages, Torbay, Dorset |
| East | Cambridge, Fenland, Huntingdonshire, South Cambridgeshire, Norwich, the rest of Norfolk, St Albans, Brentwood, Watford, Colchester |
| Midlands | Nottingham, Nottinghamshire, all of Staffordshire outside Stoke-on-Trent, Telford and Wrekin, Wolverhampton, Dudley, Sandwell |
| Yorkshire and North East | Leeds, Sheffield, Bradford, Kirklees, York, most of North Yorkshire, Doncaster, Middlesbrough, Darlington, Sunderland, North Tyneside, Northumberland |
| North West | Blackpool, Cheshire West and Chester, Warrington, Carlisle, Workington, Whitehaven, Barrow, Penrith, Maryport, Cockermouth and other Cumbrian towns, Liverpool, Oldham, Preston, Lancaster, Burnley and most of Lancashire, and some free bays in Blackburn |
| Scotland | Edinburgh, North Ayrshire, Angus |
| Wales | Swansea, Pembrokeshire, Wrexham |
| Northern Ireland | Belfast, Derry/Londonderry and about 45 other towns |

Some of these are only partly complete. Camden, the City of London and Westminster have bays but no yellow lines. York has yellow lines but no bays. Bay hours are often missing in Edinburgh, Nottingham, Bradford and Wolverhampton, and most line hours are missing in Dudley and Angus. In towns read from traffic orders, some streets are missing because the order’s wording could not be placed safely.

### Council car parks

1,997 in 122 council areas, with opening times and prices where the council publishes them.

### Permit zones

| Region | Places |
|---|---|
| London | Barking and Dagenham, Brent, Enfield, Greenwich, Hackney, Hammersmith and Fulham, Hillingdon, Kensington and Chelsea, Lewisham, Merton, Newham, Redbridge, Wandsworth |
| Elsewhere | Oxfordshire, Glasgow, Perth, Harlow, Tunbridge Wells |

A zone is an area, not a free street. The hours are missing for Perth, Harlow and Tunbridge Wells, and for about half of Glasgow’s zones.

### Road by road

| Region | Places |
|---|---|
| London | Barnet, Bexley, Bromley, Croydon, Ealing, Havering, Hounslow, Richmond upon Thames, Tower Hamlets, Waltham Forest |
| South and East | Bedford, Brighton and Hove, Central Bedfordshire, Dacorum, Dover, East Hertfordshire, East Suffolk, Isle of Wight, Luton, Milton Keynes, North Hertfordshire, Peterborough, Portsmouth, Reading, Slough, Somerset towns, Southend-on-Sea, Gloucester, Stevenage, Thurrock, Watford, Welwyn Hatfield, Windsor and Maidenhead |
| Midlands | Birmingham, Coventry, Derby, Derbyshire, Hereford, Leicester, Lincolnshire towns, Shropshire, Stoke-on-Trent |
| North | Bolton, Hartlepool, Liverpool, Manchester, Newcastle upon Tyne, Sunderland, Tameside, Wigan, York |
| Scotland and Wales | Aberdeen, Dundee, East Lothian, Inverclyde, Cardiff |

A dot says what applies on that road, but not exactly where the bays are. East Hertfordshire, Central Bedfordshire, Shropshire and Tameside have no published hours, and nor do most roads in Slough, Peterborough, and Windsor and Maidenhead, so those roads say to check the sign. Cardiff and Dover are only partly covered. Birmingham has 232 streets, mostly in the city centre, Jewellery Quarter, Digbeth and Ladywood. We know each street’s zone and hours there, but not that every street has a bay.

## Found a mistake?

[Open an issue](https://github.com/Arbzy1/freeparkingfinder/issues) with the street and what the sign says.

## Copying

© 2026 Free Parking Finder. The app, its design and its map data may not be copied without permission: see the [terms](https://freeparkingfinder.aden.website/terms.html). Open data keeps its own licence.

## Credits

Map data © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors. Basemap by [OpenFreeMap](https://openfreemap.org). Parking rules come from the councils named above, Transport for London and OpenStreetMap. Every source and licence is on the app's [data page](https://freeparkingfinder.aden.website/data.html).
