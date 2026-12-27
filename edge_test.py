def digital_controller(reset, enable, input_a, input_b):

    values = [reset, enable, input_a, input_b]

    if any(v is None for v in values):
        return "INVALID INPUT"

    if any(v not in (0, 1) for v in values):
        return "INVALID INPUT"

    return int((not reset) and enable and input_a and input_b)


# Test 1: Normal Input
print("TEST 1:", digital_controller(0, 1, 1, 1))

# Test 2: Missing Input
print("TEST 2:", digital_controller(0, 1, 1, None))

# Test 3: Invalid Input
print("TEST 3:", digital_controller(0, 1, 2, 1))