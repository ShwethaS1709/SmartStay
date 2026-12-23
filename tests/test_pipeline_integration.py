
import pandas as pd

import python.run_smartstay_pipeline as pipeline


def create_test_dataset(file_path, duplicate_ids=False):

    if duplicate_ids:
        ids = [1001, 1001]
    else:
        ids = [1001, 1002, 1003]

    df = pd.DataFrame({
        "id": ids,
        "price": ["$100.00", "$120.00"] if duplicate_ids
                 else ["$100.00", None, "$50.00"],
        "review_scores_rating": [4.5, 4.8] if duplicate_ids
                                else [4.5, 4.8, 0],
        "accommodates": [2, 3] if duplicate_ids
                        else [2, 3, 1]
    })

    df.to_csv(file_path, index=False, compression="gzip")


def configure_pipeline(monkeypatch, tmp_path, raw_file):
    
    # Create temporary output directories
    for directory in [
        "processed",
        "curated",
        "quarantine",
        "reports"
    ]:
        (tmp_path / directory).mkdir(
            parents=True,
            exist_ok=True
        )

    monkeypatch.setattr(pipeline, "RAW_FILE", str(raw_file))

    monkeypatch.setattr(
        pipeline, "CLEANED_FILE",
        str(tmp_path / "processed" / "cleaned.csv")
    )

    monkeypatch.setattr(
        pipeline, "VALID_FILE",
        str(tmp_path / "curated" / "valid.csv")
    )

    monkeypatch.setattr(
        pipeline, "QUARANTINE_FILE",
        str(tmp_path / "quarantine" / "invalid.csv")
    )

    monkeypatch.setattr(
        pipeline, "QUALITY_REPORT_FILE",
        str(tmp_path / "reports" / "quality.csv")
    )


def test_pipeline_success(monkeypatch, tmp_path):

    raw_file = tmp_path / "valid_dataset.csv.gz"

    create_test_dataset(raw_file)

    configure_pipeline(monkeypatch, tmp_path, raw_file)

    result = pipeline.run_pipeline()

    assert result is True

    valid_df = pd.read_csv(pipeline.VALID_FILE)
    quarantine_df = pd.read_csv(pipeline.QUARANTINE_FILE)
    report = pd.read_csv(pipeline.QUALITY_REPORT_FILE)

    assert len(valid_df) == 3
    assert len(quarantine_df) == 0
    assert len(report) == 7


def test_pipeline_stops_on_critical_failure(
    monkeypatch, tmp_path
):

    raw_file = tmp_path / "duplicate_dataset.csv.gz"

    create_test_dataset(raw_file, duplicate_ids=True)

    configure_pipeline(monkeypatch, tmp_path, raw_file)

    result = pipeline.run_pipeline()

    assert result is False

    valid_df = pd.read_csv(pipeline.VALID_FILE)
    quarantine_df = pd.read_csv(pipeline.QUARANTINE_FILE)

    assert len(valid_df) == 0
    assert len(quarantine_df) == 2

    assert quarantine_df["quarantine_reason"].str.contains(
        "Duplicate listing ID"
    ).all()
