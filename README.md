# Switch 2 Homebrew Catalog

A community homebrew catalog for Nintendo Switch 2, designed for [IZ2S Cheese](https://github.com/byizmysh/iz2s-cheese).

## Catalog URLs

In Cheese 0.8.7, open **Catalogs → Add URL**. In Cheese 0.8.1, use **Settings → Catalog URL**.

**IZ2S Cheese 0.8.2 and later**

```text
https://raw.githubusercontent.com/dadadush/switch2-homebrew-catalog/main/catalog/catalog-new.tsv
```

**IZ2S Cheese 0.8.1**

```text
https://raw.githubusercontent.com/dadadush/switch2-homebrew-catalog/main/catalog/catalog.tsv
```

Cheese 0.8.0 can read up to 24 apps in the legacy format. Use 0.8.1 or later for the full catalog.

IZ2S Cheese downloads `artwork.bin` from the same folder for both catalogs. Press **Y → Refresh** in the catalog to get the latest list and thumbnails.

## Files

- `catalog/catalog.tsv` — application details, download links and checksums in IZSTORE2 format.
- `catalog/catalog-new.tsv` — the IZSTORE3 catalog. It can group a single app's IZA and NRO builds under one entry.
- `catalog/artwork.bin` — application thumbnails.

Application files are downloaded from their developers' release pages.
