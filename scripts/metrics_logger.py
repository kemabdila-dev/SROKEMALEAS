#!/usr/bin/env python3
import rospy, math
from nav_msgs.msg import Odometry
from eas_5022241022.msg import ObstacleStatus

class MetricsLogger:
    def __init__(self):
        self.prev = None
        self.total_dist = 0.0
        self.danger_count = 0
        rospy.Subscriber('/odom', Odometry, self.odom_cb)
        rospy.Subscriber('/obstacle_status', ObstacleStatus, self.obs_cb)
        rospy.Timer(rospy.Duration(5.0), self.report)

    def odom_cb(self, msg):
        x, y = msg.pose.pose.position.x, msg.pose.pose.position.y
        if self.prev is not None:
            self.total_dist += math.hypot(x - self.prev[0], y - self.prev[1])
        self.prev = (x, y)

    def obs_cb(self, msg):
        if msg.is_danger:
            self.danger_count += 1

    def report(self, _):
        rospy.loginfo(f"[METRICS] Jarak tempuh: {self.total_dist:.2f} m | Warning bahaya: {self.danger_count}")

if __name__ == '__main__':
    rospy.init_node('metrics_logger')
    MetricsLogger()
    rospy.spin()
