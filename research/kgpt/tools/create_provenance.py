#!/usr/bin/env python3
"""Create a deterministic, locally verifiable manifest of public KGPT research.

The manifest certifies bytes committed to this checkout. Historical dates found
in source documents are NOT attested creation times. No external dependencies.
"""
import argparse
import hashlib
import json
import os
import pathlib
import subprocess
import sys

HISTORICAL_PDF = pathlib.Path('research/kgpt/history/2026-05-03-v1.4/main.pdf')
HISTORICAL_PDF_SHA256 = 'df916220550f79cd03403b97d41f72f090c47b430deefda2f08db64e49771b6b'
ORIGINAL_ARCHIVE_SHA256 = 'aa95f01e858d2448bc568f0d6584e9575b4abe6db6c1ae444b68ddbf05f4e3fd'


def git(*args):
    return subprocess.check_output(['git', *args], text=True).strip()


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='provenance')
    args = parser.parse_args()
    root = pathlib.Path('research/kgpt')
    if not root.is_dir():
        sys.exit('research/kgpt does not exist')
    paths = sorted((p for p in root.rglob('*') if p.is_file()), key=lambda p: p.as_posix())
    if not paths:
        sys.exit('No KGPT research files found')
    # Do not allow symlink substitution in the attested file set.
    for p in root.rglob('*'):
        if p.is_symlink():
            sys.exit(f'Symlink is not allowed in public KGPT provenance: {p}')
    files = []
    for p in paths:
        files.append({'path': p.as_posix(), 'sha256': digest(p), 'size': p.stat().st_size})
    historical_pdf = {
        'expected_path': HISTORICAL_PDF.as_posix(),
        'expected_sha256': HISTORICAL_PDF_SHA256,
        'original_archive_expected_sha256': ORIGINAL_ARCHIVE_SHA256,
        'source_document_date': '2026-05-03',
        'source_date_is_independently_verified': False,
        'file_in_public_checkout': HISTORICAL_PDF.exists(),
    }
    if HISTORICAL_PDF.exists():
        actual = digest(HISTORICAL_PDF)
        if actual != HISTORICAL_PDF_SHA256:
            sys.exit(f'Historical PDF checksum mismatch: {actual}')
        historical_pdf['byte_identity_verified'] = True
    else:
        historical_pdf['byte_identity_verified'] = False
        print('NOTICE: Historical v1.4 PDF is not in this checkout; no byte-level verification.', file=sys.stderr)
    source = {
        'schema_version': 1,
        'purpose': 'hash the public KGPT research checkout and bind it to its real Git commit',
        'repository': '4ddev/science-docs',
        'git': {
            'commit': git('rev-parse', 'HEAD'),
            'tree': git('rev-parse', 'HEAD^{tree}'),
            'author_date_claim_in_git': git('show', '-s', '--format=%aI', 'HEAD'),
            'committer_date_claim_in_git': git('show', '-s', '--format=%cI', 'HEAD'),
        },
        'historical_kgpt_v1_4': historical_pdf,
        'verification_limit': (
            'Hashes verify exact file bytes. Git author/committer dates are repository metadata, '
            'not independently certified historical dates. New Sigstore and OpenTimestamps '
            'attestations establish evidence only at their later actual issuance or anchoring.'
        ),
        'files': files,
    }
    out = pathlib.Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    (out / 'PROVENANCE.json').write_text(json.dumps(source, sort_keys=True, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    (out / 'SHA256SUMS').write_text(''.join(f"{f['sha256']}  {f['path']}\n" for f in files), encoding='utf-8')
    print(f"Verified/recorded {len(files)} public files at {source['git']['commit']}")
    print(f"Original 2026-05-03 PDF in repository: {historical_pdf['file_in_public_checkout']}")


if __name__ == '__main__':
    main()
