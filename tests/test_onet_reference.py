
from ml_engine.onet_reference import ONETReference


def test_dataset_loads():
    reference = ONETReference()
    assert len(reference.data) == 31821


def test_search_software():
    reference = ONETReference()
    results = reference.search_software("Microsoft Excel")

    assert len(results) > 0
    assert all(
        results["software_normalized"].str.contains(
            "microsoft excel",
            regex=False
        )
    )


def test_get_occupations():
    reference = ONETReference()
    occupations = reference.get_occupations("Microsoft Excel")

    assert isinstance(occupations, list)
    assert len(occupations) > 0
    assert "Chief Executives" in occupations


def test_hot_technologies():
    reference = ONETReference()
    results = reference.get_hot_technologies()

    assert len(results) > 0
    assert results["hot_technology"].all()


def test_in_demand_software():
    reference = ONETReference()
    results = reference.get_in_demand_software()

    assert len(results) > 0
    assert results["in_demand"].all()


def test_search_is_case_insensitive():
    reference = ONETReference()

    upper = reference.search_software("MICROSOFT EXCEL")
    lower = reference.search_software("microsoft excel")

    assert len(upper) == len(lower)


def test_empty_search():
    reference = ONETReference()
    results = reference.search_software("")

    assert len(results) == 0

def test_get_software_by_occupation():
    reference = ONETReference()

    results = reference.get_software_by_occupation(
        "Chief Executives"
    )

    assert len(results) > 0
    assert all(
        results["title"].str.contains(
            "Chief Executives",
            regex=False
        )
    )


def test_occupation_search_is_case_insensitive():
    reference = ONETReference()

    upper = reference.get_software_by_occupation(
        "CHIEF EXECUTIVES"
    )

    lower = reference.get_software_by_occupation(
        "chief executives"
    )

    assert len(upper) == len(lower)