cmake_minimum_required(VERSION 3.0.2)
project(eas_5022241022)

find_package(catkin REQUIRED COMPONENTS
  rospy
  std_msgs
  geometry_msgs
  sensor_msgs
  nav_msgs
  actionlib
  move_base_msgs
  message_generation
  tf
)

add_message_files(
  FILES
  ObstacleStatus.msg
)

add_service_files(
  FILES
  SetPatrol.srv
)

generate_messages(
  DEPENDENCIES
  std_msgs
)

catkin_package(
  CATKIN_DEPENDS
    rospy
    std_msgs
    geometry_msgs
    sensor_msgs
    nav_msgs
    actionlib
    move_base_msgs
    message_runtime
    tf
)

include_directories(
  ${catkin_INCLUDE_DIRS}
)
