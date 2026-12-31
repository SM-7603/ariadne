# Release checklist

## Before the commit
- [ ] `python3 tests/run_tests.py` ends with ALL GOOD
- [ ] Any change made to one edition's engine is made to the other too
- [ ] The `claude:search` meta still describes the page
- [ ] PROJECT-NOTES change log (Tested / Not tested / Found, not fixed), HISTORY and the handoff brief are updated
- [ ] New screenshots in `docs/journey/` are cropped and free of personal data

## Commit, tag, publish
- [ ] One commit per version; message = the change-log entry
- [ ] Shubham: tag `vX.Y` on `main` (Releases → Draft a new release → choose tag → Publish)
- [ ] Republish the artifacts if they should match

## Still owed
- [ ] Make the repo public (Shubham, decided 2026-12-09): Settings → General → Danger zone → Change visibility → Public. Pages on the free plan needs public.
- [ ] Turn on GitHub Pages (Settings → Pages → Deploy from branch → `main`, `/ (root)`)
- [x] Choose a licence: MIT (2026-12-09)
- [ ] Try both editions on a real phone
- [ ] Tags v0.1 to v0.6
- [ ] Run `python3 tests/run_tests.py` on v0.6 (expect 73/73): it was written without a browser at hand
- [ ] Try v0.6 on the phone and on a computer: threads, flights, paper colour fade, words arriving in the panel
- [ ] Try v0.5 on the phone: flick feel, framing on Sauron and Mount Doom, sheet growing as you scroll
