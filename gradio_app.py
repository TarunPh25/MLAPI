import numpy as np
from sklearn.tree import DecisionTreeClassifier
import gradio as gr

# =========================
# Numeric Dataset
# =========================
X = np.array([
    [1, 1],
    [1, 0],
    [0, 1],
    [0, 0],
    [1, 1],
    [0, 0]
])

y = [1, 1, 0, 0, 1, 0]

model = DecisionTreeClassifier()
model.fit(X, y)

# =========================
# Prediction Function
# =========================
def predict(training, diet):
    prediction = model.predict([[training, diet]])[0]
    return f"{prediction} ({'Athlete' if prediction == 1 else 'Not an Athlete'})"

# =========================
# Gradio Interface
# =========================
iface = gr.Interface(
    fn=predict,
    inputs=[
        gr.Number(label="Training (1 = Yes, 0 = No)", precision=0),
        gr.Number(label="Diet (1 = Good, 0 = Poor)", precision=0)
    ],
    outputs="text",
    title="Athlete Prediction (Numeric Only)",
    description="Enter numeric values only: training and diet (0 or 1)."
)

if __name__ == "__main__":
    iface.launch()
