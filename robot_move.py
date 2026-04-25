import math
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
class Obstacle:
    def __init__(self, x_start, y_start, x_end, y_end):
        self.x_start = x_start
        self.y_start = y_start
        self.x_end = x_end
        self.y_end = y_end
        self.width = self.x_end - self.x_start
        self.height = self.y_end - self.y_start
        
    def outside_bounds(self, robot_x, robot_y):
        if robot_x < 0 or robot_x > 50 or robot_y < 0 or robot_y > 50:
            return True
        else:
            return False

class Robot:
    def __init__(self):
        self.robot_x = 5
        self.robot_y = 5
        self.robot_angle = 0
        self.robot_x_save = [5]
        self.robot_y_save = [5]
        self.paths = []

    def obstacle_distance(self):
        close_to_x = max(wall1.x_start, min(self.robot_x, wall1.x_end))
        close_to_y = max(wall1.y_start, min(self.robot_y, wall1.y_end))
        dist_x = self.robot_x - close_to_x
        dist_y = self.robot_y - close_to_y

        distance = math.sqrt(dist_x**2 + dist_y**2)
        return distance

    def wall_distance(self):
        dist_to_lef = 0 + self.robot_x
        dist_to_right = 50 - self.robot_x
        dist_to_down = 0 + self.robot_y
        dist_to_up = 50 - self.robot_y

        distance = min(dist_to_lef, dist_to_right, dist_to_up, dist_to_down)
        return distance
        
    def calculate_movement(self, steps, input_angle):
        self.robot_angle += math.radians(int(input_angle))
        steps = int(steps)
        path_segment_x = [self.robot_x]
        path_segment_y = [self.robot_y]
        for i in range(steps):
            dist_wall = self.wall_distance()
            dist_obs = self.obstacle_distance()
            distance = min(dist_wall, dist_obs)
            if distance > 2:
                self.robot_x = self.robot_x + math.cos(self.robot_angle)
                self.robot_y = self.robot_y + math.sin(self.robot_angle)
                print(self.robot_x, self.robot_y, self.robot_angle)
            elif distance >=1:
                print("The robot is close to hitting the obstacle! Speed decreased.")
                self.robot_x = self.robot_x + math.cos(self.robot_angle)/2
                self.robot_y = self.robot_y + math.sin(self.robot_angle)/2
                print(self.robot_x, self.robot_y, self.robot_angle)
            else:
                print("The robot is gonna hit the wall or obstacle! Robot has stopped")
                print(self.robot_x, self.robot_y, self.robot_angle)
                self.robot_angle += math.radians(random.randint(90,270))
                self.robot_x = self.robot_x + math.cos(self.robot_angle)
                self.robot_y = self.robot_y + math.sin(self.robot_angle)
                break
            self.robot_x_save.append(self.robot_x)
            self.robot_y_save.append(self.robot_y)
            path_segment_x.append(self.robot_x)
            path_segment_y.append(self.robot_y)

        self.paths.append((path_segment_x, path_segment_y))
        return self.robot_x, self.robot_y

    def draw_map(self):
        fig, ax = plt.subplots(figsize=(10,10))
        line, = ax.plot([], [], 'b-o', label='Robot Path')

        def update(frame):
            x_path = self.robot_x_save[:frame]
            y_path = self.robot_y_save[:frame]
            line.set_data(x_path, y_path)
            return line,

        self.ani = FuncAnimation(fig, update, frames=len(self.robot_x_save), interval=20, blit=True, repeat=False)
        
        rec = plt.Rectangle((wall1.x_start, wall1.y_start), wall1.width, wall1.height, facecolor='red', edgecolor='black')
        ax.add_patch(rec)

        plt.xlim([0, 50])
        plt.ylim([0, 50])   
        plt.grid(True)
        plt.show()

print("Welcome to the Robot Simulator! Your robot starts at (1,1) and is facing right. You can move your robot by giving it a number of steps and an angle to turn. The robot will move in the direction it is currently facing. If the robot hits an obstacle, it will reset to (0,0) and face right again. The grid is 50x50, so make sure to stay within those bounds! You can also draw a wall for your robot to avoid. Let's get started!\n")
wall_input = input("Give the x-start, y-start, x-end, and y-end of your wall seperated by spaces:\n")
wall_input_split = wall_input.split()
x1, y1, x2, y2 = map(int, wall_input_split)
wall1 = Obstacle(x1, y1, x2, y2)

num_moves = int(input("Type how many moves do you want the bot to make: \n"))

robot1 = Robot()

new_angle = random.randint(0,90)
robot1.calculate_movement(1, new_angle)

for i in range(num_moves-1):
    new_steps = random.randint(10,40)
    new_angle = random.randint(-360,360)
    robot1.calculate_movement(new_steps, new_angle)

robot1.draw_map()