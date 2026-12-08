from flask import Flask, render_template

app = Flask(__name__)

# ---------- Content data (single source of truth) ----------
PROFILE = {
    "name": "Muhammad Ashir",
    "location": "Peshawar, Pakistan",
    "phone": "+92 344-0905694",
    "email": "ashir.afridi.ims@gmail.com",
    "tagline": "Machine Learning Researcher | Scientific Machine Learning | Neural Operators & Neural DEs | Python",
}

PUBLICATIONS = {
    "conferences": [
        {
            "authors": "Ashir, M., Shah, S. K., Zaman, M.",
            "title": "Neural Delay Differential Equations for Tuberculosis Dynamics: Learning Interpretable Delays from Data.",
            "venue": "FUTURES 2026, Luxembourg, July 2026.",
        },
        {
            "authors": "Ashir, M., Shah, S. K., Khan, K., Zaman, M., Rizwan.",
            "title": "Artificial Intelligence-Based Disease Dynamics Learning Utilizing Fourier Neural Operators for Epidemiological Modeling.",
            "venue": "FUTURES 2026, Luxembourg, July 2026.",
        },
    ],
    "journals": [
        {
            "authors": "Ashir, M., Rizwan, Shah, S. K., Gul, N.",
            "title": "Probing the Learned Memory Structure of a Neural Surrogate for Fractional-Order HIV/AIDS Dynamics.",
            "venue": "Array (Elsevier).",
            "status": "Under Review (1st Revision, Nov 2026).",
        },
        {
            "authors": "Khan, S. U., Ashir, M., Shah, S. K., Gul, N., Rizwan, K., Almarshad, F., Alanazi, S., Iqbal, A.",
            "title": "Comparative Evaluation of Neural Surrogate Architectures for Fractional-Order HBV Modeling.",
            "venue": "Array (Elsevier).",
            "status": "Under Review.",
        },
    ],
}

EXPERIENCE = [
    {
        "role": "Research Assistant",
        "org": "Dr. Rizwan, IMSciences, Peshawar",
        "period": "September 2023 – Present",
        "bullets": [
            "Developed a Temporal Fusion Transformer surrogate for fractional-order HIV/AIDS dynamics, achieving R² of 0.999 and identifying memory patterns of 30–50 days not captured by standard models.",
            "Authored 'Probing the Learned Memory Structure of a Neural Surrogate for Fractional-Order HIV/AIDS Dynamics,' currently in 1st revision at the Elsevier journal Array.",
        ],
    },
    {
        "role": "Research Collaborator",
        "org": "Dr. Said Khalid Shah, UST Bannu",
        "period": "January 2025 – Present",
        "bullets": [
            "Developed Neural Delay Differential Equation architectures that identified a clinically consistent latent delay of 38.2 days (range: 30–90 days) for tuberculosis transmission.",
            "Co-authored 'Comparative Evaluation of Neural Surrogate Architectures for Fractional-Order HBV Modeling,' submitted to Array (Elsevier).",
        ],
    },
    {
        "role": "Seismic Signal Processing Researcher",
        "org": "IMSciences, Peshawar",
        "period": "February 2026 – Present",
        "bullets": [
            "Developed a U-Net with attention mechanisms for seismic phase picking on the western Gulf of Corinth dataset, achieving P-MAE of 5.10 and S-MAE of 11.72 samples.",
            "Outperformed the PhaseNet baseline by 52% through S-wave weight optimization (weight = 3.0).",
        ],
    },
]

PROJECTS = [
    {
        "title": "Smart Grid Digital Twin with Quantum ML Fault Diagnosis (Final Year Project)",
        "period": "2026 – Present",
        "bullets": [
            "Built a pipeline of LSTM load forecasting on NREL-118 data, an IEEE-118 physics-based digital twin (pandapower AC power flow), and quantum ML classifiers (VQC, QuantumCNN) on 9-qubit encoded residuals for anomaly detection.",
            "Extending the system to full-year data and 6-class fault-type diagnosis (normal, high/low load, generator outage, line outage, combined disturbance).",
        ],
    },
    {
        "title": "AquaSense AI: AI/IoT Smart Aquaculture Monitoring",
        "period": "2026",
        "bullets": [
            "Designed an AI + IoT framework that monitors water quality (dissolved oxygen, temperature, pH, turbidity, ammonia), predicts environmental and fish-health risk, and recommends interventions; abstract prepared for ICAAD 2026.",
        ],
    },
]

SKILLS = {
    "Languages & Tools": "Python (Advanced), PyTorch, TensorFlow, MATLAB, Git, Linux, Docker, LaTeX",
    "Methods": "Fourier Neural Operators (FNO), Temporal Fusion Transformer (TFT), Neural ODE/DDE, U-Net, Attention Mechanisms, Transformers, Fractional Calculus (Caputo–Fabrizio), Adams–Bashforth–Moulton, Quantum ML, Seismic Data Analysis",
    "Theory": "Mathematical Theory of Deep Learning, Neural Operator Theory, Differential Equations (ODE/DDE/PDE), Functional Analysis, Dynamical Systems, Numerical Analysis, Optimization Theory, Statistical Learning Theory",
}


# ---------- Routes ----------
@app.route("/")
def index():
    return render_template("index.html", profile=PROFILE)

@app.route("/publications")
def publications():
    return render_template("publications.html", profile=PROFILE, pubs=PUBLICATIONS)

@app.route("/projects")
def projects():
    return render_template("projects.html", profile=PROFILE,
                           experience=EXPERIENCE, projects=PROJECTS)

@app.route("/contact")
def contact():
    return render_template("contact.html", profile=PROFILE, skills=SKILLS)


if __name__ == "__main__":
    app.run(debug=True)