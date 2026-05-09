import pytest

from roomba980 import decode_bumps, drive_packet, main


def test_decode_bumps_empty():
    assert decode_bumps(0) == []


def test_decode_bumps_combined_flags():
    assert decode_bumps(0x03) == ["bump-right", "bump-left"]


def test_drive_packet_allows_straight_motion():
    assert drive_packet(100, 32767) == bytes([137, 0, 100, 127, 255])


def test_drive_packet_rejects_unsafe_velocity():
    with pytest.raises(ValueError, match="velocity"):
        drive_packet(501, 32767)


def test_drive_packet_rejects_out_of_range_radius():
    with pytest.raises(ValueError, match="radius"):
        drive_packet(100, 3000)


def test_version_option(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["--version"])

    assert excinfo.value.code == 0
    assert "0.1.0" in capsys.readouterr().out
