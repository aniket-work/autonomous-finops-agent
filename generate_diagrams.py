import base64
import requests
import os
import sys

# Ensure images directory exists
os.makedirs("images", exist_ok=True)

diagrams = {
    "title_diagram": """
    graph TB
        %% Style
        classDef core fill:#1a1a1a,stroke:#00ff9d,stroke-width:2px,color:#fff,font-family:Arial;
        classDef aws fill:#232f3e,stroke:#ff9900,stroke-width:2px,color:#fff;
        
        subgraph "Autonomous FinOps Agent"
            Orch[("🤖 Orchestrator")]:::core
            Anal[("🧠 Optimization Engine")]:::core
            Act[("⚡ Action Taker")]:::core
        end
        
        subgraph "Cloud Environment"
            EC2[("☁️ EC2 Instances")]:::aws
            EBS[("💾 EBS Volumes")]:::aws
            RDS[("🗄️ RDS Snapshots")]:::aws
        end
        
        Orch -->|"Monitors"| EC2
        Orch -->|"Scans"| EBS
        Orch -->|"Inspects"| RDS
        
        EC2 -->|"Metrics"| Anal
        EBS -->|"State"| Anal
        RDS -->|"Metadata"| Anal
        
        Anal -->|"Recommendations"| Act
        Act -->|"Stop/Right-size"| EC2
        Act -->|"Delete/Archive"| EBS
    """,
    
    "architecture_diagram": """
    flowchart LR
        %% Styling
        classDef source fill:#e1f5fe,stroke:#01579b,color:#000;
        classDef process fill:#e0f2f1,stroke:#00695c,color:#000;
        classDef dest fill:#fff3e0,stroke:#e65100,color:#000;

        subgraph Sources ["Cloud Input"]
            A[Boto3 / Mock API]:::source
        end

        subgraph Core ["Agent Logic"]
            B[Resource Collector]:::process
            C[Anomaly Detector]:::process
            D[Cost Calculator]:::process
        end

        subgraph Outputs ["Actions & Reports"]
            E[Remediation Actions]:::dest
            F[Terminal Report]:::dest
            G[JSON/CSV Logs]:::dest
        end

        A --> B
        B --> C
        C --> D
        D --> E
        D --> F
        D --> G
    """,
    
    "sequence_diagram": """
    sequenceDiagram
        participant Admin as 👤 DevOps Eng
        participant Agent as 🤖 FinOps Agent
        participant Cloud as ☁️ AWS Cloud
        participant DB as 🗄️ Savings Log

        Admin->>Agent: Start Optimization Run
        activate Agent
        
        Agent->>Cloud: ListResources(EC2, EBS, Snapshots)
        Cloud-->>Agent: JSON Resource Data
        
        loop Analysis
            Agent->>Agent: Check CPU < 5%
            Agent->>Agent: Check Detached Volumes
            Agent->>Agent: Check Old Snapshots
        end
        
        Agent->>DB: Save Potential Savings
        
        alt Auto-Remediation Enabled
            Agent->>Cloud: Stop Instance(i-123)
            Cloud-->>Agent: Success
            Agent->>Cloud: Delete Volume(vol-456)
            Cloud-->>Agent: Success
        end
        
        Agent->>Admin: Show Report & Total Savings
        deactivate Agent
    """,
    
    "flow_diagram": """
    graph TD
        Start[Start Agent] --> Connect[Connect to Cloud Provider];
        Connect --> Fetch[Fetch Resource Inventory];
        
        Fetch --> CheckEC2{Check EC2};
        CheckEC2 --"High CPU"--> Good[Keep Internal State];
        CheckEC2 --"Low CPU"--> Waste[Mark as Waste];
        
        Fetch --> CheckEBS{Check EBS};
        CheckEBS --"Attached"--> Good;
        CheckEBS --"Available"--> Waste;
        
        Fetch --> CheckSnap{Check Snapshots};
        CheckSnap --"New"--> Good;
        CheckSnap --"Old (>90d)"--> Waste;
        
        Waste --> Calc[Calculate Potential Savings];
        Calc --> Report[Generate Report];
        Report --> End[End Run];
        
        classDef green fill:#90ee90,stroke:#333,stroke-width:2px;
        classDef red fill:#ffcccb,stroke:#333,stroke-width:2px;
        class Good green;
        class Waste red;
    """
}

def generate_mermaid_diagrams():
    print(f"Generating {len(diagrams)} diagrams...")
    for name, code in diagrams.items():
        try:
            encoded = base64.b64encode(code.encode("utf-8")).decode("utf-8")
            url = f"https://mermaid.ink/img/{encoded}"
            response = requests.get(url)
            if response.status_code == 200:
                with open(f"images/{name}.png", "wb") as f:
                    f.write(response.content)
                print(f"✅ Generated images/{name}.png")
            else:
                print(f"❌ Failed to generate {name}.png: {response.status_code}")
                sys.exit(1)
        except Exception as e:
            print(f"❌ Error generating {name}: {e}")
            sys.exit(1)

if __name__ == "__main__":
    generate_mermaid_diagrams()
