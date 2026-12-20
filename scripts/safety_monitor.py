#!/usr/bin/env python3
import rospy, math
from sensor_msgs.msg import LaserScan
from eas_5022241022.msg import ObstacleStatus

class SafetyMonitor:
    def __init__(self):
        self.pub = rospy.Publisher('/obstacle_status', ObstacleStatus, queue_size=10)
        rospy.Subscriber('/scan', LaserScan, self.cb)
        self.threshold = rospy.get_param('~danger_dist', 0.35)

    def cb(self, msg):
        valid = [(r, i) for i, r in enumerate(msg.ranges)
                 if msg.range_min < r < msg.range_max and not math.isinf(r)]
        if not valid:
            return
        min_r, min_idx = min(valid, key=lambda x: x[0])
        out = ObstacleStatus()
        out.min_distance = min_r
        out.angle_deg = math.degrees(msg.angle_min + min_idx * msg.angle_increment)
        out.is_danger = (min_r < self.threshold)
        self.pub.publish(out)

if __name__ == '__main__':
    rospy.init_node('safety_monitor')
    SafetyMonitor()
    rospy.spin()
