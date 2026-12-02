
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

circuit = QuantumCircuit(2)

circuit.h(0)
circuit.h(1)

circuit.measure_all()

simulator = AerSimulator()
result = simulator.run(circuit, shots=1000).result()

print(result.get_counts())
