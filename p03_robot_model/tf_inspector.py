import math

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from geometry_msgs.msg import PointStamped
from rclpy.qos import qos_profile_sensor_data
from rclpy.time import Time
from sensor_msgs.msg import LaserScan
import tf2_geometry_msgs
from tf2_ros import Buffer, TransformException, TransformListener


class TfInspector(Node):
    def __init__(self):
        super().__init__('tf_inspector')
        self.declare_parameter('target_frame', 'odom')
        self.buffer = Buffer()
        self.listener = TransformListener(self.buffer, self)
        self.pub = self.create_publisher(PointStamped, 'nearest_obstacle', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        valid = [(r, i) for i, r in enumerate(scan.ranges)
                 if math.isfinite(r) and scan.range_min < r < scan.range_max]
        if not valid:
            return
        r, i = min(valid)
        angle = scan.angle_min + i * scan.angle_increment
        point = PointStamped()
        point.header.frame_id = scan.header.frame_id
        point.header.stamp = Time().to_msg()
        point.point.x = r * math.cos(angle)
        point.point.y = r * math.sin(angle)
        target = self.get_parameter('target_frame').value
        try:
            out = self.buffer.transform(point, target)
        except TransformException as err:
            self.get_logger().warn(str(err), throttle_duration_sec=2.0)
            return
        out.header.stamp = scan.header.stamp
        self.pub.publish(out)
        self.get_logger().info(
            f'Lidar sees ({point.point.x:.2f}, {point.point.y:.2f}) -> '
            f'{target} ({out.point.x:.2f}, {out.point.y:.2f})', throttle_duration_sec=1.0)


def main():
    rclpy.init()
    node = None
    try:
        node = TfInspector()
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
