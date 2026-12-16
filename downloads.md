# Download and verify ConSatQA

The [benchmark release](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/tag/v1.0.0) contains three independent ZIPs. The [construction release](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/tag/resource-data-v1) provides the upstream inputs separately. GitHub’s automatic source archives contain code, documentation and samples only.

| Download | Size | Files | Contents |
|---|---:|---:|---|
| [ConSatQA-FB.zip](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-FB.zip) | 164.58 MiB | 182,133 | 176,972 general-knowledge questions |
| [ConSatQA-CM.zip](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-CM.zip) | 67.76 MiB | 63,980 | 93,871 medical questions |
| [ConSatQA-UD.zip](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-UD.zip) | 96.26 MiB | 26,697 | 12,446 questions across 18 domains |
| [ConSatQA-Resources.zip](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/resource-data-v1/ConSatQA-Resources.zip) | 104.27 MiB | 21 | Construction triples, nodes, edges and domain texts |

## Verify before extraction

Download the desired ZIPs into the repository root. The [manifest](statistics/archives_manifest.csv) records exact byte sizes and SHA-256 digests. Pass one or more downloaded ZIPs to the checker.

```sh
python scripts/verify_release.py ConSatQA-FB.zip ConSatQA-CM.zip ConSatQA-UD.zip
python scripts/verify_release.py ConSatQA-Resources.zip
```

The checker reads directly from each ZIP. It validates the checksum, partition metadata, sample rows, IDs and file references. It reports the two known empty answer fields. It does not evaluate whether a passage supports a claim.

## Extract

Each archive begins with `ConSatQA-Dataset/`. From a clone named `ConSatQA-Dataset`, run the following commands for the archives you downloaded. The parent directory is intentional.

```sh
python -m zipfile -e ConSatQA-FB.zip ..
python -m zipfile -e ConSatQA-CM.zip ..
python -m zipfile -e ConSatQA-UD.zip ..
python -m zipfile -e ConSatQA-Resources.zip ..
```

For a differently named clone or an older local data tree, extract into a new empty directory first. The benchmark files are under `ConSatQA-Dataset/data/ConSatQA-{FB,CM,UD}/`. Construction inputs are under `ConSatQA-Dataset/resources/ConSatQA-{FB,CM,UD}/`.

## Packaging revision of 16 December 2026

The two release tags now point to the revised documentation and sample layout. Use the [current manifest](statistics/archives_manifest.csv) to pin this packaging revision. Previous direct asset URLs and checksums have changed. The question IDs, wording, answer strings and evidence contents are preserved. The `dataset` column uses full subset names. Paths in normalized records resolve from the structure directory, and unavailable TXT references are blank. See the [schema](docs/schema.md) and [coverage audit](dataset_card.md#coverage-and-limitations).
