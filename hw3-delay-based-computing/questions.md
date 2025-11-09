# Assignment: Delay-Based Computing

In this assignment, we will implement numerous delay-based computing gates in `delay_gates.py`. To implement each gate, you need to fill in the `reset` and the `execute` functions:

- The `reset` function should reset the state of the gate before execution. Recall delay-based computing gates are stateful and "remember" pulse information, and pulses are stored during a loading stage then released during execution. The reset function should define and reset whatever flags are necessary to correctly implement the operation of the gate.
- The `execute` function should determine if the gate produces a pulse at a given timestep. The execute function takes as input the current time step (in nanoseconds), and a dictionary of input-value pairs. In this implementation, each port may have two values: PULSE (1) or NO_PULSE (0).

A `delay_circuit.py` Python file is provided to simulate a delay-based computing circuit and render the results, and a `delay_tester.py` Python file is provided to construct some simple single-gate circuits and simulate them for you. Each test function in the `delay_tester.py` produces a visualization of each simulation and a visualization of the circuit architecture. The measured time window is shaded.

## Part X: Understanding Delay-Based Encodings [8 points]

Execute the `delay_tester.py` file as is to investigate the behavior of delay-based input over time. The `test_input` function simulates the propagation of three constant delay-based values with labels ('X', 'Y', 'Z') through an empty circuit and outputs a pulse trace (`test_input.png`) and a summary of all the pulse arrivals/departures to console.

1. What does each numbered segment in the input image represent? What does it mean when a pulse (vertical line) is contained within a numbered segment?

Each numbered segment represents a time window within the measurement period. The segments divide the measurement window into 10 equal-sized time intervals. When a pulse is contained within a numbered segment, it means that the pulse arrived during that particular time interval, and the segment number represents the encoded value.

2. What kind of value does an earlier pulse encode, what kind of value does a later pulse encode?

An earlier pulse encodes a smaller numerical value. A later pulse encodes a larger numerical value. We can see that Z has a pulse in segment 2, X has a pulse in segment 4, and Y has a pulse in segment 7.

3. Run the simulation multiple times. Do you observe any variations in the plots from execution to execution?

Yes, there are variations in the exact timing of pulses from execution to execution. The pulse positions vary randomly within their assigned segments. Running the simulation multiple times shows that the relative delays change, but the segment number remains consistent.

4. Look at the pulse summary printed to console. How is a gate's numerical values computed from the relative delay and segment time? How is the relative delay computed from the absolute delay and the gate's settling time? The settling time for a given port is the time required for the pulse to reach a particular port.

The numerical value is computed as: `value = floor(relative_delay / segment_time)`. The relative delay is computed as: `relative_delay = absolute_delay - settling_time`.

# Part Y: Implementing the Delay Gates [8 pts]

Next, we will implement the simulations of first arrival, last arrival, delay, and inhibition gates associated with delay-based computing. Each delay gate is reset before execution, and then "executed" at each time step. The reset and execute functions may instantiate and change the gate's internal state, feel free to instantiate any internal variables needed.

1. Implement the reset and execute functions for the first arrival (`FirstArrival`) gate. Describe any internal state maintained by the gate, and what the reset operation and execution functions do for this gate. Uncomment the `test_first_arrival_gate` function in `delay_tester.py` to test the operation of the first arrival gate.

The FirstArrival gate outputs a pulse when the first of its two inputs receives a pulse.
Internal state: we just keep output_generated: a boolean tracking whether we've already outputted a pulse.
Reset operation: we set the flag to False to prepare for a new simulation.
Execute function: we check if either input A or B has a pulse. If so, and we haven't output yet, we output a pulse and set the flag to True. Once a pulse is output, no further pulses are generated.

2. Implement the reset and execute functions for the last arrival (`LastArrival`) gate. Describe any internal state maintained by the gate, and what the reset operation and execution functions do for this gate. Uncomment the `test_last_arrival_gate` function in `delay_tester.py` to test the operation of the last arrival gate.

The LastArrival gate outputs a pulse only after both of its inputs have received pulses.
Internal state: we keep track of whether we've seen a pulse on each input (pulse_a_seen and pulse_b_seen). We also keep track of whether we've already outputted a pulse (output_generated).
Reset operation: we set all three flags to False to prepare for a new simulation.
Execute function: we check if both inputs have seen a pulse. If so, and we haven't output yet, we output a pulse and set the flag to True. Once a pulse is output, no further pulses are generated.

3. Implement the reset and execute functions for the delay (`Delay`) gate. Describe any internal state maintained by the gate, and what the reset operation and execution functions do for this gate. Uncomment the `test_delay_gate` function in `delay_tester.py` to test the operation of the delay gate. What does the circuit described in the `test_delay_gate` function do to the input value?

The Delay gate delays an input pulse by a specified amount of time.
Internal state: we keep track of the time when the input pulse arrived (input_pulse_time) and whether we've already outputted a pulse (output_generated).
Reset operation: we set the time to None and the flag to False to prepare for a new simulation.
Execute function: When the input pulse arrives, we record the time. Later, if we have a recorded time, we check whether the current time is greater than the input pulse time plus the delay. If so, we output a pulse and set the flag to True. Once a pulse is output, no further pulses are generated.

The test uses a delay of `2*segment_time`. With an input of X=4, the output is 6, and with input X=6, the output is 8. The circuit adds 2 to the input value, since adding delay in the time domain corresponds to adding value in the delay-based encoding. Functionally, this is equivalent to a function that adds 2 to the input value.

4. Implement the reset and execute functions for the inhibition (`Inhibition`) gate. If two pulses arrive at the same time (which is unlikely in practice), you can assume that the gate emits a pulse with 50% probability. Describe any internal state maintained by the gate, and what the reset operation and execution functions do for this gate. Uncomment the `test_inh_gate` function in `delay_tester.py` to test the operation of the inhibition gate.

The Inhibition gate outputs a pulse if input A receives a pulse before input B. If B arrives first, no pulse is output. If they arrive at the same time, there is a 50% chance of outputting a pulse.
Internal state: we keep track of whether we've already outputted a pulse (output_generated).
Reset operation: we set the flag to False to prepare for a new simulation.
Execute function: If we've already outputted a pulse, we return NO_PULSE. If both inputs have pulses, we output a pulse with 50% probability. If A has a pulse, we return PULSE and set the flag to True. If B has a pulse, we return NO_PULSE and set the flag to True. As such, once either input is seen, we no longer output.

# Part Z: Using Delay-Based Computing [6 pts + 6 extra credit]

Implement a circuit that computes the numerical function.

    if max(X,Y) < 5:
        return max(X,Y)
    else:
        <no pulse>

You can use the `add_wire(src_gate,dst_gate,port)` function to add wires between gates, and the `add_gate(gate)` function to add a gate to the circuit. Feel free to use the `render_circuit("filename")` function to visualize the circuit that you built. As a reminder, in the simulation, the wire does not incur any delay but the gate introduces delay, and you need to make sure the inputs to the same gate have aligned delays. Reference the functions in `delay_tester.py` for examples of how to build and render a circuit. You do not need to worry about the `max(X,Y)=5` case. Test your circuit on a few values to verify that it computes the function correctly.

1. What is the structure of the circuit you implemented? Include a diagram of the circuit in your writeup. [4 pts]
   See the circuit diagram in `test_part_z_1_circ.png`.
   The tldr is x and y get passed into LA.
   ref=5 gets passed into a delay of 0 to line up the delays.
   Both the results get passed into inhibition, having the max of x and y inhibited by 5, ensuring if they're less than, they return, and if not, there is no pulse.

2. What if the `<` operation is replaced with `>`? What is the structure of the circuit you implemented? Include a diagram of the circuit in your writeup. [4 extra credit]

See the circuit diagram in `test_part_z_2_circ.png`.
The tldr is we do the same thing as part 1, but after the first inhibiion, we do an inhibition with max(x,y) inhibited by the reult of the first inhibition. The first inhibition has a value if max(x,y) is less than 5, so it will inhibit in that case. If not, then there is no pulse and therefore no inhibition, so max(x,y) will be passed through.

Researchers have recently explored using delay-based computing in the log domain. With this method, instead of computing directly over numeric values, a value `x` is encoded into `x'=-ln(x)` as a delay (you need not worry about encoding of negative values in this question), delay-based computing is used to implement the computation, and then you raise the delay-based value `x=e^{-x'}` to recover the original value. This method can encode a broader value range using the same delay range, and obtain results faster compared to naive encoding, especially when dealing with large values.

3. The log domain encoding also enables operations that are difficult to implement in the original value domain. Describe how you can implement multiplication and constant value scaling in log domain. [2 pts]

Multiplication:
In the original domain, we want to compute `z = x * y`.
In log domain where `x' = -ln(x)`, `y' = -ln(y)`, we have:

- `z = x * y = e^{-x'} * e^{-y'} = e^{-(x'+y')}`
- Therefore `z' = -ln(z) = x' + y'`

So multiplication in the original domain becomes addition in log domain. We can implement this using delay logic by simply adding delays using DelayGates

Constant Scaling:
To scale by a constant `c` is just the same as multiplying by c, which we already determined is the same as adding a delay of ln(c). So we just add ln(c) using delay gates.

4. One downside of computing in log domain though is that addition and substraction become more difficult. However, there are effective appraoches to approximate them. For example, substraction of two values `z=x-y` is `z'=-ln(e^{-x'}-e^{-y'})` in the log domain, but it can be approximated using delay logic as `z'=min(inhibit(x'+E0,y'+F0), ...,inhibit(x'+En,y'+Fn))`, where `Ei`'s and `Fi`'s are specially picked constants. Refer to `nLDE_approximation.png` in the folder for a visualization where `x'+y'=0`. Could you devise a similar approximation approach for addition? You may also focus on the case where `x'+y'=0`. Write the expression you use for the approximation, using only `min`, `max`, `inhibit` operations. Include a figure to show how good the approximation is in your writeup. [2 extra credit]

For addition `z = x + y`, the log domain representation is `z' = -ln(e^{-x'} + e^{-y'})`. When `x' + y' = 0`, this simplifies to `z' = -ln(2*cosh(x'))`.

Similar to subtraction which uses `min` of inhibit terms, addition can use `max` of inhibit terms:

`z' ≈ max(inhibit(y'+G0, x'+H0), inhibit(y'+G1, x'+H1), ..., inhibit(y'+Gn, x'+Hn))`

Subtraction uses `min` because it selects the earliest delay, while addition uses `max` because it selects the latest delay. The constants `Gi` and `Hi` are picked to make piecewise linear segments that approximate the curve.

Refer to z4_graph.png for the graph of the approximation.

# Part W: Digital Logic with Delay-Based Computing [14 pts]

Move to the `delay_digital.py` file. The file uses race-based computing to execute `(X | not Y) and (Z | X) and (Z | Y)`. I have already implemented the scaffold for this part of the project which builds the logic circuit, and convenience functions for performing the dual-rail encoding. The delay-signal visualization in this part may be too dense to read due to many number of gates, but you may read the text output for debugging.

1. Implement the `and` gate using delay logic. How did you implement this gate?

For AND to output 1, both inputs must be 1, so the positive output uses LastArrival on the two positive inputs, ensuring both positive inputs pulse. The negative output uses FirstArrival on the two negative inputs to output 0 if either input is 0 - as long as one of the negatives pulses, it will be picked up and pulse.

2. Implement the `or` gate using delay logic. How did you implement this gate?

The OR gate outputs 1 if either input is 1. The positive output uses FirstArrival on the two positive inputs to output 1 as long as either positive input pulses. The negative output uses LastArrival on the two negative inputs to only output 0 if both negative inputs pulse.

3. Implement the `not` gate using delay logic. How did you implement this gate?

The NOT gate swaps the positive and negative wires.

4. Implement the digital readout gate in `delay_gates.py` (see class `DigitalReadOutGate`). This gate should remember if it saw a pulse or not.

The DigitalReadOutGate has a `has_pulse` flag that starts as False in reset(). In execute(), if the input is PULSE, it sets `has_pulse = True`. The gate always returns NO_PULSE.

5. Execute the completed implementation on a few digital values. What delay-based encoding does a digital "1" output correspond to? What delay-based encoding does the digital "0" output correspond to? What states are invalid in the current digital value encoding?

A digital 1 is positive wire has pulse, negative wire has no pulse.
A digital 0 is negative wire has pulse, positive wire has no pulse.
Invalid states are both wires pulse, or neither wire pulses.

6. Currently, the implementation creates a fresh input signal for every usage of every variable instead of re-using the input signal. Why is this necessary? What would happen if you build the same circuit, but then reuse the same input for multiple gates?

This is necessary because delay-based gates can use up pulses. If we reused the same input for multiple gates, only the first gate to see the pulse would trigger correctly. Gates like FirstArrival and LastArrival only output once and then stop responding, so we must reinitialize.

7. What would happen if you don't reset the circuit between executions? Why is a circuit reset operation necessary for delay-based digital logic, but not necessary for conventional digital logic?

Without reset, gates would retain their state from the previous execution. Gates that already outputted would not output again, causing incorrect behavior. Conventional digital logic doesn't need reset because gates compute output purely from current inputs without persistentstate.
