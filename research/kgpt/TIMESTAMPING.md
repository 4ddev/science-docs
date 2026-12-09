# KGPT: independent provenance and timestamp policy

## Three separate claims

1. **Original source date**: dates inside a manuscript, ZIP/PDF metadata, and Git `AuthorDate` are preserved *as source evidence*. By themselves they cannot prove the file existed at that time.
2. **Git source history**: exact GitLab SHAs and authenticated paths may be published separately. `git cherry-pick -x` keeps the original author and author date but creates a new SHA and a new committer date. It does not import a May 2026 Git commit if none exists.
3. **Third-party timestamp**: GitHub Actions generates a signed Sigstore artifact attestation for the public file digest manifest. OpenTimestamps additionally produces a receipt intended to be anchored to Bitcoin. This proves the bytes existed no later than the independently established attestation/anchoring event, **not** that the original research was created on the file's stated internal date.

## Public workflow

On pushes to `main` affecting `research/kgpt/`, the workflow verifies the public source files, writes a deterministic `provenance/PROVENANCE.json` and `SHA256SUMS`, creates a GitHub `actions/attest@v4` Sigstore attestation, and requests an OpenTimestamps receipt. Both the hashes and the receipt are downloaded from the Actions run artifacts; the `.ots` starts **pending**, not yet independently Bitcoin-confirmed. Download and store the files durably, e.g. in a reviewed release alongside the exact source version. GitHub Actions artifacts are not a permanent archive.

The original KGPT v1.4 PDF is recognized only at `research/kgpt/history/2026-05-03-v1.4/main.pdf` and compared byte-for-byte with its audited hash. The workflow reports if it is absent. It does **not** claim to have independently authenticated the date 3 May 2026.

## Independent verification

From the GitHub Actions run artifact downloaded into the root of the **matching commit checkout**:

```sh
sha256sum --check provenance/SHA256SUMS
gh attestation verify provenance/PROVENANCE.json --repo 4ddev/science-docs
```

For an OpenTimestamps receipt, install `opentimestamps-client` and run:

```sh
ots upgrade provenance/PROVENANCE.json.ots
ots info provenance/PROVENANCE.json.ots
ots verify provenance/PROVENANCE.json.ots
```

For strongest independent `ots verify`, operate a Bitcoin Core node; otherwise use a verifier that transparently states its block-data trust assumptions. The pending receipt alone is **not yet an independently Bitcoin-verified timestamp**. Only upgraded confirmed proofs should be described as anchored.

To verify the historical original PDF once published:

```sh
printf '%s  %s\n' \
 'df916220550f79cd03403b97d41f72f090c47b430deefda2f08db64e49771b6b' \
 'research/kgpt/history/2026-05-03-v1.4/main.pdf' | sha256sum -c -
```

No date is backdated. We recommend reviewed PRs, protected `main`, signed commits/tags, and a permanent release/DOI for major KGPT milestones. The proof concerns **existence of specific bytes**, not correctness, priority, or mathematical proof of the stated research results.
