import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Sensor(Node):
    def __init__(self):
        super().__init__('sensor_tester')
        self.count_value = 0
        self.publisher_ = self.create_publisher(String, 'my_topic', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        

    def timer_callback(self):
        msg = String()
        msg.data ="Falcon E Racing "+str(self.count_value)
        self.publisher_.publish(msg)
        self.get_logger().info(f"Published: {msg.data}")
        self.count_value+=1

def main():
    rclpy.init()
    node = Sensor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
