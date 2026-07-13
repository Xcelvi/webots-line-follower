"""my_controller_line_follower controller."""

# You may need to import some classes of the controller module. Ex:
#  from controller import Robot, Motor, DistanceSensor
from controller import Robot

# create the Robot instance.
robot = Robot()

# get the time step of the current world.
timestep = int(robot.getBasicTimeStep())

max_speed = 6.28

#get motors
left_motor = robot.getDevice('left wheel motor')
right_motor = robot.getDevice('right wheel motor')
left_motor.setPosition(float('inf'))
right_motor.setPosition(float('inf'))

#get sensors
left_ir = robot.getDevice('ir1')
right_ir = robot.getDevice('ir0')

left_motor.setVelocity(0.0)
right_motor.setVelocity(0.0)
left_ir.enable(timestep)
right_ir.enable(timestep)
# You should insert a getDevice-like function in order to get the
# instance of a device of the robot. Something like:
#  motor = robot.getDevice('motorname')
#  ds = robot.getDevice('dsname')
#  ds.enable(timestep)

# Main loop:
# - perform simulation steps until Webots is stopping the controller
left_speed = max_speed
right_speed = max_speed
while robot.step(timestep) != -1:
    left_ir_value = int(left_ir.getValue()) // 10 * 10 
    right_ir_value = int(right_ir.getValue()) // 10 * 10
    print("right:", right_ir_value, "left:", left_ir_value)
    # Read the sensors:
    # Enter here functions to read sensor data, like:
    #  val = ds.getValue()
    if left_ir_value < right_ir_value:
        left_speed = max_speed
        right_speed = -4
    elif left_ir_value > right_ir_value:
        right_speed = max_speed
        left_speed = -4
    else: 
        right_speed = max_speed
        left_speed = max_speed
    left_motor.setVelocity(left_speed)
    right_motor.setVelocity(right_speed)
        
    # Process sensor data here.

    # Enter here functions to send actuator commands, like:
    #  motor.setPosition(10.0)
    pass

# Enter here exit cleanup code.
