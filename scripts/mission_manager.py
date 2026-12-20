#!/usr/bin/env python3
import rospy, actionlib
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal
from tf.transformations import quaternion_from_euler
from eas_5022241022.srv import SetPatrol, SetPatrolResponse

class MissionManager:
    def __init__(self):
        self.client = actionlib.SimpleActionClient('move_base', MoveBaseAction)
        rospy.loginfo("Menunggu action server move_base...")
        self.client.wait_for_server()
        self.points = rospy.get_param('~patrol_points', [])
        self.active = False
        rospy.Service('/start_patrol', SetPatrol, self.handle_srv)
        rospy.loginfo("Siap. Panggil service /start_patrol atau auto_start.")
        if rospy.get_param('~auto_start', False):
            self.run_patrol()

    def handle_srv(self, req):
        if req.start and not self.active:
            self.run_patrol()
            return SetPatrolResponse(True, "Patroli selesai.")
        return SetPatrolResponse(False, "Patroli sedang berjalan atau perintah false.")

    def run_patrol(self):
        self.active = True
        for pt in self.points:
            goal = MoveBaseGoal()
            goal.target_pose.header.frame_id = "map"
            goal.target_pose.header.stamp = rospy.Time.now()
            goal.target_pose.pose.position.x = pt['x']
            goal.target_pose.pose.position.y = pt['y']
            q = quaternion_from_euler(0, 0, pt.get('yaw', 0.0))
            goal.target_pose.pose.orientation.x = q[0]
            goal.target_pose.pose.orientation.y = q[1]
            goal.target_pose.pose.orientation.z = q[2]
            goal.target_pose.pose.orientation.w = q[3]
            rospy.loginfo(f"Menuju {pt['name']} ({pt['x']}, {pt['y']})...")
            self.client.send_goal(goal)
            self.client.wait_for_result(rospy.Duration(90.0))
            rospy.loginfo(f"Status {pt['name']}: {self.client.get_state()}")
        self.active = False

if __name__ == '__main__':
    rospy.init_node('mission_manager')
    MissionManager()
    rospy.spin()
