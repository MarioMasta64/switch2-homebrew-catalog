# Switch 2 Homebrew Catalog

A community homebrew catalog for Nintendo Switch 2, designed for [IZ2S Cheese](https://github.com/byizmysh/iz2s-cheese).

## Catalog URLs

**IZ2S Cheese 0.9.0 and later — IZSTORE4**

```text
https://raw.githubusercontent.com/dadadush/switch2-homebrew-catalog/main/catalog/catalog-v4.tsv
```

Open **Catalogs → Add URL** and paste the address above. If you already use an older version of this catalog, disable its entry in **Catalogs** and refresh. The new feed includes the earlier apps, ZIP-only Switch 2 builds with their resources, and files up to 512 MiB each.

**IZ2S Cheese 0.8.2–0.8.7 — IZSTORE3**

```text
https://raw.githubusercontent.com/dadadush/switch2-homebrew-catalog/main/catalog/catalog-new.tsv
```

**IZ2S Cheese 0.8.0–0.8.1 — IZSTORE2**

```text
https://raw.githubusercontent.com/dadadush/switch2-homebrew-catalog/main/catalog/catalog.tsv
```

In Cheese 0.8.7, open **Catalogs → Add URL**. In 0.8.1, use **Settings → Catalog URL**. Cheese 0.8.0 can read up to 24 apps. Both older feeds retain the 128 MiB file limit.

## Downloads and updates

Cheese downloads applications from tagged releases in their developers' repositories. The catalog updater checks GitHub hourly. It prefers a standalone Switch 2 NRO. When the Switch 2 build is only available as a ZIP, the feed records the size and SHA-256 of both the archive and the NRO inside. Cheese installs the executable and its accompanying resources in the app folder. For apps that look for resources at a fixed path under `/switch/`, use the NRO edition of Cheese in kaiHEN. Packages that require files outside the app folder need a different installation layout.

IZDOOM appears once in the IZSTORE4 catalog. Cheese installs the [standalone NRO](https://github.com/byizmysh/IZDOOM/releases/latest/download/izdoom.nro) on IZ2S and kaiHEN. For the IZ2S desktop App library, import the [IZA package](https://github.com/byizmysh/IZDOOM/releases/latest/download/izdoom.iza), which contains the same executable.

All three feeds share the thumbnails in `catalog/artwork.bin`.
