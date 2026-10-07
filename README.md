# awpack-community — agent packs from everyone else

[`awpack`](https://github.com/Aitherium/awpack) is the first-party shelf: packs Aitherium
builds and reviews. **This is the community shelf**: packs anyone can contribute, in the
same format, clearly labelled as not ours.

```bash
pip install awpack                       # or: pip install git+https://github.com/Aitherium/awpack
git clone https://github.com/Aitherium/awpack-community
AWPACK_SHELF=awpack-community/packs awpack list          # Packs on shelf (community)
AWPACK_SHELF=awpack-community/packs awpack show <id>     # read it first
AWPACK_SHELF=awpack-community/packs awpack install <id> --allow-community
```

## Why the extra flag

`packs/shelf.yaml` says `provenance: community`. awpack lists and shows these packs like
any other, but **refuses to install one until you pass `--allow-community`** — nobody at
Aitherium wrote or reviewed it, so the decision to run it is yours, made explicitly, after
you have read it. Same manifest, same installer; the only difference is who stands behind it.

## Contributing a pack

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: one directory under `packs/<id>/` with a
`pack.yaml` and a `README.md`, your own licence, and CI green.

## Licence

The repository scaffolding is Apache-2.0. **Each pack carries its own licence** in its
`pack.yaml` — read it before you install.
