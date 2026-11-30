class VectorMath:
    def __init__(self, POINT, VELOCITY):
        self.POINT = POINT
        self.VELOCITY = VELOCITY
        
    def speed(self, delta_time):
        # delta_x = vx * delta_time --- POINT[x] += VELOCITY[x] * delta_time
        # delta_y = vy * delta_time --- POINT[y] += VELOCITY[y] * delta_time
        self.POINT[0] += self.VELOCITY[0] * delta_time
        self.POINT[1] += self.VELOCITY[1] * delta_time