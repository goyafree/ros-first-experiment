#!/usr/bin/env python
# -*- coding: utf-8 -*-
import rospy

if __name__ == '__main__':
    rospy.init_node('hello_node', anonymous=True)
    rospy.loginfo("Hello World !")
    rospy.spin()
