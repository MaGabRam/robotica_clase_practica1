import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/mariel/Documents/robotica/ucbimt_ws/install/pub_sub_ucb'
