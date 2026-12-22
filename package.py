"""Build the public skill from an explicit allowlist, excluding local artifacts."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'LinkedIn jobs'
FILES = [
    'README.md', 'SKILL.md', 'scripts/policy.py', 'tests/test_skill.py',
    'examples/commands.md', 'examples/profile.example.json', 'examples/settings.example.json',
    *[f'references/{name}.md' for name in
      ('onboarding', 'linkedin', 'gmail', 'google-sheets', 'threads', 'personalization')],
    *[f'templates/{name}.md' for name in
      ('hr', 'employee', 'leader', 'followup', 'linkedin-referral', 'signature')],
]


def build():
    output = ROOT / 'linkedin-jobs.zip'
    payload = {}
    for name in FILES:
        path = SOURCE / name
        if path.resolve() != path:
            raise ValueError(f'Unexpected link at {name}')
        payload['linkedin-jobs/' + name] = path.read_bytes()
    with ZipFile(output, 'w') as archive:
        for name, data in sorted(payload.items()):
            entry = ZipInfo(name)
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
    with ZipFile(output) as archive:
        if {name: archive.read(name) for name in archive.namelist()} != payload:
            raise ValueError('Package verification failed')


if __name__ == '__main__':
    build()
