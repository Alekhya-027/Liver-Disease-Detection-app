import tensorflow as tf
import pennylane as qml
from pennylane.qnn import KerasLayer

# -------------------------
# QUANTUM SETTINGS
# -------------------------
n_qubits = 2
n_layers = 4

dev = qml.device("default.qubit", wires=n_qubits)

# -------------------------
# QUANTUM CIRCUIT
# -------------------------
@qml.qnode(dev)
def qnode(inputs, weights):

    qml.AngleEmbedding(inputs, wires=range(n_qubits))
    qml.BasicEntanglerLayers(weights, wires=range(n_qubits))

    return [qml.expval(qml.PauliZ(i)) for i in range(n_qubits)]


# Shape of weights
weight_shapes = {"weights": (n_layers, n_qubits)}


# -------------------------
# BUILD MODEL
# -------------------------
def build_model():

    qlayer = KerasLayer(qnode, weight_shapes, output_dim=n_qubits)

    model = tf.keras.Sequential([

        # Input layer (10 features)
        tf.keras.layers.Dense(64, activation="relu", input_shape=(10,)),
        tf.keras.layers.Dropout(0.3),

        tf.keras.layers.Dense(32, activation="relu"),

        # 🔥 IMPORTANT: reduce to n_qubits (2)
        tf.keras.layers.Dense(n_qubits),

        # Quantum layer
        qlayer,

        # Output
        tf.keras.layers.Dense(1, activation="sigmoid")

    ])

    return model