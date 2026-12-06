#!/usr/bin/env python3
"""Drives the Dingo slowly around the lab on a fixed loop so slam_toolbox can build the map."""
import math
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from geometry_msgs.msg import TwistStamped
from nav_msgs.msg import Odometry
from sensor_msgs.msg import LaserScan

NS = '/dd100_0000'
CMD_TOPIC = NS + '/platform/cmd_vel'
ODOM_TOPIC = NS + '/platform/odom/filtered'
SCAN_TOPIC = NS + '/sensors/lidar2d_0/scan'

# Loop around the room (x, y in meters). Robot starts at (0, 0) facing +x.
WAYPOINTS = [(0.0, 1.8), (3.4, 1.8), (3.4, -1.8), (0.0, -1.8),
             (-3.4, -1.8), (-3.4, 1.8), (0.0, 1.8), (0.0, 0.0)]

MAX_LINEAR = 0.2
MAX_ANGULAR = 0.3
GOAL_TOLERANCE = 0.15
HEADING_TOLERANCE = 0.08
PAUSE_SECONDS = 2.0
STOP_DISTANCE = 0.4


def yaw_from_quat(q):
    return math.atan2(2.0 * (q.w * q.z + q.x * q.y), 1.0 - 2.0 * (q.y * q.y + q.z * q.z))


def wrap(a):
    return math.atan2(math.sin(a), math.cos(a))


class MappingDrive(Node):
    def __init__(self):
        super().__init__('mapping_drive')
        self.cmd_pub = self.create_publisher(TwistStamped, CMD_TOPIC, 10)
        self.create_subscription(Odometry, ODOM_TOPIC, self.on_odom, 10)
        self.create_subscription(LaserScan, SCAN_TOPIC, self.on_scan, qos_profile_sensor_data)
        self.pose = None
        self.front_clear = True
        self.index = 0
        self.pause_until = None
        self.timer = self.create_timer(0.1, self.step)
        self.get_logger().info(f'Driving {len(WAYPOINTS)} waypoints. Ctrl+C to stop.')

    def on_odom(self, msg):
        p = msg.pose.pose
        self.pose = (p.position.x, p.position.y, yaw_from_quat(p.orientation))

    def on_scan(self, msg):
        closest = float('inf')
        for i, r in enumerate(msg.ranges):
            angle = msg.angle_min + i * msg.angle_increment
            if abs(angle) <= math.radians(20) and msg.range_min < r < msg.range_max:
                closest = min(closest, r)
        self.front_clear = closest > STOP_DISTANCE

    def send(self, linear, angular):
        cmd = TwistStamped()
        cmd.header.stamp = self.get_clock().now().to_msg()
        cmd.header.frame_id = 'base_link'
        cmd.twist.linear.x = linear
        cmd.twist.angular.z = angular
        self.cmd_pub.publish(cmd)

    def step(self):
        if self.pose is None:
            return
        if self.index >= len(WAYPOINTS):
            self.send(0.0, 0.0)
            self.get_logger().info('Loop done. Save the map now.')
            self.timer.cancel()
            return
        now = self.get_clock().now().nanoseconds / 1e9
        if self.pause_until is not None:
            self.send(0.0, 0.0)
            if now < self.pause_until:
                return
            self.pause_until = None
        x, y, yaw = self.pose
        gx, gy = WAYPOINTS[self.index]
        dist = math.hypot(gx - x, gy - y)
        if dist < GOAL_TOLERANCE:
            self.get_logger().info(f'Reached waypoint {self.index + 1}/{len(WAYPOINTS)}: ({gx}, {gy})')
            self.index += 1
            self.pause_until = now + PAUSE_SECONDS
            self.send(0.0, 0.0)
            return
        heading_error = wrap(math.atan2(gy - y, gx - x) - yaw)
        if abs(heading_error) > HEADING_TOLERANCE * 3:
            self.send(0.0, max(-MAX_ANGULAR, min(MAX_ANGULAR, 1.5 * heading_error)))
            return
        if not self.front_clear:
            self.send(0.0, 0.0)
            self.get_logger().warn('Obstacle ahead, waiting...', throttle_duration_sec=2.0)
            return
        self.send(min(MAX_LINEAR, 0.5 * dist),
                  max(-MAX_ANGULAR, min(MAX_ANGULAR, 1.0 * heading_error)))


def main():
    rclpy.init()
    node = MappingDrive()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.send(0.0, 0.0)
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
