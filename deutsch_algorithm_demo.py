from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def constant_oracle(qc):
    return qc

def balanced_oracle(qc):
    qc.cx(0, 1)
    return qc

qc = QuantumCircuit(2, 1)
qc.x(1)
qc.h(0)
qc.h(1)

qc = balanced_oracle(qc)
qc.h(0)

qc.measure(0, 0)
simulator = AerSimulator()
job = simulator.run(qc, shots = 1)
result = job.result()

if result == 1:
    print("It is balanced")
else:
    print("It is constant")