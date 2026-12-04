import pandas as pd
from pipeline import extract, transform, load


def sample_data():
    return pd.DataFrame({
        "species": ["Adelie", "Adelie", "Gentoo"],
        "island": ["Dream", "Dream", "Biscoe"],
        "bill_length_mm": [39, 40, 45],
        "bill_depth_mm": [18, 19, 15],
        "flipper_length_mm": [180, 190, 210],
        "body_mass_g": [3000, 4000, 5000]
    })


def test_extract(tmp_path):
    path = tmp_path / "input.csv"
    sample_data().to_csv(path, index=False)

    result = extract(path)

    assert len(result) == 3
    assert list(result.columns) == list(sample_data().columns)


def test_transform():
    result = transform(sample_data())
    adelie = result[result["species"] == "Adelie"].iloc[0]

    assert adelie["average_mass_kg"] == 3.5
    assert adelie["penguin_count"] == 2


def test_missing_and_invalid_data():
    data = sample_data()
    data.loc[0, "body_mass_g"] = None
    data.loc[1, "body_mass_g"] = -100

    result = transform(data)

    assert result["penguin_count"].sum() == 1
    assert result.iloc[0]["species"] == "Gentoo"
    assert result.iloc[0]["average_mass_kg"] == 5.0


def test_load(tmp_path):
    path = tmp_path / "summary.csv"
    summary = transform(sample_data())

    load(summary, path)

    assert path.exists()
    pd.testing.assert_frame_equal(pd.read_csv(path), summary)


def test_complete_pipeline(tmp_path):
    input_path = tmp_path / "input.csv"
    output_path = tmp_path / "summary.csv"

    sample_data().to_csv(input_path, index=False)

    raw = extract(input_path)
    summary = transform(raw)
    load(summary, output_path)

    expected = pd.DataFrame({
        "species": ["Adelie", "Gentoo"],
        "island": ["Dream", "Biscoe"],
        "average_mass_kg": [3.5, 5.0],
        "penguin_count": [2, 1]
    })

    pd.testing.assert_frame_equal(
        pd.read_csv(output_path), expected
    )