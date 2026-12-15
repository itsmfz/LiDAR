<p align="center">
  <img src="docs/assets/banner.svg" alt="LiDAR Capture — Sensor logging · Python · RPLIDAR · MPU-6050" width="100%">
</p>

<p align="center"><strong>Record a laser sweep on its own or capture motion readings alongside it.</strong></p>

<p align="center">
  <a href="#quick-start">Quick start</a> &nbsp;·&nbsp; <a href="#capture-modes">Capture modes</a> &nbsp;·&nbsp; <a href="Data/">Sample data</a> &nbsp;·&nbsp; <a href="LICENSE">License</a>
</p>

---

## Quick start

To inspect a scan without hardware, open the [sample readings](Data/lidar_dataa.csv). The [cross section](Data/crossSection.csv) and [interpolated data](Data/interpolatedData.csv) are available separately.

For a new recording, use a Python 3 environment with a compatible `rplidar` module. The threaded recorder also imports `mpu6050`. Check the serial port and change every `desktop_folder` to a writable local directory before running either script. Choose a fresh output location to avoid overwriting a previous capture.

## Capture modes

| Recorder | Default window | Output |
| --- | --- | --- |
| [RPLidar.py](RPLidar.py) | 120 seconds | A single scan log with timestamps, quality, angle, distance and Cartesian coordinates |
| [Multithreading.py](Multithreading.py) | 10 seconds | Separate laser and motion CSV files recorded concurrently |

```sh
python3 RPLidar.py
```

For paired sensors, run `python3 Multithreading.py` instead. Align the two streams by timestamp rather than row number because the devices can sample at different rates.

## Credits

[RPLidar.py](RPLidar.py) credits Gopal Pokharel for the MSD project. See the [repository license](LICENSE) for terms.
