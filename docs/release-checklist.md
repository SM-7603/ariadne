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
- [ ] (On hold, Shubham 2026-12-08: stays private for now) Make the repo public (Settings → General → Danger zone → Change visibility → Public). Claude can only create private repos, and Pages on the free plan needs public.
- [ ] Turn on GitHub Pages (Settings → Pages → Deploy from branch → `main`, `/ (root)`)
- [ ] Choose a licence
- [ ] Try both editions on a real phone
- [ ] Tags v0.1 to v0.4
