# EAS Sistem Robot Otonom — Robot Patroli Otonom TurtleBot3 (`eas_5022241022`)

Repositori ini berisi *source code*, konfigurasi, dan dokumentasi untuk **Evaluasi Akhir Semester (EAS) Sistem Robot Otonom** Gasal 2026/2027, Departemen Teknik Elektro, Institut Teknologi Sepuluh Nopember (ITS).

* **Nama:** Kemal Abdila Amri
* **NRP:** 5022241022
* **Dosen Pengampu:** Ardiar Diandra Putra Suharsono S.T., M.T.
* **Video Demo YouTube (maks. 5 menit):** https://youtu.be/6zGhSB8j7XU
* **Berkas Rosbag & Peta (Google Drive):** https://drive.google.com/drive/folders/1dqV_U2K-ehwkNtpXw5EiI4mnvu7qHAlE?usp=drive_link

---

## Struktur Repositori

```text
eas_5022241022/
├── CMakeLists.txt
├── package.xml
├── config/
│   └── patrol_points.yaml       # Koordinat titik patroli (frame map)
├── launch/
│   └── patrol.launch            # Launch utama navigasi & node kustom
├── msg/
│   └── ObstacleStatus.msg       # Custom message status rintangan LiDAR
├── srv/
│   └── SetPatrol.srv            # Custom service pemicu misi patroli
└── scripts/
    ├── safety_monitor.py        # Deteksi jarak rintangan terdekat (/scan -> /obstacle_status)
    ├── mission_manager.py       # Pengelola urutan goal navigasi (/start_patrol -> /move_base)
    ├── metrics_logger.py        # Pencatat jarak tempuh & jumlah peringatan bahaya
    └── pose_analysis.py         # Analisis konversi quaternion ke yaw & plot lintasan

Catatan: Berkas maps/ (map.pgm, map.yaml, map.png, mapping.bag, mission.bag) dan arsip lengkap eas_5022241022.zip juga tersedia pada tautan Google Drive di atas.

# Prasyarat & Spesifikasi Lingkungan 
Sistem Operasi: Ubuntu 20.04 LTS
ROS: ROS 1 Noetic Ninjemys
Paket Tambahan:
turtlebot3, turtlebot3_simulations, turtlebot3_navigation, turtlebot3_slam
gmapping, map_server, amcl, move_base
Python 3 dengan pustaka numpy, matplotlib, Pillow, dan PyYAML
Cara Instalasi
Clone repositori ini ke dalam folder src pada workspace Catkin kamu:
cd ~/catkin_ws/src
git clone [https://github.com/kemabdila-dev/SROKEMALEAS.git](https://github.com/kemabdila-dev/SROKEMALEAS.git) eas_5022241022
Pastikan seluruh skrip Python memiliki izin eksekusi:
chmod +x ~/catkin_ws/src/eas_5022241022/scripts/*.py
(Opsional) Jika folder maps/ belum ada di lokal, unduh map.pgm, map.yaml, mapping.bag, dan mission.bag dari tautan Google Drive lalu letakkan di ~/catkin_ws/src/eas_5022241022/maps/.
Build workspace dan lakukan source:
cd ~/catkin_ws
catkin_make
source devel/setup.bash

# Cara Menjalankan
1. Pemetaan dengan SLAM (gmapping)
export TURTLEBOT3_MODEL=burger
roslaunch turtlebot3_gazebo turtlebot3_house.launch
# Di terminal baru:
roslaunch turtlebot3_slam turtlebot3_slam.launch slam_methods:=gmapping
# Di terminal baru:
rosrun turtlebot3_teleop turtlebot3_teleop_key
# Menyimpan peta:
rosrun map_server map_saver -f ~/catkin_ws/src/eas_5022241022/maps/map
2. Misi Navigasi & Patroli Otonom
Jalankan simulasi Gazebo (turtlebot3_house):
export TURTLEBOT3_MODEL=burger
roslaunch turtlebot3_gazebo turtlebot3_house.launch
Di terminal baru, jalankan sistem navigasi dan seluruh node kustom:
export TURTLEBOT3_MODEL=burger
roslaunch eas_5022241022 patrol.launch
Sesuaikan posisi awal robot di RViz menggunakan 2D Pose Estimate.
Di terminal baru, picu misi patroli melalui service /start_patrol:
rosservice call /start_patrol "start: true"
Setelah seluruh titik (ruang_1 → ruang_2 → ruang_3 → ruang_4 → home) tercapai, terminal akan menampilkan:
success: True
message: "Patroli selesai."
3. Analisis Pose & Plot Lintasan (Soal 5)

Untuk mengekstrak perbandingan yaw manual vs euler_from_quaternion dan membuat grafik lintasan /odom vs /amcl_pose dari mission.bag:

python3 ~/catkin_ws/src/eas_5022241022/scripts/pose_analysis.py
Hasil Utama Misi
Total Jarak Tempuh: 48,23 m
Jumlah Peringatan Bahaya (is_danger): 115
Durasi mission.bag: 841 s (~14 menit 1 detik)
Selisih Maksimal Yaw Manual vs tf: 3,47e-18 rad
