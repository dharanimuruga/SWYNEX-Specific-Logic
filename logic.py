def digital_controller(reset,enable,input_a,input_b):
    output=(not reset) and enable and input_a and input_b
    return int(output)
print("DIGITAL CONTROLLER OUTPUT:",digital_controller(0,1,1,1))