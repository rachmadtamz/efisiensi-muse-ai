# Contributing

Muse Essence stays small on purpose. Rules for changes:

1. **One function, one skill.** New behaviour goes into the skill that owns that
   function, or it does not go in.
2. **Every addition earns its place.** No artificial caps — on output or on the
   pack. But words are context: a pull request that only adds words needs a
   strong reason, and removing something weaker is preferred.
3. **Operational beats inspirational.** Prefer formats, defaults, and scaling
   rules ("state line format", "soft default ~120 words, exceed freely") over
   advice the model already knows. Never add hard caps on output, steps, or recall.
4. **No copied text** from source projects; distil in your own words and credit in
   ATTRIBUTION.md.
5. **Claims need evidence.** Update EVAL-RESULTS.md when you change behaviour;
   README may only claim what was measured.
6. Triggers in English and Indonesian where natural.
7. **Validate before submitting:** `python3 scripts/validate-pack.py` must
   pass; version stays consistent across README, badge, and CHANGELOG.
   See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
