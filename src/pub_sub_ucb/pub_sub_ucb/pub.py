import rclpy  #libreria principal de ros python
from rclpy.node import Node  #se importan los nodos porque tienen distintas  herramientas 

from std_msgs.msg import String # topico solo string 


class MinimalPublisher(Node): # clase y heredando

    def __init__(self):  # metodo contructor
        super().__init__('minimal_publicadorcito') # este nodo se va a llamar punlicadorcito
        self.publisher_ = self.create_publisher(String, 'mensajito', 10) # # asignar a la varibale publisher, argumentos (tipo de mensaje, nombre de topico, cola de espera ej. 10 dtaos en cola )
        timer_period = 0.5  # seconds este es el itempo de publicacion
        self.timer = self.create_timer(timer_period, self.timer_callback) # callback accion que se ejecuta a traves de un evento y se ejecuta cada 0.5 seg , en embebdbidos se vio con interuppciones
        self.i = 0 # es un contador que se incrementa al publicar

    def timer_callback(self):
        msg = String() # instancia del mensaje 
        msg.data = 'enviando mensaje: %d' % self.i # a este mesnaje se le anade......
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)  # un loggers es un print en ROS
        self.i += 1 # incrementar contador


def main(args=None): 
    rclpy.init(args=args) # utilizando libreria rcly

    minimal_publisher = MinimalPublisher()

    rclpy.spin(minimal_publisher) # SIEMMPRE PONER ESTO PARA QUE SE EJECUTE EL CODIGOOOOOO-------------------------------------------------------------!!!!!!!

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_publisher.destroy_node() # DESTRUIR EL NODO
    rclpy.shutdown() # APAGAR COMUNICACION

if __name__ == '__main__':
    main()