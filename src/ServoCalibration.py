import numpy as np

class ServoCalibration:
    def __init__(self):
        self.MICROS_PER_RAD = 180/np.pi*np.array(
                                [[ 10.51,  9.2,  10.444,  11.073],
                                 [ 10.873, 9.83, 10.791, 10.195],
                                 [ 10.454, 9.86, 10.688, 10.267]]
                                )
        self.NEUTRAL_ANGLE_DEGREES = np.array(
                                [[ 0., 10., 2., 13.],
                                 [ 45.+8., 45., 45.+4., 45.+2.],
                                 [ 29., 29.-11., 29.+1., 29.-7.]]
                                )
        self.neutral_position_pwm = np.array(
                                [[ 1613.8, 1452.3, 1596.0, 1623.7],
                                 [ 1596.5, 1462.0, 1606.3, 1530.7],
                                 [ 1572.5, 1510.7, 1606.5, 1527.3]]
                                )