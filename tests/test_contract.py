import os, csv, pathlib, pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent

def test_templates_exist():
    templates = ROOT / "templates"
    assert templates.is_dir(), "templates/ directory missing"
    md_files = list(templates.glob("*.md"))
    assert len(md_files) >= 2, f"Expected ≥2 templates, found {len(md_files)}"
    for f in md_files:
        assert f.stat().st_size > 100, f"{f.name} is too small"

def test_data_files():
    data = ROOT / "data"
    assert data.is_dir(), "data/ directory missing"
    csv_files = list(data.glob("*.csv"))
    assert len(csv_files) >= 1, f"Expected ≥1 CSV, found {len(csv_files)}"
    for f in csv_files:
        with open(f, newline="") as fh:
            reader = csv.DictReader(fh)
            rows = list(reader)
            assert len(rows) >= 1, f"{f.name} has no data rows"
            assert len(reader.fieldnames) >= 3, f"{f.name} has too few columns"

def test_outputs_directory():
    outputs = ROOT / "outputs"
    outputs.mkdir(exist_ok=True)
    assert outputs.is_dir()
