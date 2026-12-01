"""List Blocksync's finished marketing media on its review page."""

from collections import defaultdict
from dataclasses import dataclass
from html import escape
import json
from pathlib import Path
from urllib.parse import quote

from fgtools import media, proofs


@dataclass
class Variant:
    canvas: str
    alt: str
    files: list[Path]


def title(name):
    return name.replace('-', ' ').replace('_', ' ').capitalize()


def available(path, root):
    return path.is_file() and path.resolve().is_relative_to(root)


def read_variant(record_path, root, kind):
    if not available(record_path, root):
        return None
    try:
        record = json.loads(record_path.read_text(encoding='utf-8'))
    except (OSError, UnicodeError, ValueError):
        return None
    if not isinstance(record, dict):
        return None
    name = record_path.parent.name
    canvas = record.get('canvas')
    if record.get('format') != name or record.get('kind') != kind or not isinstance(canvas, str):
        return None
    # Safe-area and lattice renders have an extra suffix on the record stem.
    if record_path.stem != f'{media.slug("Blocksync")}_{name}_{canvas}':
        return None
    names = record.get('files')
    if not isinstance(names, list) or not names:
        return None
    files = []
    for filename in names:
        if not isinstance(filename, str) or Path(filename).name != filename:
            return None
        path = record_path.parent / filename
        if not available(path, root):
            return None
        files.append(path.relative_to(root))
    extensions = {path.suffix for path in files}
    expected = {'.png', '.pdf'} if kind == 'carousel' else {'.' + media.EXTENSION[kind]}
    if extensions != expected:
        return None
    return Variant(canvas, str(record.get('alt') or ''), files)


def url(path):
    return escape(quote(path.as_posix()))


def link(path, label, accessible_label):
    return f'<a href="{url(path)}" aria-label="{escape(accessible_label)}">{escape(label)}</a>'


def player(path, label):
    return (f'<video class="media-preview" controls playsinline preload="metadata" '
            f'src="{url(path)}" aria-label="{escape(label)}"></video>')


def format_group(name, kind, variants):
    heading = title(name)
    # A wide animation and a square still remain readable in a narrow column.
    preferred = 'landscape' if kind == 'video' else 'square'
    preview = next((v for v in variants if v.canvas == preferred), variants[0])
    asset = next(path for path in preview.files if path.suffix != '.pdf')
    label = f'{heading}, {preview.canvas}'
    if kind == 'video':
        visual = player(asset, label)
    else:
        visual = (f'<a href="{url(asset)}"><img class="media-preview" src="{url(asset)}" '
                  f'loading="lazy" alt="{escape(preview.alt or label)}"></a>')

    items = []
    for variant in variants:
        canvas = title(variant.canvas)
        if kind == 'carousel':
            pdf = next(path for path in variant.files if path.suffix == '.pdf')
            slides = [path for path in variant.files if path.suffix == '.png']
            item = link(pdf, f'{canvas} PDF', f'{heading}, {canvas} carousel PDF')
            slide_links = [link(path, str(i), f'{heading}, {canvas}, slide {i}')
                           for i, path in enumerate(slides, 1)]
            item += (f'<details><summary>{escape(canvas)} slides ({len(slides)})</summary>'
                     f'<div class="slide-links">{" ".join(slide_links)}</div></details>')
        elif len(variant.files) == 1:
            item = link(variant.files[0], canvas, f'{heading}, {canvas}')
        else:
            item = ' '.join(link(path, f'{canvas} {i}', f'{heading}, {canvas}, part {i}')
                            for i, path in enumerate(variant.files, 1))
        items.append(f'<li>{item}</li>')
    return (f'<article class="media-format"><h3>{escape(heading)}</h3>{visual}'
            f'<ul class="media-variants">{"".join(items)}</ul></article>')


def media_sections(root):
    root = Path(root).resolve()
    sections = []
    titles = {'images': 'Images', 'carousels': 'Carousels', 'videos': 'Marketing animations'}
    for folder, kind in media.FOLDERS.items():
        by_format = defaultdict(list)
        for record in sorted((root / 'media' / folder).glob('*/*.json')):
            variant = read_variant(record, root, kind)
            if variant:
                by_format[record.parent.name].append(variant)
        groups = [format_group(name, kind, variants) for name, variants in by_format.items()]
        if kind == 'video':
            clips = [path.relative_to(root) for path in proofs.animations(root) if available(path, root)]
            if clips:
                links = ''.join(f'<li>{link(clip, title(clip.stem), clip.stem)}</li>' for clip in clips)
                groups.append('<article class="media-format"><h3>X animations</h3>'
                              + player(clips[0], clips[0].stem)
                              + f'<ul class="media-variants">{links}</ul></article>')
        if groups:
            sections.append(f'<section class="media-section"><h2>{titles[folder]}</h2>{"".join(groups)}</section>')
    return ''.join(sections)
