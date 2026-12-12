"""ROS 2 wrapper: get the map, plan coverage waypoints, execute them with Nav2."""

import rclpy
from rclpy.node import Node


class CoverageNode(Node):

    def __init__(self):
        super().__init__('coverage_node')
        self.declare_parameter('lane_spacing', 0.4)
        self.declare_parameter('waypoint_step', 0.5)
        self.declare_parameter('inflation_radius', 0.15)
        # Phase 3c: subscribe to /map, call planner.plan(), publish /coverage_path,
        # execute with BasicNavigator.followWaypoints().
        self.get_logger().info('coverage_node started (not implemented yet)')


def main(args=None):
    rclpy.init(args=args)
    node = CoverageNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
