# Assignment 12: AI-Powered Threat Detection using Blockchain Logs

## 1. Objective
Build a simple cybersecurity mini-project where we:
- Generate security logs
- Detect suspicious events using a basic AI-like scoring model
- Store logs in blockchain-style hashed linked blocks
- Verify tampering using hash validation

This combines AI + blockchain in an easy student-level format.

## 2. Why This Assignment Matters
Modern systems produce huge logs (login events, payment events, API calls, admin actions).
Challenges:
- Detect attacks quickly
- Prevent log tampering after incident

This assignment solves both:
- AI-like scoring for threat detection
- Blockchain hash linkage for integrity and auditability

## 3. Theory

### 3.1 Blockchain Log Integrity
Each block stores:
- Log data
- Log hash
- Previous block hash
- Block hash

If one log is modified, its hash changes.
Then block hash and chain linkage become invalid.
So tampering is detectable.

### 3.2 Hash Function
We use SHA-256:

$$
H(m) = \text{SHA256}(m)
$$

Properties used here:
- Deterministic: same input -> same hash
- Avalanche effect: tiny input change -> very different hash
- Preimage resistance: hard to recover input from hash

### 3.3 Threat Scoring Model (Simple AI)
We use weighted features:
- Suspicious action type (failed login, admin config change)
- Transfer amount
- Failed status

Example score:

$$
\text{risk} = w_1 f_1 + w_2 f_2 + w_3 f_3
$$

Then classify:

$$
\text{label} =
\begin{cases}
\text{THREAT}, & \text{if risk} \geq 0.60 \\
\text{NORMAL}, & \text{otherwise}
\end{cases}
$$

This is a basic rule-based model (good for learning). In industry, this can be replaced with ML models.

## 4. Practical Implementation
File: `ai_threat_detection_blockchain_logs.py`

Main components:
- `SecurityLog`: one log event record
- `LogBlock`: blockchain block containing hashed log data
- `ThreatDetectionBlockchain`: add blocks + verify chain
- `generate_sample_logs()`: create sample log dataset
- `ai_threat_score()`: risk scoring logic
- `classify_log()`: THREAT/NORMAL label

Flow:
1. Generate logs
2. Score each log
3. Store as blockchain block
4. Verify chain integrity
5. Simulate tampering and verify again

## 5. Run Instructions
From assignment folder:

```bash
python ai_threat_detection_blockchain_logs.py
```

No external package required (only Python standard library).

## 6. Expected Output
You will see:
- Event-wise risk score and label
- Blockchain summary with partial hashes
- Integrity check result: `True`
- After tampering, integrity check result: `False`

Example style:
- `Event 04 | ... | score=0.72 | label=THREAT`
- `Blockchain integrity valid: True`
- `Blockchain integrity after tampering: False`

## 7. Real-World Use Cases
- SIEM log protection
- Financial transaction audit trails
- Compliance-heavy systems (banking, healthcare)
- Forensics and post-incident investigation

## 8. Limitations of This Student Version
- No distributed consensus network
- No real ML training pipeline
- No persistent storage/database
- Simplified synthetic logs only

## 9. Future Improvements
- Train anomaly model using historical logs
- Use Kafka stream + real-time scoring
- Store hashes on a permissioned blockchain
- Build dashboard for SOC team visualization

## 10. Conclusion
This assignment demonstrates a practical hybrid idea:
- AI helps detect suspicious behavior quickly
- Blockchain-style hashing ensures logs are tamper-evident

It is a strong beginner project connecting security, blockchain, and data analytics concepts.
