from app.storage import build_s3_key, create_signed_url


def test_build_s3_key_and_url():
    key = build_s3_key("stu-101", "transcript.pdf")
    assert key == "students/stu-101/transcript.pdf"
    url = create_signed_url(key)
    assert "campusflow-docs" in url["url"]
