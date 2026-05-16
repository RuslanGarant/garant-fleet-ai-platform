# Garant-Fleet AI: Edge-Native Vehicle Safety & Intelligence Platform
### Integrated Computer Vision, Automotive IoT & Zero-Trust Telematics Security Infrastructure

---

**GARANT-FLEET AI** is an enterprise-grade, multi-module vehicle intelligence platform engineered for commercial transit networks, logistics infrastructure, and heavy-duty fleet operations. Developed as a unified ecosystem by a single founder, the platform converges **Edge AI**, **Computer Vision**, and **Automotive Cyber-Physical Security** into a centralized architecture designed to protect high-value mobile assets, mitigate human-factor accident risks, and eliminate operational asset fraud.

---

<div style="page-break-after: always; break-after: page;"></div>

## 1. Unified Platform Architecture
The platform operates on a bidirectional multi-layered framework, ingesting continuous high-frequency peripheral sensor and optical data locally at the vehicular edge, executing real-time threat analysis, and synchronizing encrypted state logs with the enterprise cloud infrastructure.

```mermaid
graph TD
    %% Входной слой данных
    subgraph Data Ingestion Layer [1. Fleet & Vehicle Data Ingestion]
        A[In-Cabin IR Cameras] & B[Capacitive Fuel Sensors / FLS] & C[Vehicle CAN-Bus / OBD-II]
    end

    %% Слой обработки ИИ
    subgraph AI Processing Layer [2. Core Edge AI Processing Engine]
        D[Neural Face Mesh & Landmark Locator]
        E[Signal Smoothing & Volumetric Filter]
        F[Spatial/Temporal Fatigue Classifier]
    end

    %% Слой принятия решений
    subgraph Decision & Risk Engine [3. Zero-Trust Decision & Risk Engine]
        G[Biometric Anti-Spoofing & Liveness Layer]
        H[Ignition State Context Validator]
        I[Real-Time Threat/Theft Matrix Evaluation]
    end

    %% Слой управления и интерфейсов
    subgraph Output & Control Layer [4. Physical Vehicle Control & Fleet Sync]
        J[Hardware Relay / CAN-Bus Interventions]
        K[Secure MQTT JSON Telemetry Sync]
    end

    %% Потоки данных между слоями
    A --> D
    B --> E
    C --> H
    
    D --> G
    E --> I
    F --> I
    G --> I
    H --> J
    I --> J
    I --> K
