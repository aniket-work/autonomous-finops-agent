from datetime import datetime
from typing import List, Dict, Any

class ResourceAnalyzer:
    def __init__(self):
        self.idle_cpu_threshold = 5.0  # Percent
        self.old_snapshot_days = 90

    def analyze_ec2(self, instances: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        findings = []
        for inst in instances:
            # Check for Idle/Zombie instances
            if inst["State"]["Name"] == "running" and inst["CpuUtilization"] < self.idle_cpu_threshold:
                reason = f"Low CPU ({inst['CpuUtilization']:.2f}%) - Potential right-sizing or termination candidate."
                findings.append({
                    "ResourceId": inst["InstanceId"],
                    "Type": "EC2",
                    "Issue": "Underutilized",
                    "Details": reason,
                    "Recommendation": "Stop or Downsize",
                    "EstimatedSavings": self._calculate_ec2_savings(inst["InstanceType"])
                })
        return findings

    def analyze_ebs(self, volumes: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        findings = []
        for vol in volumes:
            # Check for Unattached volumes
            if vol["State"] == "available":
                reason = f"Volume {vol['VolumeId']} ({vol['Size']} GB) is unattached."
                findings.append({
                    "ResourceId": vol["VolumeId"],
                    "Type": "EBS",
                    "Issue": "Unattached",
                    "Details": reason,
                    "Recommendation": "Delete",
                    "EstimatedSavings": vol["Size"] * 0.08  # Approx $0.08 per GB
                })
        return findings

    def analyze_snapshots(self, snapshots: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        findings = []
        now = datetime.now()
        for snap in snapshots:
            start_time = datetime.fromisoformat(snap["StartTime"])
            age_days = (now - start_time).days
            if age_days > self.old_snapshot_days:
                reason = f"Snapshot is {age_days} days old."
                findings.append({
                    "ResourceId": snap["SnapshotId"],
                    "Type": "Snapshot",
                    "Issue": "Aged Backup",
                    "Details": reason,
                    "Recommendation": "Archive to Glacier or Delete",
                    "EstimatedSavings": snap["VolumeSize"] * 0.05  # Approx savings
                })
        return findings

    def _calculate_ec2_savings(self, instance_type: str) -> float:
        # Mock pricing map (monthly)
        pricing = {
            "t3.micro": 7.50,
            "m5.large": 70.00,
            "c5.xlarge": 120.00,
            "r5.2xlarge": 350.00
        }
        return pricing.get(instance_type, 20.00)
