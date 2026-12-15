# ArgosNet

Pipeline desacoplado de **Network Discovery (read-only)**, detecção de desvios (*drift*) e geração automatizada de documentação topológica assistida por agentes de IA.

## Arquitetura

O projeto trata a infraestrutura como um pipeline de dados em três estágios estritamente separados, garantindo que modelos de linguagem operem apenas sobre inventários determinísticos e sanitizados — nunca realizando varreduras diretas na rede.

```mermaid
flowchart LR
    subgraph L2_L3["1. Coleta Determinística (Read-Only)"]
        ARP["L2 ARP Discovery<br/>(IP + MAC)"]
        TCP["L3/L4 Probe<br/>(PTR DNS + Safe Ports)"]
    end

    subgraph ETL["2. Normalização & Guardrails"]
        NORM["Normalizer & OUI Lookup<br/>(Pydantic Schema)"]
        DLP["Sanitizador / DLP<br/>(Mascara dados sensíveis)"]
        DIFF["Drift Engine<br/>(Diff entre snapshots)"]
    end

    subgraph AI["3. Camada de Agentes"]
        DOC["Doc Generator Agent<br/>(Mermaid + Markdown)"]
        MCP["Read-Only MCP Server (futuro)<br/>(Consulta de Topologia)"]
    end

    ARP --> NORM
    TCP --> NORM
    NORM --> DLP
    DLP --> DIFF
    DIFF --> DOC
    DLP -.-> MCP
```
