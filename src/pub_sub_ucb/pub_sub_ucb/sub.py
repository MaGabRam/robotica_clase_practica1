import rclpy  #libreria principal de ros python
from rclpy.node import Node  #se importan los nodos porque tienen distintas  herramientas 

from std_msgs.msg import String # topico solo string 


class MinimalSubscriber(Node):

    def __init__(self):
        super().__init__('subscriptorcito')
        self.subscription = self.create_subscription(
            String,
            'mensajito',  # modificar el topico en este caso mensajito
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.data)


def main(args=None):
    rclpy.init(args=args)

    minimal_subscriber = MinimalSubscriber()

    rclpy.spin(minimal_subscriber)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
