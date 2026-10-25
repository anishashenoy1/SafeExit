"""Create a portable, credential-free snapshot of the complete project source."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent.parent
output = root / 'public' / 'safeexit-codebase.zip'
files = [root / name for name in (
    'package.json', 'package-lock.json', 'netlify.toml', 'drizzle.config.ts',
    'README.md', 'AGENTS.md', '.gitignore',
)]
for directory in ('public', 'db', 'netlify/functions', 'netlify/database/migrations', 'scripts'):
    files.extend(path for path in (root / directory).rglob('*') if path.is_file())
excluded_directories = {'node_modules', '.netlify', '.git', '__pycache__', '.venv', 'venv'}
with ZipFile(output, 'w', ZIP_DEFLATED) as archive:
    for path in sorted(set(files)):
        relative = path.relative_to(root)
        if (path == output or path.is_symlink()
                or any(part in excluded_directories for part in relative.parts)
                or path.name.startswith('.env')
                or path.suffix.lower() in {'.pem', '.key', '.p12', '.pfx', '.pyc'}):
            continue
        archive.write(path, Path('safeexit') / relative)
print('Created public/safeexit-codebase.zip')
