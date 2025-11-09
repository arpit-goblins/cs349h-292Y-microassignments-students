from delay_gates import *
from delay_circuit import *


def summarize_outputs(outputs):
    print("------")
    for (gate,port), value, settle, segment, abs_t, rel in outputs:
        print("%s port:%s = %s" % (gate,port,value))
        print("   settling time =\t%e" % (settle))
        print("   relative delay =\t%e" % (rel))
        print("   absolute delay =\t%e" % (abs_t))
        print("   segment time =\t%e" % (segment) )
        print("")


def test_input():
    circ = DelayBasedCircuit()
    inx = circ.add_gate(Input("X"))
    inx = circ.add_gate(Input("Y"))
    inx = circ.add_gate(Input("Z"))
    timing, traces = circ.simulate({"X":4, "Y":7, "Z":2})
    circ.render("test_input.png",timing,traces)
    circ.render_circuit("test_input_circ")
    summarize_outputs(circ.get_outputs(timing,traces))


def test_last_arrival_gate():
    circ = DelayBasedCircuit()
    inx = circ.add_gate(Input("X"))
    iny = circ.add_gate(Input("Y"))
    la = circ.add_gate(LastArrival())
    circ.add_wire(inx,la,"A")
    circ.add_wire(iny,la,"B")

    timing,traces = circ.simulate({"X":4,"Y":7})
    circ.render("test_la.png",timing,traces)
    circ.render_circuit("test_la_circ")
    summarize_outputs(circ.get_outputs(timing,traces))


def test_first_arrival_gate():
    circ = DelayBasedCircuit()
    inx = circ.add_gate(Input("X"))
    iny = circ.add_gate(Input("Y"))
    fa = circ.add_gate(FirstArrival())
    circ.add_wire(inx,fa,"A")
    circ.add_wire(iny,fa,"B")

    timing,traces = circ.simulate({"X":4,"Y":7})
    circ.render("test_fa.png",timing,traces)
    circ.render_circuit("test_fa_circ")
    summarize_outputs(circ.get_outputs(timing,traces))


def test_delay_gate():
    circ = DelayBasedCircuit()
    inx = circ.add_gate(Input("X"))
    delay = circ.add_gate(DelayGate(2*circ.segment_time))
    circ.add_wire(inx,delay,"A")

    circ.render_circuit("test_del_circ")
    timing,traces = circ.simulate({"X":4})
    circ.render("test_del1.png",timing,traces)
    summarize_outputs(circ.get_outputs(timing,traces))

    timing,traces = circ.simulate({"X":6})
    circ.render("test_del2.png",timing,traces)
    summarize_outputs(circ.get_outputs(timing,traces))


def test_inh_gate():
    circ = DelayBasedCircuit()
    inx = circ.add_gate(Input("X"))
    iny = circ.add_gate(Input("Y"))
    inh = circ.add_gate(Inhibition())
    circ.add_wire(inx,inh,"A")
    circ.add_wire(iny,inh,"B")

    circ.render_circuit("test_inh_circ")
    timing,traces = circ.simulate({"X":4,"Y":7})
    circ.render("test_inh1.png",timing,traces)
    summarize_outputs(circ.get_outputs(timing,traces))

    timing,traces = circ.simulate({"X":7,"Y":4})
    circ.render("test_inh2.png",timing,traces)
    summarize_outputs(circ.get_outputs(timing,traces))



def test_part_z_1():
    circ = DelayBasedCircuit()
    # Add input gates
    inx = circ.add_gate(Input("X"))
    iny = circ.add_gate(Input("Y"))

    # Create a reference input at 0 and delay it to create constant 5
    ref = circ.add_gate(Input("ref"))
    la = circ.add_gate(LastArrival())
    delay = circ.add_gate(DelayGate(0))
    inh = circ.add_gate(Inhibition())

    circ.add_wire(inx,la,"A")
    circ.add_wire(iny,la,"B")
    circ.add_wire(la, inh, "A")
    circ.add_wire(ref, delay, "A")
    circ.add_wire(delay, inh, "B")

    circ.render_circuit("test_part_z_1_circ")
    timing, traces = circ.simulate({"X": 3, "Y": 4, "ref": 5})
    circ.render("test_part_z_1_1.png", timing, traces)
    timing, traces = circ.simulate({"X": 6, "Y": 2, "ref": 5})
    circ.render("test_part_z_1_2.png", timing, traces)
    timing, traces = circ.simulate({"X": 2, "Y": 6, "ref": 5})
    circ.render("test_part_z_1_3.png", timing, traces)
    timing, traces = circ.simulate({"X": 8, "Y": 9, "ref": 5})
    circ.render("test_part_z_1_4.png", timing, traces)
    summarize_outputs(circ.get_outputs(timing, traces))

def test_part_z_2():
    circ = DelayBasedCircuit()

    inx = circ.add_gate(Input("X"))
    iny = circ.add_gate(Input("Y"))
    inx2 = circ.add_gate(Input("X2"))
    iny2 = circ.add_gate(Input("Y2"))

    ref = circ.add_gate(Input("ref"))
    la = circ.add_gate(LastArrival())
    la2 = circ.add_gate(LastArrival())
    delay = circ.add_gate(DelayGate(0))
    delay2 = circ.add_gate(DelayGate(0))
    inh = circ.add_gate(Inhibition())
    inh2 = circ.add_gate(Inhibition())

    # Get maximum of x and y and store in la
    circ.add_wire(inx,la,"A")
    circ.add_wire(iny,la,"B")
    # duplicate the maximum of x and y and store in la2
    circ.add_wire(inx2,la2,"A")
    circ.add_wire(iny2,la2,"B")

    # Inhibit the maximum of x and y with 5, giving you MAX(x,y) if les than 5, or no pulse. store in inh.
    circ.add_wire(ref, delay, "A")
    circ.add_wire(la, inh, "A")
    circ.add_wire(delay, inh, "B")

    # Inhibit MAX(X,Y) with MAX(X,Y) if less than 5. Will get inhibited if less than 5, thus only pulsing if greater.
    circ.add_wire(la2, delay2, "A")
    circ.add_wire(delay2, inh2, "A")
    circ.add_wire(inh, inh2, "B")

    circ.render_circuit("test_part_z_2_circ")
    timing, traces = circ.simulate({"X": 3, "Y": 4, "X2": 3, "Y2": 4, "ref": 5})
    circ.render("test_part_z_2_1.png", timing, traces)
    timing, traces = circ.simulate({"X": 6, "Y": 2, "X2": 6, "Y2": 2, "ref": 5})
    circ.render("test_part_z_2_2.png", timing, traces)
    timing, traces = circ.simulate({"X": 2, "Y": 6, "X2": 2, "Y2": 6, "ref": 5})
    circ.render("test_part_z_2_3.png", timing, traces)
    timing, traces = circ.simulate({"X": 8, "Y": 9, "X2": 8, "Y2": 9, "ref": 5})
    circ.render("test_part_z_2_4.png", timing, traces)
    summarize_outputs(circ.get_outputs(timing, traces))

test_input()
print("---------------FIRST ARRIVAL GATE----------------")
test_first_arrival_gate()
print("---------------LAST ARRIVAL GATE----------------")
test_last_arrival_gate()
print("----------------INHIBITION GATE----------------")
test_inh_gate()
print("----------------DELAY GATE----------------")
test_delay_gate()
print("----------------PART Z----------------")
test_part_z_1()
test_part_z_2()