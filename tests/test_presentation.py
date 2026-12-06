from html import escape
from pathlib import Path

from himalayaiq.catalog import image_credits
from himalayaiq.presentation import hero_html


def test_hero_credits_local_photo_and_nepali_language():
    credits = image_credits()
    markup = hero_html(credits)
    assert 'data:image/jpeg;base64,' in markup
    assert 'lang="ne"' in markup
    assert 'हिमालयको यात्रा' in markup
    for field in ('author', 'source_url', 'license_url', 'caption'):
        assert escape(credits['poon-hill'][field], quote=True) in markup


def test_hero_remains_usable_without_photo():
    markup = hero_html({})
    assert 'HimalayaIQ' in markup
    assert '<img' not in markup
    assert 'Photo:' not in markup


def test_hero_handles_photo_disappearing_after_validation(monkeypatch, tmp_path):
    from himalayaiq import presentation
    monkeypatch.setattr(presentation, 'photo_path', lambda *args: tmp_path / 'gone.jpg')
    assert '<img' not in hero_html(image_credits())


def test_asset_paths_match_case_for_linux():
    root = Path(__file__).resolve().parent.parent
    paths = [record['file'] for record in image_credits().values()]
    paths += ['data/treks.json', 'himalayaiq/styles.css', '.streamlit/config.toml', 'app.py']
    for relative in paths:
        current = root
        for part in Path(relative).parts:
            assert part in {child.name for child in current.iterdir()}
            current = current / part
        assert current.is_file()
