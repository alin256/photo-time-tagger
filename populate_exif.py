import subprocess
from pathlib import Path
from datetime import datetime, timezone, timedelta
import re

def set_capture_time(file_path, capture_time, tz_offset=None):
    """
    Set DateTimeOriginal (and optionally OffsetTimeOriginal) for a single image.

    file_path: path to the image file
    capture_time: datetime object (must be aware if tz_offset is None)
    tz_offset: string like '+04:00' or '-02:00', optional
    """
    if capture_time.tzinfo is None and tz_offset:
        sign = 1 if tz_offset[0] != '-' else -1
        hours, minutes = map(int, tz_offset[1:].split(':'))
        capture_time = capture_time.replace(
            tzinfo=timezone(sign * timedelta(hours=hours, minutes=minutes))
        )

    exif_dt = capture_time.strftime("%Y:%m:%d %H:%M:%S")
    cmd = ["exiftool", "-overwrite_original", f"-DateTimeOriginal={exif_dt}"]

    if tz_offset:
        cmd.append(f"-OffsetTimeOriginal={tz_offset}")

    cmd.append(file_path)
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode == 0:
        print(f"{file_path}: {exif_dt}")

def interpolate_time(index, start_index, start_time, end_index, end_time):
    """
    Linearly interpolate capture time for a given image index.

    index: image number (e.g., 9500)
    start_index: first known image number
    start_time: datetime object for start_index
    end_index: second known image number
    end_time: datetime object for end_index
    """
    total_steps = end_index - start_index
    if total_steps == 0:
        raise ValueError("start_index and end_index cannot be the same")

    step_timedelta = (end_time - start_time) / total_steps
    estimated_time = start_time + (index - start_index) * step_timedelta
    return estimated_time

# Config
folder = "/path/to/folder"
start_index_iterate = 9590
end_index_iterate = 10712
start_index = 9895
end_index = 10243
# end_index = 10302
start_time = datetime(2025, 7, 14, 10, 43, 0)  # local time
end_time = datetime(2025, 7, 14, 11, 12, 0)  # local time
# end_time = datetime(2025, 7, 14, 11, 16, 0)    # local time
tz_offset = "+04:00"

# Process all matching files
pattern = re.compile(r"^IMG_(\d+)\.jpg$", re.IGNORECASE)
for idx in range(start_index_iterate, end_index_iterate):
    file_path_str = f"IMG_{idx}.jpg"
    t = interpolate_time(idx, start_index, start_time, end_index, end_time)
    set_capture_time(file_path_str, t, tz_offset)

