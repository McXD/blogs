---
date: 2026-04-01
source: bloomberg.com
url: https://www.bloomberg.com/news/articles/2026-03-31/google-paper-warns-crypto-on-quantum-risk-ahead-of-2029-timeline
tags:
  - Tech
  - Crypto
---
# [Google Paper Warns Crypto on Quantum Risk Ahead of 2029 Timeline](https://www.bloomberg.com/news/articles/2026-03-31/google-paper-warns-crypto-on-quantum-risk-ahead-of-2029-timeline)
*bloomberg.com*
Google Quantum AI 于2026年3月30-31日发布了一份题为《Securing Elliptic Curve Cryptocurrencies against Quantum Vulnerabilities: Resource Estimates and Mitigations》的白皮书。这份57页文件通过零知识证明（ZK proof）验证了优化后的量子电路，而未公开具体攻击细节。论文重点分析了量子计算对区块链安全的潜在影响，并呼吁加密货币行业提前准备向后量子密码学（PQC）迁移。

未来密码学相关量子计算机（CRQC）可利用Shor算法高效解决椭圆曲线离散对数问题（ECDLP-256），特别是secp256k1曲线（比特币和以太坊签名核心）。新优化电路只需≤1200或≤1450逻辑量子比特，以及数千万Toffoli门，在超导架构下对应少于50万物理量子比特，比先前估计减少约20倍。对于已暴露公钥的地址，攻击可能在几分钟内完成（约9分钟）。

当前量子设备仍远未达到容错百万量子比特规模，论文聚焦未来资源估算，而非现有能力。Google单独宣布加速自身PQC迁移，目标2029年完成产品和基础设施升级，反映硬件、纠错和算法优化的加速进展。专家对“Q-Day”（实际攻击可行日）的预测多在2030年代，论文与Google的2029时间表共同凸显准备紧迫性。

> Crypto只是这份paper的营销焦点之一，而非核心目标。论文表面针对区块链，但真正警示的是整个数字基础设施——RSA/ECC广泛用于HTTPS、银行、VPN、政府通信等，只是crypto因区块链公开透明而显得脆弱突出而关注度高。Google此举既展示量子进展，又推动全行业向PQC转型，带有明显的宣传与责任双重意味。