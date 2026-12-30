# Contribute a case, a proof or a repair

[Open work across repositories](https://github.com/users/TheCosmicPattern/projects/2/views/2) · [Who's working on what](https://github.com/users/TheCosmicPattern/projects/2/views/3) · [Share a new example or problem](https://github.com/TheCosmicPattern/TheCosmicPattern/issues/new?template=example.yml)

**No checkout needed.** Pick an issue and follow its example. A comment with the exact input, what you expected, what happened and a link to the passage can settle a concrete question. If the work is already underway, try an independent case or review the proposed change.

For example, [a keyboard question](https://github.com/TheCosmicPattern/TheCosmicPattern/issues/13) led to [a working prediction tool](https://github.com/TheCosmicPattern/TheCosmicPattern/pull/15). Try [Digits & gaps](https://thecosmicpattern.github.io/TheCosmicPattern/#allReductions) at 3, then at 8. Why does a remainder vanish in both cases? [Share an explanation](https://github.com/TheCosmicPattern/TheCosmicPattern/issues/16).

## Send a change

Use a branch in a fork of the repository containing the proof or program. Follow its local instructions. In this repository, edit the [experiment](docs/index.html), [worked reasoning](RESEARCH.md) or [Atlas](ATLAS.md) where the result is used. Show a case that works and one that would catch the mistake. Keep assumptions, limitations and attribution with the result.

**Review a passage in context.** Quote the wording or notation that led to your inference. Check the labels, spacing and neighboring examples against the proof or the running program. For example, a force sensor reads zero both on a resting string and while a matched damper absorbs a pulse. Which end was measured? What would a returning echo establish? If a missing qualification changes the answer, repair the claim where it is used. [String experiment and its physical assumptions](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md).

When you connect two subjects, tell us what knowing the first lets someone understand about the second. Give any new assumption at the point where it matters. Read the revised passage with the links covered, then follow each link and check what it supplies. A proof should make sense on its own. An optional comparison belongs where it helps explain a particular consequence. [Google's guide to paragraphs](https://developers.google.com/tech-writing/one/paragraphs) · [Diátaxis on explanation](https://diataxis.fr/explanation/).

## Review tools

The [presentation-accountability skill](plugins/presentation-accountability/skills/presentation-accountability/SKILL.md) describes how changes in notation, layout, computation or evidence can affect one another, including in passages that kept their wording. The method calls these mutual constraints a “field of fields.” You can follow it in a browser.

For agent-assisted work, this repository supplies the [presentation-accountability plugin](plugins/presentation-accountability/plugin.json) through its [repo marketplace](.agents/plugins/marketplace.json) and [repo configuration](.codex/config.toml). In a compatible desktop client, open a clone of this repository, refresh the local plugin marketplace and verify the skill is available; install or enable it if prompted. To use it from other checkouts, install it in your personal marketplace or follow the linked skill directly. The [OpenAI packaging instructions](https://developers.openai.com/plugins/build/plugins#install-a-local-plugin-manually) describe local and personal marketplaces. Existing external plugins are not silently replaced.

Run `node plugins/presentation-accountability/skills/presentation-accountability/scripts/presentation-review.mjs --self-test` for the tool's finite spacing and byte-coverage checks. A passing check tells you which material the tool inspected. Use the source to judge the mathematical claim.

## Verify and submit

Use a full clone and Python 3.12. The first check compares earlier Git revisions. If you changed the Atlas, identify the affected passages and update [their audit](ATLAS_AUDIT.md). The next checks compare joint assignments, examples across subjects and the [visits needed to recover a route](RESEARCH.md#can-one-schedule-serve-both).

```sh
python3 -B tools/check_atlas_audit.py
python3 -BO tools/check_interface_join.py
python3 -B tools/check_relational_returns.py
python3 -IB -W error tools/check_joint_readings.py
```

Open a pull request against `main`. Link the task, include the checks and explain what remains unresolved. Use `Closes #13` only for a complete fix and `Refs #5` for the wider question. Put review history and [run links](https://github.com/TheCosmicPattern/TheCosmicPattern/actions/workflows/atlas.yml) in GitHub. Share only public evidence.
