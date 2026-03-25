#!/usr/bin/env python

import rospy 
from geometry_msgs.msg import PoseStamped

rospy.init_node('navi_goal')

pub = rospy.Publisher('/move_base_simple/goal', PoseStamped, queue_size=10)

rospy.sleep(2) 
goal = PoseStamped() 
goal.header.frame_id='map' 
rate = rospy.Rate(1)




for i in range(5):
 goal.header.stamp = rospy.Time.now()
 goal.pose.position.x=2.0 
 goal.pose.position.y = 0.0 
 goal.pose.position.z = 0.0 
 goal.pose.orientation.w = 1.0 
 pub.publish(goal) 
 rospy.loginfo("goal sent")
 rate.sleep()


rospy.spin()



