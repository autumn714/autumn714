"""Restore the hidden Tech Stack using only files kept in this repository."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HIDDEN = '<!-- TECH_STACK:HIDDEN -->'
START = '<!-- TECH_STACK_BACKUP:START -->'
END = '<!-- TECH_STACK_BACKUP:END -->'
ABOUT_LINK = '  <a href="#about-me">About Me</a> ·\n'
STACK_LINK = '  <a href="#tech-stack">Tech Stack</a> ·\n'


def restore(readme, backup):
    if readme.count(HIDDEN) != 1:
        raise ValueError('Expected one hidden Tech Stack placeholder; no changes made.')
    if backup.count(START) != 1 or backup.count(END) != 1:
        raise ValueError('Expected one Tech Stack backup block; no changes made.')
    begin = backup.index(START) + len(START) + 1
    end = backup.index(END)
    section = backup[begin:end].replace('../assets/stack/', './assets/stack/')
    if not section.startswith('### Tech Stack\n') or section.count('<img ') != 49:
        raise ValueError('The saved Tech Stack differs from the expected backup.')
    if readme.count(ABOUT_LINK) != 1 or '#tech-stack' in readme:
        raise ValueError('Profile navigation has changed; review it before restoring.')
    # The hidden placeholder is followed by the same blank line as the section.
    output = readme.replace(HIDDEN + '\n\n', section, 1)
    return output.replace(ABOUT_LINK, ABOUT_LINK + STACK_LINK, 1)


def main():
    readme_path = ROOT / 'README.md'
    output = restore(
        readme_path.read_text(encoding='utf-8'),
        (ROOT / 'profile/tech-stack-backup.md').read_text(encoding='utf-8'),
    )
    readme_path.write_text(output, encoding='utf-8')
    print('Restored the Tech Stack and navigation link. Commit and push README.md to publish.')


if __name__ == '__main__':
    main()
