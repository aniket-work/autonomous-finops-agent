import random
import uuid
from datetime import datetime, timedelta
from typing import List, Dict, Any

class MockAWS:
    def __init__(self):
        self.regions = ["us-east-1", "us-west-2", "eu-central-1"]
        self.instance_types = ["t3.micro", "m5.large", "c5.xlarge", "r5.2xlarge"]
        self.services = ["EC2", "EBS", "RDS"]

    def generate_instances(self, count=20) -> List[Dict[str, Any]]:
        instances = []
        for _ in range(count):
            state = random.choice(["running", "stopped", "running", "running"]) # Bias towards running
            launch_time = datetime.now() - timedelta(days=random.randint(1, 400))
            
            # Simulate CPU utilization
            cpu_util = random.uniform(0.1, 95.0)
            if state == "stopped":
                cpu_util = 0.0
            elif random.random() < 0.2: # 20% chance of being a zombie/idle instance
                cpu_util = random.uniform(0.1, 4.0)

            instances.append({
                "InstanceId": f"i-{uuid.uuid4().hex[:8]}",
                "InstanceType": random.choice(self.instance_types),
                "Region": random.choice(self.regions),
                "State": {"Name": state},
                "LaunchTime": launch_time.isoformat(),
                "CpuUtilization": cpu_util,
                "Tags": [{"Key": "Environment", "Value": random.choice(["Dev", "Prod", "Staging"])}]
            })
        return instances

    def generate_volumes(self, count=15) -> List[Dict[str, Any]]:
        volumes = []
        for _ in range(count):
            state = random.choice(["in-use", "available", "in-use"]) 
            # "available" means unattached (waste)
            
            size = random.choice([8, 20, 100, 500])
            create_time = datetime.now() - timedelta(days=random.randint(1, 600))
            
            volumes.append({
                "VolumeId": f"vol-{uuid.uuid4().hex[:8]}",
                "Size": size,
                "State": state,
                "VolumeType": "gp3",
                "CreateTime": create_time.isoformat(),
                "Attachments": [{"InstanceId": f"i-{uuid.uuid4().hex[:8]}"}] if state == "in-use" else []
            })
        return volumes

    def generate_snapshots(self, count=10) -> List[Dict[str, Any]]:
        snapshots = []
        for _ in range(count):
            start_time = datetime.now() - timedelta(days=random.randint(5, 700))
            snapshots.append({
                "SnapshotId": f"snap-{uuid.uuid4().hex[:8]}",
                "VolumeSize": random.choice([20, 100, 1000]),
                "StartTime": start_time.isoformat(),
                "Description": "Automated backup",
                "Status": "completed"
            })
        return snapshots
