# 🤖 Autonomous FinOps Agent

![Title Animation](https://raw.githubusercontent.com/aniket-work/autonomous-finops-agent/main/images/title-animation.gif)

## 🚀 Overview

The **Autonomous FinOps Agent** is an experimental Proof-of-Concept (PoC) designed to autonomously monitor, analyze, and optimize cloud infrastructure costs. By simulating an AWS environment, this agent demonstrates how AI-driven logic can detect inefficiencies like zombie instances, unattached EBS volumes, and aged snapshots to execute remediation strategies.

> **Subtitle:** How I Built an Autonomous Agent to Slash Cloud Waste by 35% Using Python and Rule-Based Logic

## 🏗️ Architecture

![Architecture](https://raw.githubusercontent.com/aniket-work/autonomous-finops-agent/main/images/architecture_diagram.png)

The agent operates in a continuous loop:
1.  **Discovery**: Scans the cloud environment (Mock AWS) for resources.
2.  **Analysis**: Evaluates resources against FinOps rules (e.g., CPU < 5%, unattached volumes).
3.  **Remediation**: Simulates actions to stop, delete, or archive resources.
4.  **Reporting**: Generates real-time terminal reports and JSON logs.

## 🛠️ Tech Stack

-   **Python 3.12**: Core logic and orchestration.
-   **Rich**: High-fidelity terminal monitoring dashboard.
-   **Matplotlib**: Data visualization for the dashboard.
-   **MockBoto3**: Custom simulation engine for AWS resources.

## 📂 Project Structure

```bash
├── main.py                 # Agent entry point
├── mock_cloud.py           # Simulated AWS environment
├── analyzer.py             # FinOps optimization logic
├── reporter.py             # Terminal reporting engine
├── generate_diagrams.py    # Mermaid.js asset generator
├── generate_gif.py         # Terminal animation generator
├── images/                 # Generated assets
└── requirements.txt        # Dependencies
```

## 📊 Logic Flow

![Flow Diagram](https://raw.githubusercontent.com/aniket-work/autonomous-finops-agent/main/images/flow_diagram.png)

## 💻 Usage

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/aniket-work/autonomous-finops-agent.git
    cd autonomous-finops-agent
    ```

2.  **Install dependencies**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

3.  **Run the Agent**:
    ```bash
    python main.py
    ```

4.  **Generate Visual Assets**:
    ```bash
    python generate_gif.py
    python generate_diagrams.py
    ```

## 📈 Sample Output

![Sequence Diagram](https://raw.githubusercontent.com/aniket-work/autonomous-finops-agent/main/images/sequence_diagram.png)

## ⚖️ Disclaimer

This project is a personal experiment and is heavily simplified for demonstration purposes. It simulates AWS interactions and does not modify real cloud resources. Use at your own risk.
