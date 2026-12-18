
<div align="center">

# Free parking finder

**Where you can park for free, from the council's own published rules.**

Search any place in the UK, pick a day and time, and see the bays that are free then.

[![Cloudflare Workers](https://img.shields.io/badge/Cloudflare-Workers-f38020?logo=cloudflare&logoColor=white)](https://freeparkingfinder.aden.website)
[![React](https://img.shields.io/badge/React-19-149eca?logo=react&logoColor=white)](https://react.dev)
[![MapLibre](https://img.shields.io/badge/MapLibre-GL-2d5a9e?logo=maplibre&logoColor=white)](https://maplibre.org)

[**Open the map**](https://freeparkingfinder.aden.website) · [Areas covered](https://arbzy1.github.io/freeparkingfinder/)

<img src="docs/islington-kerb-bays.png" alt="Islington on a Sunday afternoon: green lines mark each bay that is free, with the time it stops being free" width="900">

<sub>Islington, Sunday 1pm. Each green line is a bay that is free then.</sub>

</div>

> The sign at the kerb wins. A blank road is not free parking. It means we have no data for it.

This repository is the public page for the project. The app's source is kept in a private repository.

## What it does

- **Search** a place or postcode, drop a pin, or use your location.
- **Plan ahead.** Choose the day, the time and how long you want to stay. Bank holidays follow the part of the UK you are in.
- **See when it stops being free.** Each bay shows its hours, its stay limit and, where the council publishes them, its prices.
- **Set a timer** for when you need to move the car.
- **Works on a phone**, and opens offline with the areas you have already viewed.

## How to read the map

| On the map | What it means |
|---|---|
| Solid green line | We know the exact bay, and it is free at the time you chose |
| Solid green dot | The road's permit zone is off for your whole stay. Look for a marked bay on that road |
| Open green ring | The council's traffic order lists no restriction on part of the road. Orders can be a few years old, so check for newer signs |
| Amber dot | The zone is probably off, but its hours are not confirmed or they vary |
| Orange ring | The zone is on, or we do not have its hours |
| Purple shape | A controlled parking zone. It is an area, not a free street |

A line always means "the bay is here". A dot or ring always means "somewhere on this road".

<div align="center">
<img src="docs/bow-free-roads.png" alt="Bow on a Tuesday at 7pm: green dots mark roads whose permit zone has ended for the day" width="900">

<sub>Bow, Tuesday 7pm. Green dots are roads whose permit zone has finished for the day.</sub>
</div>

## Areas

Every London borough is covered in some form. Outside London, the cities and counties below have council data. Everywhere else in the UK shows only what people have added to OpenStreetMap, which is often very little.

### Exact bays or yellow lines

| Region | Places |
|---|---|
| London | Camden, City of London, Haringey, Harrow, Islington, Kingston upon Thames, Lambeth, Southwark, Sutton, Westminster, and Transport for London red routes |
| South East | All of Surrey, Eastbourne, Hastings, Lewes, Rother, Southampton, Portsmouth, Bracknell Forest, Folkestone town centre |
| South West | Bristol, Exeter |
| East | Cambridge, Fenland, Huntingdonshire, South Cambridgeshire, Norwich, the rest of Norfolk, St Albans, Brentwood, Watford |
| Midlands | Nottingham, all of Staffordshire outside Stoke-on-Trent, Telford and Wrekin, Wolverhampton, Dudley |
| North | Leeds, Sheffield, Bradford, Kirklees, York, Harrogate, Blackpool, Cheshire West and Chester, Northumberland |
| Scotland | Edinburgh, North Ayrshire, Angus |

Some of these are only partly complete. Camden, the City of London and Westminster have bays but no yellow lines. York has yellow lines but no bays. Bay hours are often missing in Edinburgh, Nottingham, Bradford and Wolverhampton, and most line hours are missing in Dudley and Angus. Chelmsford and East Cambridgeshire have only about 20 marks each.

### Permit zones

| Region | Places |
|---|---|
| London | Barking and Dagenham, Brent, Enfield, Greenwich, Hackney, Hammersmith and Fulham, Hillingdon, Kensington and Chelsea, Lewisham, Merton, Newham, Redbridge, Wandsworth |
| Elsewhere | Oxfordshire, Glasgow, Perth, Harlow, Tunbridge Wells |

Hammersmith and Fulham, Kensington and Chelsea, Merton, Newham and Wandsworth also have each street's zone hours. The hours are missing for Perth, Harlow and Tunbridge Wells, and for about half of Glasgow's zones.

### Road by road

One mark per road, from the council's own street list. It says what applies on that road, but not exactly where the bays are.

| Region | Places |
|---|---|
| London | Barnet, Bexley, Bromley, Croydon, Ealing, Havering, Hounslow, Richmond upon Thames, Tower Hamlets, Waltham Forest |
| Elsewhere | Aberdeen, Brighton and Hove, Cardiff, Coventry, Dacorum, Dundee, East Hertfordshire, Exeter, Leicester, Luton, Manchester, Newcastle upon Tyne, Portsmouth, Reading, Slough, Thurrock, Watford |

Cardiff and Bromley are only small lists so far. Reading, Slough and East Hertfordshire publish no zone hours, so their roads say to check the sign. Luton's are pay zones, free outside the charging hours.

## How it works

```mermaid
flowchart LR
  subgraph Browser
    UI[React app<br/>MapLibre GL]
    PW[Web Worker<br/>works out what is free]
  end
  subgraph Cloudflare
    W[Worker]
    F[Parking files]
  end
  UI --> PW
  PW --> F
  UI --> W
  W --> S[Place search and<br/>live car parks]
```

The browser loads only the parking files near you, and works out what is free from the hours the council published. If the hours are missing or cannot be read, the app says so and does not guess.

| Layer | Tech |
|---|---|
| Site | [Cloudflare Workers](https://developers.cloudflare.com/workers/) |
| App | React, Vite, MapLibre GL |
| Map | [OpenFreeMap](https://openfreemap.org), OpenStreetMap data |

## Found a mistake?

[Open an issue](https://github.com/Arbzy1/freeparkingfinder/issues) with the street and what the sign says.

## Credits

Map data © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors. Basemap by [OpenFreeMap](https://openfreemap.org). Parking rules come from the councils named above, Transport for London and OpenStreetMap. Sources and licences are on the app's [data page](https://freeparkingfinder.aden.website/data.html).
