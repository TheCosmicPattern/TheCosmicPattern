# Contribute a case, a proof or a repair

[Open work across repositories](https://github.com/users/TheCosmicPattern/projects/2/views/2) · [Who's working on what](https://github.com/users/TheCosmicPattern/projects/2/views/3) · [Share a new example or problem](https://github.com/TheCosmicPattern/TheCosmicPattern/issues/new?template=example.yml)

**No checkout needed.** Pick an issue and follow its example. A comment with the exact input, what you expected, what happened and a link to the passage can settle a concrete question. If the work is already underway, try an independent case or review the proposed change.

For example, [a keyboard question](https://github.com/TheCosmicPattern/TheCosmicPattern/issues/13) led to [a working prediction tool](https://github.com/TheCosmicPattern/TheCosmicPattern/pull/15). Try [Digits & gaps](https://thecosmicpattern.github.io/TheCosmicPattern/#allReductions) at 3, then at 8. Why does a remainder vanish in both cases? [Share an explanation](https://github.com/TheCosmicPattern/TheCosmicPattern/issues/16).

## Send a change

Use a branch in a fork of the repository containing the proof or program. Follow its local instructions. In this repository, edit the [experiment](docs/index.html), [worked reasoning](RESEARCH.md) or [Atlas](ATLAS.md) where the result is used. Show a case that works and one that would catch the mistake. Keep assumptions, limitations and attribution with the result.

**Every part of the presentation can participate.** Use the [presentation-accountability skill](plugins/presentation-accountability/skills/presentation-accountability/SKILL.md) when reading or modifying a claim, notation, example, test or layout. Keep the exact source; investigate the role of wording, scope, typography, spaces and other arrangements in the actual scene, including effects in unchanged passages elsewhere. Return the mathematical consequence where it participates. No checkout or special tool is required for this review. The field of fields is the reciprocal boundedness of the actual mathematical, linguistic, material, computational and evidential activity, including this contribution; the skill is its working source, not a checklist imposed on otherwise separate subjects. See the [native arithmetic, waves and heating investigation](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md).

For agent-assisted work, this repository supplies the [presentation-accountability plugin](plugins/presentation-accountability/plugin.json) through its [repo marketplace](.agents/plugins/marketplace.json) and [repo configuration](.codex/config.toml). In a compatible desktop client, open a clone of this repository, refresh the local plugin marketplace and verify the skill is available; install or enable it if prompted. To use it from other checkouts, install it in your personal marketplace or follow the linked skill directly. The [OpenAI packaging instructions](https://developers.openai.com/plugins/build/plugins#install-a-local-plugin-manually) describe local and personal marketplaces. Existing external plugins are not silently replaced.

The optional review tool can replay its independent finite spacing and byte-coverage tests with `node plugins/presentation-accountability/skills/presentation-accountability/scripts/presentation-review.mjs --self-test`; its output identifies literal evidence and declared relationships requiring review, not mathematical truth.

Run these from a full clone of this repository with Python 3.12. The first command compares earlier Git revisions. If you changed the Atlas, identify the changed passages and update [their audit](ATLAS_AUDIT.md) with the comparison.

```sh
python3 -B tools/check_atlas_audit.py
python3 -BO tools/check_interface_join.py
python3 -B tools/check_relational_returns.py
```

Open a pull request against `main`. Link the task, include the checks and explain what remains unresolved. Use `Closes #13` only for a complete fix and `Refs #5` for the wider question. Put review history and [run links](https://github.com/TheCosmicPattern/TheCosmicPattern/actions/workflows/atlas.yml) in GitHub. Share only public evidence.
