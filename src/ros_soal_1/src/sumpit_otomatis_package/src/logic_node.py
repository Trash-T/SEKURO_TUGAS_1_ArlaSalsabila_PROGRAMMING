#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32, String

class LogicNode(Node):
    def __init__(self):
        super().__init__("logic_node")
        self.subscriptions_sensor = self.create_subscription(Int32, "sensor", self.sensor_callback, 10)
        self.publisher_command = self.create_publisher(String, "command_sumpit", 10)
        self.get_logger().info("Logic Node sudah jalan")

    def sensor_callback(self, msg):
        jarak = msg.data
        cmd = String()

        if jarak == 999:
            cmd.data = "BUKA"
            self.publisher_command.publish(cmd)
            self.get_logger().info("OUT OF RANGE")
        elif jarak <= 11:
            cmd.data = "JEPIT"
            self.publisher_command.publish(cmd)
            self.get_logger().info(f"Jarak: {jarak} cm. Perintah: JEPIT SUMPIT")
        else:
            cmd.data = "BUKA"
            self.publisher_command.publish(cmd)
            self.get_logger().info(f"Jarak: {jarak} cm. Perintah: BUKA SUMPIT")

def main(args=None):
    rclpy.init(args=args)
    node = LogicNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()