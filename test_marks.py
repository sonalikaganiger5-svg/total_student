from marks import calculate_result

def test_total_and_percentage():
    total, percentage, result, eligibility = calculate_result("Ravi", [80, 70, 65, 90, 75])
    assert total == 380
    assert percentage == 76.0

def test_result():
    total, percentage, result, eligibility = calculate_result("Ravi", [80, 70, 65, 90, 75])
    assert result == "Pass"

def test_eligibility():
    total, percentage, result, eligibility = calculate_result("Ravi", [50, 55, 60, 65, 50])
    assert eligibility == "Ineligible"