# Contributing a community pack

1. Copy `packs/hello-community/` to `packs/<your-id>/` (lowercase, `-` allowed). The
   directory name **is** the pack id.
2. Edit `pack.yaml`. Required: `id` (must equal the directory), `version`, `summary`
   (one sentence, no marketing), `status` (`published` | `preview`), `licence` (an SPDX id).
3. Every name in `tools:` must be a tool your pack actually registers. A declared tool that
   binds to nothing is a capability the pack advertises and cannot provide.
4. Replace the README with what the pack does, for a stranger, in one screen.
5. Open a pull request. CI must be green: it runs `awpack list` and `awpack show` over the
   whole shelf, so a pack that cannot be read cannot merge.

Rules that keep this shelf honest:

- **Never edit `packs/shelf.yaml`.** It says `community`, and a PR that changes it is closed.
- No secrets, no binaries you did not build, no network calls at install time.
- Merging here means "it is well-formed", **not** "Aitherium reviewed its behaviour". That is
  exactly what `--allow-community` asks you to acknowledge.
