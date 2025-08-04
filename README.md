# Automatic photo time tagging in EXIF using interpolation of key frames.

## Requirements

Requires `exiftool` on a unix symbol. Install by e.g. (on Mac)

```
brew install exiftool
```

## Setup
Set to key frames to interpolate between assuming the files in the folder are named `IMG_xxxx.jpg`, set two file numbers to act as key frames fro which the timestamps are known.
Note that the example has files above 10000 present.
Change in the code:

```
start_index = 9895
end_index = 10243
```
Change the two corresponding time stemps:

```
# year, month, day, hour (24-base), minute, second
start_time = datetime(2025, 7, 14, 10, 43, 0)  
end_time = datetime(2025, 7, 14, 11, 12, 0)  
# time offset (optional) can be set to None
tz_offset = "+04:00"
```


Chnage the range of file indeces to be renamed:
```
start_index_iterate = 9590
end_index_iterate = 10712
```

