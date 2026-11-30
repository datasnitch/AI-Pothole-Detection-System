from app import classify_severity, parse_coordinate, summarize_detections


class FakeScalar:
    def __init__(self, value):
        self.value = value

    def item(self):
        return self.value


class FakeCoordinates:
    def __init__(self, values):
        self.values = values

    def tolist(self):
        return self.values


class FakeBox:
    def __init__(self, class_id, confidence, coordinates):
        self.cls = [FakeScalar(class_id)]
        self.conf = [FakeScalar(confidence)]
        self.xyxy = [FakeCoordinates(coordinates)]


class FakeResult:
    orig_shape = (1000, 1000)
    names = {0: "Drain Hole", 1: "Pothole", 2: "Sewer Cover"}

    def __init__(self, boxes):
        self.boxes = boxes


def test_parse_coordinate_accepts_valid_values():
    assert parse_coordinate("18.5204", -90, 90) == 18.5204
    assert parse_coordinate("73.8567", -180, 180) == 73.8567


def test_parse_coordinate_rejects_empty_invalid_and_out_of_range_values():
    assert parse_coordinate(None, -90, 90) is None
    assert parse_coordinate("", -90, 90) is None
    assert parse_coordinate("not-a-number", -90, 90) is None
    assert parse_coordinate("NaN", -90, 90) is None
    assert parse_coordinate("91", -90, 90) is None
    assert parse_coordinate("181", -180, 180) is None


def test_classify_severity_uses_relative_box_area():
    assert classify_severity([0, 0, 100, 100], 1000, 1000) == "Small"
    assert classify_severity([0, 0, 200, 200], 1000, 1000) == "Medium"
    assert classify_severity([0, 0, 300, 300], 1000, 1000) == "Large"


def test_summary_counts_only_pothole_class_as_potholes():
    result = FakeResult(
        [
            FakeBox(0, 0.95, [0, 0, 200, 200]),
            FakeBox(1, 0.85, [100, 100, 300, 300]),
            FakeBox(2, 0.90, [400, 400, 500, 500]),
        ]
    )

    summary = summarize_detections(result)

    assert summary["total_detections"] == 3
    assert summary["pothole_count"] == 1
    assert summary["class_counts"] == {
        "Drain Hole": 1,
        "Pothole": 1,
        "Sewer Cover": 1,
    }
    assert summary["overall_severity"] == "Medium"
    assert summary["priority"] == "Medium"
    assert summary["average_confidence"] == 90.0


def test_summary_handles_no_detections():
    summary = summarize_detections(FakeResult([]))

    assert summary["total_detections"] == 0
    assert summary["pothole_count"] == 0
    assert summary["overall_severity"] == "None"
    assert summary["priority"] == "No Pothole"
    assert summary["repair_cost"] == "Not estimated"
    assert summary["average_confidence"] == 0.0
