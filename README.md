# Kooksoondang Wine Region Globe

An interactive 3D globe for exploring the wines carried by Kooksoondang and the regions and vineyards they come from. It was created to help improve wine sales skills and product knowledge at Kooksoondang.

> [!WARNING]
> This project was made for personal use. I do not recommend using it yourself. It comes with no warranty or support.

**Open the globe: https://eugenepark0404.github.io/wine-globe/**

The interface is in Korean.

## Features

- Search by wine, producer, or region, in Korean or the original language
- Jump from a wine to its region or vineyard on the globe
- Read about each wine: grape blend by vintage, aging, and what sets it apart, with sources
- Compare critic scores by vintage, and read about grapes and producers
- Read Korean descriptions of regions and villages, with sources; the ones not yet checked against official sources are marked
- Browse wines by country, type, or region
- Reopen maps you have already viewed without an internet connection

## Install on your phone

- **iPhone:** open the link in Safari, then tap **Share → Add to Home Screen**.
- **Android:** open the link in Chrome, then choose **Add to Home screen** from the menu.

## Run locally

The site is static and needs no build step. From the repository folder, run:

```sh
python -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` directly will not load the map.

## Data sources

- **France:** INAO parcel boundaries (Licence Ouverte)
- **Other EU regions:** Candiago et al. (2022), EU wine PDO dataset (CC BY 4.0)
- **United States:** UC Davis AVA Project (CC0), US Census Bureau (Sonoma County)
- **South Africa:** VinPro Wine of Origin boundaries
- **Australia:** Wine Australia (CC BY 4.0)
- **Barolo and Barbaresco MGAs, New Zealand, Chile, Franken:** public ArcGIS Online layers
- **US vineyards and some German and Austrian vineyards:** © OpenStreetMap contributors (ODbL)
- **Argentina:** geoBoundaries
- **Base map:** Natural Earth, NASA Blue Marble, GeoNames
- **Wine descriptions:** winery sites, technical sheets, importers, retailers, and wine publications, linked on each wine
- **Critic scores:** publicly listed values from Millesima, Wine.com, Bordoverview, and other sites

Boundaries are simplified and for reference only. They are not legal boundaries, and some locations are approximate.

Built with [MapLibre GL JS](https://maplibre.org/).
